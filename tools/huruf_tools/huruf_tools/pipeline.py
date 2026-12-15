"""Batch extraction: source files → validated HBIF JSON files plus extract-report.json.

Runbook: docs/07-content/book-import-runbook.md §2 step 4.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from . import TOOL_NAME
from .arabic import NORMALIZER_VERSION, arabic_ratio, clean_display, fingerprint
from .extract import extract_file
from .formats import EXTRACTABLE, METADATA, PLANNED, detect_format, sha256_file
from .hbif import build_document, empty_metadata, validate
from .model import ExtractionError, PageBreak, Paragraph, RawDocument
from .quality import QualityInput, assess, garbage_ratio
from .structure import DEFAULT_TARGET_PAGE_CHARS, build_structure

REPORT_FILE = "extract-report.json"


@dataclass(frozen=True)
class ExtractOptions:
    page_marker_position: str = "end"
    target_page_chars: int = DEFAULT_TARGET_PAGE_CHARS
    encoding: str | None = None


def utc_now() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def iter_input_files(input_path: Path, *, exclude: Path | None = None) -> list[tuple[Path, str]]:
    """(path, name relative to the input) for a file or every non-hidden file in a folder."""
    if input_path.is_file():
        return [(input_path, input_path.name)]
    excluded = exclude.resolve() if exclude else None
    found = []
    for path in sorted(input_path.rglob("*")):
        relative = path.relative_to(input_path)
        if not path.is_file() or any(part.startswith(".") for part in relative.parts):
            continue
        if excluded and path.resolve().is_relative_to(excluded):
            continue
        found.append((path, relative.as_posix()))
    return found


def skip_reason(fmt: str) -> str:
    if fmt in PLANNED:
        return f"format_planned:{fmt}"
    if fmt in METADATA:
        return "metadata_file"
    return {
        "image": "image_scan",
        "zip": "archive_unzip_first",
        "empty": "empty_file",
    }.get(fmt, f"unsupported_format:{fmt}")


def clean_document(raw: RawDocument) -> RawDocument:
    """Apply clean_display to every paragraph and drop paragraphs left empty."""
    blocks: list[Paragraph | PageBreak] = []
    for block in raw.blocks:
        if isinstance(block, PageBreak):
            blocks.append(block)
            continue
        text = clean_display(block.text).strip()
        if text:
            blocks.append(Paragraph(text, block.style, block.bold))
    return RawDocument(
        format=raw.format,
        blocks=blocks,
        paged=raw.paged,
        page_number_source=raw.page_number_source,
        toc_hints=list(raw.toc_hints),
        metadata_hints=dict(raw.metadata_hints),
        warnings=list(raw.warnings),
    )


def extract_one(
    path: Path, name: str, options: ExtractOptions, *, sha256: str | None = None, fmt: str | None = None
) -> dict[str, Any]:
    """Extract one file into a validated HBIF document. Raises ExtractionError."""
    sha256 = sha256 or sha256_file(path)
    raw = clean_document(extract_file(path, fmt=fmt, encoding=options.encoding))
    structure = build_structure(
        raw,
        marker_position=options.page_marker_position,
        target_page_chars=options.target_page_chars,
    )
    text = "\n".join(page.text for page in structure.pages)

    metadata = empty_metadata()
    if title := raw.metadata_hints.get("title"):
        metadata["title"] = title
    if author := raw.metadata_hints.get("author"):
        metadata["contributors"] = [{"name": author, "role": "author"}]
    for key in ("publisher", "year_hijri", "year_gregorian", "categories", "description"):
        if val := raw.metadata_hints.get(key):
            metadata[key] = val

    ratio = arabic_ratio(text)
    garbage = garbage_ratio(text)
    empty_pages = sum(1 for page in structure.pages if not page.text.strip())
    result = assess(
        QualityInput(
            arabic_ratio=ratio,
            page_count=len(structure.pages),
            empty_pages=empty_pages,
            virtual_pages=structure.virtual_pages,
            heading_count=len(structure.toc),
            has_title=bool(metadata["title"]),
            has_contributor=bool(metadata["contributors"]),
            has_year_or_publisher=bool(
                metadata["year_gregorian"] or metadata["year_hijri"] or metadata["publisher"]
            ),
            garbage_ratio=garbage,
        )
    )
    quality = {
        "score": result.score,
        "status": result.status,
        "arabic_ratio": ratio,
        "garbage_ratio": garbage,
        "page_count": len(structure.pages),
        "empty_pages": empty_pages,
        "chars": len(text),
        "virtual_pages": structure.virtual_pages,
        "page_number_source": structure.page_number_source,
        "heading_count": len(structure.toc),
        "warnings": list(dict.fromkeys(raw.warnings + structure.warnings + result.warnings)),
    }
    source = {
        "filename": name,
        "sha256": sha256,
        "fingerprint": fingerprint(text),
        "format": raw.format,
        "tool": TOOL_NAME,
        "normalizer_version": NORMALIZER_VERSION,
        "extracted_at": utc_now(),
        "options": {
            "page_marker_position": options.page_marker_position,
            "target_page_chars": options.target_page_chars,
        },
    }
    document = build_document(source=source, metadata=metadata, structure=structure, quality=quality)
    errors = validate(document)
    if errors:
        raise ExtractionError("schema_invalid", "; ".join(errors[:3]))
    return document


def _mark_duplicates(entries: list[dict[str, Any]]) -> int:
    first_by_sha: dict[str, str] = {}
    first_by_fingerprint: dict[str, str] = {}
    duplicates = 0
    for entry in entries:
        sha, fp = entry.get("sha256"), entry.get("fingerprint")
        if sha and sha in first_by_sha:
            entry["duplicate_of"], entry["duplicate_kind"] = first_by_sha[sha], "exact"
            duplicates += 1
        elif fp and fp in first_by_fingerprint:
            entry["duplicate_of"], entry["duplicate_kind"] = first_by_fingerprint[fp], "near"
            duplicates += 1
        if sha:
            first_by_sha.setdefault(sha, entry["file"])
        if fp:
            first_by_fingerprint.setdefault(fp, entry["file"])
    return duplicates


def run_extract(input_path: Path, out_dir: Path, options: ExtractOptions) -> dict[str, Any]:
    """Extract a file or a folder into `out_dir` and write extract-report.json there."""
    out_dir.mkdir(parents=True, exist_ok=True)
    started = utc_now()
    entries: list[dict[str, Any]] = []
    for path, name in iter_input_files(input_path, exclude=out_dir):
        entry: dict[str, Any] = {"file": name, "status": None, "reason": None, "format": None}
        try:
            entry["sha256"] = sha256_file(path)
            fmt = entry["format"] = detect_format(path)
            if fmt not in EXTRACTABLE:
                entry["status"], entry["reason"] = "skipped", skip_reason(fmt)
            else:
                document = extract_one(path, name, options, sha256=entry["sha256"], fmt=fmt)
                output = out_dir / f"{name}.hbif.json"
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_text(json.dumps(document, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
                quality = document["quality"]
                entry.update(
                    status=quality["status"],
                    reason="low_quality" if quality["status"] == "failed" else None,
                    score=quality["score"],
                    pages=quality["page_count"],
                    headings=quality["heading_count"],
                    page_number_source=quality["page_number_source"],
                    warnings=quality["warnings"],
                    fingerprint=document["source"]["fingerprint"],
                    output=output.relative_to(out_dir).as_posix(),
                )
        except ExtractionError as exc:
            entry["status"], entry["reason"] = "failed", exc.reason
        entries.append(entry)

    duplicates = _mark_duplicates(entries)
    statuses = Counter(entry["status"] for entry in entries)
    report = {
        "tool": TOOL_NAME,
        "normalizer_version": NORMALIZER_VERSION,
        "options": asdict(options),
        "started_at": started,
        "finished_at": utc_now(),
        "counts": {
            "files": len(entries),
            "ok": statuses.get("ok", 0),
            "needs_review": statuses.get("needs_review", 0),
            "failed": statuses.get("failed", 0),
            "skipped": statuses.get("skipped", 0),
            "duplicates": duplicates,
        },
        "failure_reasons": dict(Counter(e["reason"] for e in entries if e["status"] == "failed")),
        "files": entries,
    }
    (out_dir / REPORT_FILE).write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return report
