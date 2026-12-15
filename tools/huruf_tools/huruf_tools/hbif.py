"""HBIF 1.0 documents: build and validate (pure apart from reading the bundled schema).

Contract: huruf_tools/schemas/hbif-1.0.schema.json, documented in
docs/02-architecture/import-pipeline.md §3. Laravel ingests only valid HBIF.
"""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from jsonschema import Draft202012Validator

from .schemas import load_hbif_schema
from .structure import Page, Structure

HBIF_VERSION = "1.0"
MAX_MESSAGE_CHARS = 80


def _short(message: str) -> str:
    return message if len(message) <= MAX_MESSAGE_CHARS else message[:MAX_MESSAGE_CHARS] + "…"


def empty_metadata() -> dict[str, Any]:
    return {
        "title": None,
        "subtitle": None,
        "type": "book",
        "language": "ar",
        "contributors": [],
        "publisher": None,
        "year_hijri": None,
        "year_gregorian": None,
        "edition": None,
        "categories": [],
        "keywords": [],
        "description": None,
        "ai_suggested": [],
    }


def build_document(
    *, source: dict[str, Any], metadata: dict[str, Any], structure: Structure, quality: dict[str, Any]
) -> dict[str, Any]:
    """Assemble an HBIF document across one or more volumes."""
    by_volume: dict[int, list[Page]] = defaultdict(list)
    for page in structure.pages:
        by_volume[page.volume].append(page)

    volumes = []
    for number in sorted(by_volume):
        pages = [
            {
                "seq": p.seq,
                "printed_number": p.printed_number,
                "text": p.text,
                "footnotes": list(p.footnotes) if p.footnotes else None,
            }
            for p in by_volume[number]
        ]
        volumes.append({"number": number, "title": None, "pages": pages})

    toc = [
        {"title": t.title, "level": t.level, "volume": t.volume, "page_seq": t.page_seq}
        for t in structure.toc
    ]
    return {
        "hbif_version": HBIF_VERSION,
        "source": source,
        "metadata": metadata,
        "volumes": volumes,
        "toc": toc,
        "quality": quality,
    }


def validate(document: Any) -> list[str]:
    """Return a list of human-readable problems; an empty list means the document is valid."""
    validator = Draft202012Validator(load_hbif_schema())
    # Messages can quote the offending value (possibly book text): keep them short.
    errors = [
        f"{'/'.join(str(part) for part in error.absolute_path) or '<root>'}: {_short(error.message)}"
        for error in sorted(validator.iter_errors(document), key=lambda e: [str(p) for p in e.absolute_path])
    ]
    if errors:
        return errors

    # Semantic checks the schema cannot express.
    numbers = [v["number"] for v in document["volumes"]]
    if len(numbers) != len(set(numbers)):
        errors.append("volumes: volume numbers must be unique")
    page_seqs: dict[int, set[int]] = {}
    total_pages = 0
    for volume in document["volumes"]:
        seqs = [p["seq"] for p in volume["pages"]]
        if seqs != list(range(1, len(seqs) + 1)):
            errors.append(f"volumes/{volume['number']}: page seq must run 1..{len(seqs)} without gaps")
        page_seqs[volume["number"]] = set(seqs)
        total_pages += len(seqs)
    for i, entry in enumerate(document["toc"]):
        if entry["page_seq"] not in page_seqs.get(entry["volume"], set()):
            errors.append(f"toc/{i}: points to a page that does not exist")
    if document["quality"]["page_count"] != total_pages:
        errors.append("quality/page_count: does not match the number of pages")
    return errors
