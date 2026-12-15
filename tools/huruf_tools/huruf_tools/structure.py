"""Pages and table of contents for extracted documents (pure, no I/O).

Spec: docs/02-architecture/import-pipeline.md §2, stage 5. Page boundaries, in order of
preference:
1. physical or database pages (Shamela, PDF: `RawDocument.paged`);
2. page markers, when a document has at least two: «[ص: 12]» (inline or on its own line),
   «(ص 12)» and «-- 12 --» (on their own line only, so citations are not mistaken for pages);
3. explicit page breaks, when they are dense enough to be real pages;
4. virtual pages of about `target_page_chars` characters, cut at paragraph boundaries.

Headings come from authoritative TOC tables (Shamela `toc_hints`), Word styles
(Heading N / «عنوان N»), keyword lines (الباب، الفصل، المبحث، المطلب، المقدمة، الخاتمة، تمهيد،
القسم، الجزء) and, when the document has no heading styles, short bold lines.
"""

from __future__ import annotations

import itertools
import re
from collections import Counter
from dataclasses import dataclass, field

from .arabic import search_key
from .model import PageBreak, Paragraph, RawDocument, TocHint

MARKER_POSITIONS = ("end", "start")
DEFAULT_TARGET_PAGE_CHARS = 1800
MIN_TARGET_PAGE_CHARS = 200

_D = "0-9٠-٩۰-۹"
_TO_WESTERN = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")

_BRACKET = re.compile(rf"\[\s*ص\s*[:.]?\s*([{_D}]{{1,5}})\s*\]")
_LINE_BRACKET = re.compile(rf"^\s*\[\s*ص\s*[:.]?\s*([{_D}]{{1,5}})\s*\]\s*$")
_LINE_PAREN = re.compile(rf"^\s*\(\s*ص\s*[:.]?\s*([{_D}]{{1,5}})\s*\)\s*$")
_LINE_DASHES = re.compile(rf"^\s*[-–—]{{1,3}}\s*([{_D}]{{1,5}})\s*[-–—]{{1,3}}\s*$")
_LINE_MARKERS = (_LINE_BRACKET, _LINE_PAREN, _LINE_DASHES)

_HEADING_STYLE = re.compile(r"^(?:heading|عنوان)\s*([1-6])$", re.IGNORECASE)
_HEADING_KEYWORDS = tuple(
    (search_key(word), level)
    for word, level in (
        ("الجزء", 1),
        ("القسم", 1),
        ("الباب", 1),
        ("المقدمة", 1),
        ("مقدمة", 1),
        ("التمهيد", 1),
        ("تمهيد", 1),
        ("الخاتمة", 1),
        ("خاتمة", 1),
        ("الفصل", 2),
        ("فصل", 2),
        ("المبحث", 3),
        ("مبحث", 3),
        ("المطلب", 4),
        ("مطلب", 4),
    )
)


@dataclass
class Page:
    seq: int
    printed_number: str | None
    paragraphs: list[Paragraph] = field(default_factory=list)
    volume: int = 1
    footnotes: list[str] | None = None

    @property
    def text(self) -> str:
        return "\n".join(p.text for p in self.paragraphs)


@dataclass(frozen=True)
class TocEntry:
    title: str
    level: int
    page_seq: int
    volume: int = 1


@dataclass
class Structure:
    pages: list[Page]
    toc: list[TocEntry]
    page_number_source: str  # "shamela" | "pdf" | "markers" | "breaks" | "virtual"
    warnings: list[str] = field(default_factory=list)

    @property
    def virtual_pages(self) -> bool:
        return self.page_number_source == "virtual"


@dataclass(frozen=True, slots=True)
class _Marker:
    number: str


# --- page markers ------------------------------------------------------------------------


def _line_marker(text: str) -> str | None:
    for rx in _LINE_MARKERS:
        m = rx.match(text)
        if m:
            return m.group(1).translate(_TO_WESTERN)
    return None


def _split_markers(paragraph: Paragraph) -> list[Paragraph | _Marker]:
    number = _line_marker(paragraph.text)
    if number is not None:
        return [_Marker(number)]
    matches = list(_BRACKET.finditer(paragraph.text))
    if not matches:
        return [paragraph]
    items: list[Paragraph | _Marker] = []
    pos = 0
    for m in matches:
        before = paragraph.text[pos : m.start()].strip()
        if before:
            items.append(Paragraph(before, paragraph.style, paragraph.bold))
        items.append(_Marker(m.group(1).translate(_TO_WESTERN)))
        pos = m.end()
    rest = paragraph.text[pos:].strip()
    if rest:
        items.append(Paragraph(rest, paragraph.style, paragraph.bold))
    return items


def marker_stats(text: str) -> dict[str, int]:
    """Count page markers by style: bracket «[ص: 12]», paren «(ص 12)», dashes «-- 12 --»."""
    stats = {"bracket": len(_BRACKET.findall(text)), "paren": 0, "dashes": 0}
    for line in text.splitlines():
        if _LINE_PAREN.match(line):
            stats["paren"] += 1
        elif _LINE_DASHES.match(line):
            stats["dashes"] += 1
    return stats


