"""Command line: `python3 -m huruf_tools <command>`. The only module that reads argv or prints."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import TOOL_NAME
from .arabic import NORMALIZER_VERSION, clean_display, normalize_with_offsets
from .structure import DEFAULT_TARGET_PAGE_CHARS, MARKER_POSITIONS, MIN_TARGET_PAGE_CHARS


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python3 -m huruf_tools",
        description="Huruf import tooling: Arabic normalizer, corpus audit, extraction to HBIF.",
    )
    parser.add_argument(
        "--version", action="version", version=f"{TOOL_NAME} (normalizer v{NORMALIZER_VERSION})"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("normalize", help="print the search key (default) or the display form of TEXT")
    p.add_argument("text")
    p.add_argument("--display", action="store_true", help="print clean_display() instead of search_key()")
    p.add_argument("--no-fold-teh-marbuta", action="store_true", help="keep ة (default folds ة → ه)")
    p.add_argument("--fold-hamza-carriers", action="store_true", help="fold ؤ → و and ئ → ي")
    p.add_argument("--offsets", action="store_true", help="print JSON with the key and source offsets")

    p = sub.add_parser("audit", help="audit a batch folder: formats, scanned files, duplicates, scenario")
    p.add_argument("input", type=Path, help="batch folder, e.g. data/raw/b01-sample")
    p.add_argument("--out", type=Path, required=True, help="report folder, e.g. data/reports/b01-sample")

    p = sub.add_parser("extract", help="extract a file or a batch folder into HBIF JSON files")
    p.add_argument("input", type=Path, help="a file or a batch folder")
    p.add_argument("--out", type=Path, required=True, help="output folder, e.g. data/hbif/b01-sample")
    p.add_argument("--page-marker-position", choices=MARKER_POSITIONS, default="end")
    p.add_argument("--target-page-chars", type=int, default=DEFAULT_TARGET_PAGE_CHARS)
    p.add_argument("--encoding", help="force the encoding of .txt files, e.g. cp1256")

    p = sub.add_parser("validate", help="validate HBIF files (files or folders)")
    p.add_argument("paths", nargs="+", type=Path)
    return parser


def _cmd_normalize(args: argparse.Namespace) -> int:
    if args.display:
        print(clean_display(args.text))
        return 0
    key, offsets = normalize_with_offsets(
        args.text,
        fold_teh_marbuta=not args.no_fold_teh_marbuta,
        fold_hamza_carriers=args.fold_hamza_carriers,
    )
    print(json.dumps({"key": key, "offsets": offsets}, ensure_ascii=False) if args.offsets else key)
    return 0


def _cmd_audit(args: argparse.Namespace) -> int:
    from .audit import REPORT_MD, run_audit

    if not args.input.is_dir():
        print(f"error: {args.input} is not a folder", file=sys.stderr)
        return 2
    summary = run_audit(args.input, args.out)["summary"]
    print(
        f"Audited {summary['files']} files ({summary['books']} books): "
        f"text {summary['text_share']:.0%}, scanned/unextractable "
        f"{summary['scanned_or_unextractable_share']:.0%}, scenario {summary['scenario']}."
    )
    print(f"Report: {args.out / REPORT_MD}")
    return 0


def _cmd_extract(args: argparse.Namespace) -> int:
    from .pipeline import REPORT_FILE, ExtractOptions, run_extract

    if not args.input.exists():
        print(f"error: {args.input} does not exist", file=sys.stderr)
        return 2
    if args.target_page_chars < MIN_TARGET_PAGE_CHARS:
        print(f"error: --target-page-chars must be at least {MIN_TARGET_PAGE_CHARS}", file=sys.stderr)
        return 2
    options = ExtractOptions(
        page_marker_position=args.page_marker_position,
        target_page_chars=args.target_page_chars,
        encoding=args.encoding,
    )
    counts = run_extract(args.input, args.out, options)["counts"]
    print(
        f"Extracted {counts['files']} files: ok {counts['ok']}, needs_review {counts['needs_review']}, "
        f"failed {counts['failed']}, skipped {counts['skipped']}, duplicates {counts['duplicates']}."
    )
    print(f"Report: {args.out / REPORT_FILE}")
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    from .hbif import validate

    targets: list[Path] = []
    for path in args.paths:
        targets.extend(sorted(path.rglob("*.hbif.json")) if path.is_dir() else [path])
    if not targets:
        print("error: no HBIF files found", file=sys.stderr)
        return 2
    invalid = 0
    for target in targets:
        try:
            errors = validate(json.loads(target.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError) as exc:
            errors = [f"cannot read: {type(exc).__name__}"]
        if errors:
            invalid += 1
            print(
                f"INVALID {target}: {errors[0]}" + (f" (+{len(errors) - 1} more)" if len(errors) > 1 else "")
            )
        else:
            print(f"OK      {target}")
    print(f"{len(targets) - invalid}/{len(targets)} valid")
    return 1 if invalid else 0


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    args = _parser().parse_args(argv)
    handlers = {
        "normalize": _cmd_normalize,
        "audit": _cmd_audit,
        "extract": _cmd_extract,
        "validate": _cmd_validate,
    }
    return handlers[args.command](args)
