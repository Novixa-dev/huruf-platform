"""PDF extraction with PyMuPDF (optional dependency, imported lazily).

Per physical page: text blocks become paragraphs; a bare number in the header or footer
becomes the printed page number; running headers/footers repeated on most pages are dropped.
Right-to-left lines are repaired the way MuPDF needs (see the notes above fix_rtl_line in
arabic.py): reversed documents are detected as a whole and restored, otherwise Arabic-Indic
numbers, brackets and mixed-direction run order are fixed per line. Word-initial lam-alef
ligature artifacts («األول») are repaired. A document whose pages mostly have no text layer
is reported as scanned (OCR is a Phase 2 pipeline, FR-IMP-07).
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

from ..arabic import (
    arabic_ratio,
    clean_display,
    fix_rtl_line,
    looks_reversed,
    repair_lam_alef_artifacts,
    search_key,
    unreverse_line,
)
from ..model import ExtractionError, PageBreak, Paragraph, RawDocument
from .hints import property_hints

SCANNED_PAGE_CHARS = 20  # fewer non-space characters than this: the page has no text layer
SCANNED_DOCUMENT_SHARE = 0.5  # more scanned pages than this share: the document is scanned

_D = "0-9٠-٩۰-۹"
_TO_WESTERN = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")
_PAGE_NUMBER = re.compile(rf"^\s*[-–—(\[]?\s*([{_D}]{{1,4}})\s*[-–—)\]]?\s*$")
_ANY_NUMBER = re.compile(rf"[{_D}]{{1,4}}")


def import_pymupdf():
    try:
        import pymupdf
    except ImportError:
        try:
            import fitz as pymupdf  # older PyMuPDF releases
        except ImportError as exc:
            raise ExtractionError("dependency_missing", "pip install 'huruf-tools[pdf]'") from exc
    return pymupdf


def page_blocks(page) -> list[str]:
    """Text blocks of one page (image blocks dropped), lines still separated by newlines.

    Presentation forms (U+FB50-U+FEFC) and non-breaking spaces emitted by legacy Arabic PDF
    font maps (and MuPDF 1.29+) are normalized up front so RTL reordering and lam-alef repairs
    see standard base Arabic letters.
    """
    cleaned: list[str] = []
    for b in page.get_text("blocks"):
        if len(b) > 6 and b[6] == 0 and b[4].strip():
            text = clean_display(b[4]).replace("\u00a0", " ")
            if text.strip():
                cleaned.append(text)
    return cleaned


def _chars(blocks: list[str]) -> int:
    return sum(len("".join(b.split())) for b in blocks)


def _running_key(text: str) -> str:
    return re.sub(r"[0-9]+", "#", search_key(text))


def extract_pdf(path: Path) -> RawDocument:
    pymupdf = import_pymupdf()
    try:
        document = pymupdf.open(str(path))
    except Exception as exc:  # PyMuPDF raises several types for damaged files
        raise ExtractionError("unreadable_pdf", type(exc).__name__) from exc
    with document:
        if document.needs_pass:
            raise ExtractionError("encrypted_pdf")
        pages = [page_blocks(page) for page in document]
        properties = document.metadata or {}
    if not pages:
        raise ExtractionError("no_pages")

    raw = RawDocument(format="pdf", paged=True)
    scanned = sum(1 for blocks in pages if _chars(blocks) < SCANNED_PAGE_CHARS)
    if scanned / len(pages) > SCANNED_DOCUMENT_SHARE:
        raise ExtractionError("scanned", f"{scanned}/{len(pages)} pages have no text layer")
    if scanned:
        raw.warnings.append(f"scanned_pages:{scanned}")

    all_text = "\n".join(b for blocks in pages for b in blocks)
    reversed_text = looks_reversed(all_text)
    rtl_document = arabic_ratio(all_text) >= 0.5
    if reversed_text:
        raw.warnings.append("reversed_text_fixed")
    repairs = reordered = 0
    repaired_pages: list[list[str]] = []
    for blocks in pages:
        repaired: list[str] = []
        for block in blocks:
            lines = [line.strip() for line in block.split("\n") if line.strip()]
            if reversed_text:
                lines = [unreverse_line(line) for line in lines]
            else:
                results = [fix_rtl_line(line, rtl_paragraph=rtl_document or None) for line in lines]
                reordered += sum(1 for _, changed in results if changed)
                lines = [line for line, _ in results]
            text, fixed = repair_lam_alef_artifacts(" ".join(lines))
            repairs += fixed
            repaired.append(text)
        repaired_pages.append(repaired)

    # Running headers/footers: the same first or last block (digits masked) on most pages.
    edges = Counter(_running_key(b[0]) for b in repaired_pages if b) + Counter(
        _running_key(b[-1]) for b in repaired_pages if len(b) > 1
    )
    threshold = max(3, len(pages) // 2)
    running = {k for k, n in edges.items() if n >= threshold and k.replace("#", "").strip()}

    for blocks in repaired_pages:
        printed: str | None = None
        for index in (-1, 0):  # footer first, then header
            if blocks and (m := _PAGE_NUMBER.match(blocks[index])):
                printed = printed or m.group(1).translate(_TO_WESTERN)
                blocks.pop(index)
        for index in (0, -1):
            if blocks and _running_key(blocks[index]) in running:
                number = _ANY_NUMBER.search(blocks[index])
                if printed is None and number:
                    printed = number.group(0).translate(_TO_WESTERN)
                blocks.pop(index)
        raw.blocks.extend(Paragraph(block) for block in blocks)
        raw.blocks.append(PageBreak(printed))

    if reordered:
        raw.warnings.append(f"rtl_lines_reordered:{reordered}")
    if repairs:
        raw.warnings.append(f"lam_alef_artifacts:{repairs}")
    raw.metadata_hints = property_hints(properties.get("title"), properties.get("author"))
    return raw