def _marker_spans(text: str) -> list[tuple[int, int]]:
    spans = [m.span() for m in _BRACKET.finditer(text)]
    offset = 0
    for line in text.splitlines(keepends=True):
        if _LINE_PAREN.match(line) or _LINE_DASHES.match(line):
            spans.append((offset, offset + len(line)))
        offset += len(line)
    return sorted(spans)


def guess_marker_position(text: str) -> str:
    """Guess whether page markers close their page ("end") or open it ("start")."""
    spans = _marker_spans(text)
    if len(spans) < 2:
        return "unknown"
    gaps = [b[0] - a[1] for a, b in itertools.pairwise(spans)]
    average = sum(gaps) / len(gaps)
    if average <= 0:
        return "unknown"
    before = len(text[: spans[0][0]].strip())
    after = len(text[spans[-1][1] :].strip())
    if before >= 0.5 * average and after <= 0.25 * average:
        return "end"
    if before <= 0.25 * average and after >= 0.5 * average:
        return "start"
    return "unknown"


def _marker_pages(
    items: list[Paragraph | _Marker], position: str
) -> tuple[list[list[Paragraph]], list[str | None]]:
    groups: list[list[Paragraph]] = []
    numbers: list[str | None] = []
    current: list[Paragraph] = []
    if position == "end":
        last: str | None = None
        for item in items:
            if isinstance(item, _Marker):
                groups.append(current)
                numbers.append(item.number)
                current, last = [], item.number
            else:
                current.append(item)
        if any(p.text.strip() for p in current):
            groups.append(current)
            numbers.append(str(int(last) + 1) if last and last.isdigit() else None)
        return groups, numbers
    number: str | None = None
    started = False
    for item in items:
        if isinstance(item, _Marker):
            if started or any(p.text.strip() for p in current):
                groups.append(current)
                numbers.append(number)
            current, number, started = [], item.number, True
        else:
            current.append(item)
    if started or any(p.text.strip() for p in current):
        groups.append(current)
        numbers.append(number)
    return groups, numbers


def _discontinuities(numbers: list[str | None]) -> int:
    values = [int(n) for n in numbers if n is not None and n.isdigit()]
    return sum(1 for a, b in itertools.pairwise(values) if b != a + 1)


# --- breaks and virtual pages --------------------------------------------------------------


def _split_at_breaks(blocks: list[Paragraph | PageBreak]) -> list[list[Paragraph]]:
    groups: list[list[Paragraph]] = [[]]
    for block in blocks:
        if isinstance(block, PageBreak):
            groups.append([])
        else:
            groups[-1].append(block)
    return [g for g in groups if any(p.text.strip() for p in g)]


def _split_long(paragraph: Paragraph, target: int) -> list[Paragraph]:
    text = paragraph.text
    if len(text) <= int(target * 1.5):
        return [paragraph]
    pieces: list[Paragraph] = []
    while len(text) > int(target * 1.5):
        cut = text.rfind(" ", int(target * 0.5), target)
        if cut <= 0:
            cut = target
        pieces.append(Paragraph(text[:cut].strip(), paragraph.style, paragraph.bold))
        text = text[cut:].strip()
    if text:
        pieces.append(Paragraph(text, paragraph.style, paragraph.bold))
    return pieces


def _virtual_pages(blocks: list[Paragraph | PageBreak], target: int) -> list[list[Paragraph]]:
    pages: list[list[Paragraph]] = []
    current: list[Paragraph] = []
    size = 0

    def close() -> None:
        nonlocal current, size
        if any(p.text.strip() for p in current):
            pages.append(current)
        current, size = [], 0

    for block in blocks:
        if isinstance(block, PageBreak):
            close()
            continue
        for piece in _split_long(block, target):
            if current and size + len(piece.text) > int(target * 1.5):
                close()
            current.append(piece)
            size += len(piece.text) + 1
            if size >= target:
                close()
    close()
    return pages


def _physical_pages(
    blocks: list[Paragraph | PageBreak],
) -> list[tuple[list[Paragraph], str | None, int, list[str] | None]]:
    out: list[tuple[list[Paragraph], str | None, int, list[str] | None]] = []
    current: list[Paragraph] = []
    last_volume = 1
    for block in blocks:
        if isinstance(block, PageBreak):
            last_volume = max(1, block.volume)
            notes = list(block.footnotes) if block.footnotes else None
            out.append((current, block.printed_number, last_volume, notes))
            current = []
        else:
            current.append(block)
    if current:
        out.append((current, None, last_volume, None))
    return out


# --- headings ------------------------------------------------------------------------------


def _style_level(p: Paragraph) -> int | None:
    if not p.style:
        return None
    m = _HEADING_STYLE.match(p.style.strip())
    return int(m.group(1)) if m else None


_TOC_LINE = re.compile(r"\.{4,}|…{2,}|\t\s*[0-9٠-٩]+\s*$")


