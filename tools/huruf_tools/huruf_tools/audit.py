"""Corpus audit: what a batch contains before extraction, and which import scenario it fits.

Runbook: docs/07-content/book-import-runbook.md §2 step 2. Scenarios: import-pipeline.md §4.
Reports contain file names and numbers only, never book text.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean
from typing import Any

from . import TOOL_NAME
from .arabic import NORMALIZER_VERSION, arabic_ratio, fingerprint, looks_reversed
from .formats import METADATA, PLANNED, detect_format, sha256_file
from .model import ExtractionError
from .pipeline import iter_input_files, utc_now
from .structure import guess_marker_position, marker_stats

TEXT_KINDS = {"docx", "doc", "txt", "pdf_text", "shamela_sqlite", "shamela_bok"}
BAD_KINDS = {"pdf_scanned", "image", "encrypted", "unknown", "empty", "probe_failed"}
REPORT_JSON = "audit.json"
REPORT_MD = "audit-report.md"


def _probe_pdf(path: Path) -> tuple[str | None, dict[str, Any]]:
    from .extract.pdf import SCANNED_PAGE_CHARS, import_pymupdf, page_blocks

    pymupdf = import_pymupdf()
    with pymupdf.open(str(path)) as document:
        if document.needs_pass:
            return None, {"kind": "encrypted"}
        texts, chars = [], []
        for page in document:
            blocks = page_blocks(page)
            texts.append("\n".join(blocks))
            chars.append(sum(len("".join(b.split())) for b in blocks))
    pages = len(chars)
    scanned = sum(1 for c in chars if c < SCANNED_PAGE_CHARS)
    if pages == 0 or scanned >= 0.9 * pages:
        kind = "pdf_scanned"
    elif scanned <= 0.1 * pages:
        kind = "pdf_text"
    else:
        kind = "pdf_mixed"
    text = "\n".join(texts)
    return text, {"kind": kind, "pages": pages, "scanned_pages": scanned, "reversed": looks_reversed(text)}


def _probe(path: Path, fmt: str) -> tuple[str | None, dict[str, Any]]:
    """Return (text or None, info). Text stays in memory only, for measurements."""
    if fmt == "docx":
        from .extract.docx import extract_docx

        raw = extract_docx(path)
        styled = sum(
            1 for p in raw.paragraphs() if p.style and p.style.lower().startswith(("heading", "عنوان"))
        )
        return raw.text(), {
            "kind": "docx",
            "style_headings": styled,
            "has_title_hint": "title" in raw.metadata_hints,
        }
    if fmt == "txt":
        from .extract.txt import extract_txt

        raw = extract_txt(path)
        encoding = next((w.split(":", 1)[1] for w in raw.warnings if w.startswith("encoding:")), "utf-8")
        return raw.text(), {"kind": "txt", "encoding": encoding}
    if fmt == "pdf":
        return _probe_pdf(path)
    if fmt == "shamela_sqlite":
        from .extract.shamela import extract_shamela_sqlite

        raw = extract_shamela_sqlite(path)
        return raw.text(), {
            "kind": "shamela_sqlite",
            "has_title_hint": "title" in raw.metadata_hints,
        }
    if fmt == "shamela_bok":
        from .extract.shamela import mdbtools_available

        if not mdbtools_available():
            return None, {"kind": "shamela_bok", "note": "requires mdbtools during extraction"}
        from .extract.shamela import extract_shamela_bok

        raw = extract_shamela_bok(path)
        return raw.text(), {
            "kind": "shamela_bok",
            "has_title_hint": "title" in raw.metadata_hints,
        }
    if fmt == "doc":
        return None, {"kind": "doc", "note": "converted with LibreOffice during extraction"}
    if fmt in METADATA:
        return None, {"kind": "metadata"}
    if fmt in PLANNED:
        return None, {"kind": f"planned_{fmt}"}
    return None, {"kind": fmt}


def audit_files(input_path: Path, *, exclude: Path | None = None) -> dict[str, Any]:
    files: list[dict[str, Any]] = []
    for path, name in iter_input_files(input_path, exclude=exclude):
        entry: dict[str, Any] = {"file": name, "size": path.stat().st_size, "sha256": sha256_file(path)}
        fmt = entry["format"] = detect_format(path)
        try:
            text, info = _probe(path, fmt)
        except ExtractionError as exc:
            text, info = None, {"kind": "probe_failed", "error": exc.reason}
        except Exception as exc:  # one broken file must not stop the audit  # noqa: BLE001
            text, info = None, {"kind": "probe_failed", "error": type(exc).__name__}
        entry.update(info)
        if text:
            entry["chars"] = len(text)
            entry["arabic_ratio"] = arabic_ratio(text)
            entry["fingerprint"] = fingerprint(text)
            entry["markers"] = marker_stats(text)
            entry["marker_position_guess"] = guess_marker_position(text)
        files.append(entry)
    return {
        "tool": TOOL_NAME,
        "normalizer_version": NORMALIZER_VERSION,
        "generated_at": utc_now(),
        "summary": summarize(files),
        "files": files,
    }


def _groups(files: list[dict[str, Any]], key: str) -> list[list[str]]:
    buckets: dict[str, list[str]] = defaultdict(list)
    for f in files:
        if f.get(key):
            buckets[f[key]].append(f["file"])
    return [names for names in buckets.values() if len(names) > 1]


def summarize(files: list[dict[str, Any]]) -> dict[str, Any]:
    books = [f for f in files if f.get("kind") != "metadata"]
    kinds = Counter(f.get("kind") for f in books)
    n = len(books) or 1
    text_share = sum(kinds[k] for k in TEXT_KINDS) / n
    bad_share = sum(kinds[k] for k in BAD_KINDS) / n
    ratios = [f["arabic_ratio"] for f in books if "arabic_ratio" in f]
    average_ratio = round(mean(ratios), 3) if ratios else 0.0

    exact = _groups(files, "sha256")
    sha_of = {f["file"]: f["sha256"] for f in files}
    # Near duplicates: same fingerprint but at least two different files (byte-wise).
    near = [g for g in _groups(files, "fingerprint") if len({sha_of[name] for name in g}) > 1]

    styles: Counter[str] = Counter()
    files_with_markers: Counter[str] = Counter()
    positions: Counter[str] = Counter()
    for f in books:
        for style, count in f.get("markers", {}).items():
            styles[style] += count
            if count >= 2:
                files_with_markers[style] += 1
        if any(c >= 2 for c in f.get("markers", {}).values()):
            positions[f.get("marker_position_guess", "unknown")] += 1

    reasons: list[str] = []
    if bad_share >= 0.30:
        scenario = "C"
        reasons.append(f"{bad_share:.0%} of the files are scanned or unextractable (threshold 30%)")
    elif text_share >= 0.85 and average_ratio >= 0.8:
        scenario = "A"
        reasons.append(f"{text_share:.0%} text formats and an average Arabic ratio of {average_ratio}")
    else:
        scenario = "B"
        reasons.append(f"{text_share:.0%} text formats, average Arabic ratio {average_ratio}")
    if not any(f.get("kind") == "metadata" for f in files):
        reasons.append("no metadata sheet found: metadata will come from the files and the AI assistant")

    suggested = "end"
    if positions:
        known = {k: v for k, v in positions.items() if k != "unknown"}
        if known:
            suggested = max(known, key=known.get)
    return {
        "files": len(files),
        "books": len(books),
        "kinds": dict(kinds),
        "text_share": round(text_share, 3),
        "scanned_or_unextractable_share": round(bad_share, 3),
        "average_arabic_ratio": average_ratio,
        "exact_duplicate_groups": exact,
        "near_duplicate_groups": near,
        "marker_styles": dict(styles),
        "files_with_markers": dict(files_with_markers),
        "marker_position_guesses": dict(positions),
        "suggested_page_marker_position": suggested,
        "scenario": scenario,
        "scenario_reasons": reasons,
    }


def _attention(f: dict[str, Any]) -> str | None:
    kind = f.get("kind")
    if kind in BAD_KINDS:
        return {"pdf_scanned": "scanned PDF (OCR is Phase 2)", "image": "image scan (OCR is Phase 2)"}.get(
            kind, kind.replace("_", " ")
        )
    if kind == "pdf_mixed":
        return f"PDF with {f.get('scanned_pages')} of {f.get('pages')} pages without text"
    if kind and kind.startswith("planned_"):
        return f"{kind.removeprefix('planned_').upper()} extraction is planned (HRF-050)"
    if kind == "zip":
        return "archive: unzip into the batch folder, then re-run the audit"
    if f.get("reversed"):
        return "reversed (visual-order) text: repaired automatically, review a sample"
    if "arabic_ratio" in f and f["arabic_ratio"] < 0.5:
        return f"low Arabic ratio ({f['arabic_ratio']})"
    return None


def render_markdown(audit: dict[str, Any], title: str) -> str:
    s = audit["summary"]
    lines = [
        f"# Audit report: {title}",
        "",
        f"Generated by {audit['tool']} (normalizer v{audit['normalizer_version']}) at "
        f"{audit['generated_at']}. File names and numbers only; no book text.",
        "",
        "## Summary",
        "| Item | Value |",
        "|---|---|",
        f"| Files | {s['files']} |",
        f"| Books (metadata sheets excluded) | {s['books']} |",
        f"| Text formats (DOCX, DOC, TXT, text PDF) | {s['text_share']:.0%} |",
        f"| Scanned or unextractable | {s['scanned_or_unextractable_share']:.0%} |",
        f"| Average Arabic ratio | {s['average_arabic_ratio']} |",
        f"| Exact duplicate groups | {len(s['exact_duplicate_groups'])} |",
        f"| Near-duplicate groups | {len(s['near_duplicate_groups'])} |",
        f"| **Recommended scenario** | **{s['scenario']}**: {'; '.join(s['scenario_reasons'])} |",
        "",
        "## Kinds",
        "| Kind | Files |",
        "|---|---|",
    ]
    lines += [f"| {kind} | {count} |" for kind, count in sorted(s["kinds"].items(), key=lambda kv: -kv[1])]
    lines += [
        "",
        "## Page markers",
        "| Style | Markers | Files with 2+ markers |",
        "|---|---|---|",
    ]
    for style in ("bracket", "paren", "dashes"):
        lines.append(
            f"| {style} | {s['marker_styles'].get(style, 0)} | {s['files_with_markers'].get(style, 0)} |"
        )
    guesses = ", ".join(f"{k}: {v}" for k, v in s["marker_position_guesses"].items()) or "no markers"
    lines += [
        "",
        f"Position guesses: {guesses}. Suggested: `--page-marker-position "
        f"{s['suggested_page_marker_position']}` (check three books by hand before extracting).",
        "",
        "## Duplicates",
    ]
    if not (s["exact_duplicate_groups"] or s["near_duplicate_groups"]):
        lines.append("None found.")
    lines += [f"- exact: {' = '.join(g)}" for g in s["exact_duplicate_groups"]]
    lines += [f"- near: {' ≈ '.join(g)}" for g in s["near_duplicate_groups"]]
    lines += ["", "## Files needing attention", "| File | Issue |", "|---|---|"]
    attention = [(f["file"], issue) for f in audit["files"] if (issue := _attention(f))]
    lines += [f"| {name} | {issue} |" for name, issue in attention] or ["| — | none |"]
    lines += [
        "",
        "## Next steps",
        "1. Confirm the scenario and the page-marker position on three books by hand.",
        "2. Run `python3 -m huruf_tools extract <batch> --out data/hbif/<batch>` with the chosen options.",
        "3. Send the client the counts above and the files needing attention (no book text).",
        "",
    ]
    return "\n".join(lines)


def run_audit(input_path: Path, out_dir: Path) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    audit = audit_files(input_path, exclude=out_dir)
    (out_dir / REPORT_JSON).write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (out_dir / REPORT_MD).write_text(render_markdown(audit, input_path.name), encoding="utf-8")
    return audit