def _is_toc_paragraph(p: Paragraph) -> bool:
    """Lines of a printed table of contents («المقدمة ...... 5») are not headings."""
    return bool((p.style and p.style.lower().startswith("toc")) or _TOC_LINE.search(p.text))


def _keyword_level(p: Paragraph) -> int | None:
    text = p.text.strip()
    if not text or len(text) > 80 or len(text.split()) > 12 or _is_toc_paragraph(p):
        return None
    key = search_key(text)
    for keyword, level in _HEADING_KEYWORDS:
        if key == keyword or key.startswith(keyword + " "):
            return level
    return None


def _bold_level(p: Paragraph) -> int | None:
    text = p.text.strip()
    if not p.bold or not 2 <= len(text) <= 60 or len(text.split()) > 8 or _is_toc_paragraph(p):
        return None
    if text.endswith((".", "،", "؛")) or not any(c.isalpha() for c in text):
        return None
    return 2


def _clean_title(text: str) -> str:
    return " ".join(text.split()).strip(" :.،-–—")[:200]


def detect_toc(pages: list[Page]) -> list[TocEntry]:
    has_styles = any(_style_level(p) for page in pages for p in page.paragraphs)
    entries: list[TocEntry] = []
    for page in pages:
        for p in page.paragraphs:
            level = _style_level(p) or _keyword_level(p) or (None if has_styles else _bold_level(p))
            if not level:
                continue
            title = _clean_title(p.text)
            if title and not (
                entries
                and entries[-1].title == title
                and entries[-1].page_seq == page.seq
                and entries[-1].volume == page.volume
            ):
                entries.append(TocEntry(title=title, level=level, page_seq=page.seq, volume=page.volume))
    return entries


def _toc_from_hints(hints: list[TocHint], pages: list[Page]) -> list[TocEntry]:
    valid_targets = {(p.volume, p.seq) for p in pages}
    entries: list[TocEntry] = []
    for hint in hints:
        title = _clean_title(hint.title)
        if not title or (hint.volume, hint.page_seq) not in valid_targets:
            continue
        level = min(max(int(hint.level), 1), 6)
        entries.append(TocEntry(title=title, level=level, page_seq=hint.page_seq, volume=hint.volume))
    return entries


# --- entry point ---------------------------------------------------------------------------


def build_structure(
    raw: RawDocument,
    *,
    marker_position: str = "end",
    target_page_chars: int = DEFAULT_TARGET_PAGE_CHARS,
) -> Structure:
    """Split a RawDocument into pages and detect (or preserve) its table of contents."""
    if marker_position not in MARKER_POSITIONS:
        raise ValueError(f"marker_position must be one of {MARKER_POSITIONS}")
    if target_page_chars < MIN_TARGET_PAGE_CHARS:
        raise ValueError(f"target_page_chars must be at least {MIN_TARGET_PAGE_CHARS}")

    warnings: list[str] = []
    if raw.paged:
        physical = _physical_pages(raw.blocks) or [([], None, 1, None)]
        seq_per_vol: Counter[int] = Counter()
        pages: list[Page] = []
        for group, printed, vol, notes in physical:
            seq_per_vol[vol] += 1
            pages.append(
                Page(
                    seq=seq_per_vol[vol],
                    printed_number=printed,
                    paragraphs=group,
                    volume=vol,
                    footnotes=notes,
                )
            )
        source = raw.page_number_source or "pdf"
        toc = _toc_from_hints(raw.toc_hints, pages) if raw.toc_hints else detect_toc(pages)
        return Structure(pages=pages, toc=toc, page_number_source=source, warnings=warnings)

    numbers: list[str | None]
    items: list[Paragraph | PageBreak | _Marker] = []
    for block in raw.blocks:
        items.extend([block] if isinstance(block, PageBreak) else _split_markers(block))
    markers = sum(isinstance(i, _Marker) for i in items)
    if markers >= 2:
        groups, numbers = _marker_pages([i for i in items if not isinstance(i, PageBreak)], marker_position)
        source = "markers"
        if _discontinuities(numbers) > max(1, len(numbers) // 10):
            warnings.append("page_numbers_not_continuous")
    else:
        if markers == 1:
            warnings.append("single_page_marker_ignored")
        flow = [i for i in items if not isinstance(i, _Marker)]
        by_breaks = _split_at_breaks(flow)
        total = sum(len(p.text) for g in by_breaks for p in g)
        if len(by_breaks) >= 2 and total / len(by_breaks) <= 3 * target_page_chars:
            groups, source = by_breaks, "breaks"
        else:
            groups, source = _virtual_pages(flow, target_page_chars), "virtual"
        numbers = [None] * len(groups)

    if not groups:
        groups, numbers = [[]], [None]
    pages = [Page(seq=i + 1, printed_number=numbers[i], paragraphs=g) for i, g in enumerate(groups)]
    return Structure(pages=pages, toc=detect_toc(pages), page_number_source=source, warnings=warnings)
