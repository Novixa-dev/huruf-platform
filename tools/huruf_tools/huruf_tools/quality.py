"""Quality score for one extracted work (pure, no I/O).

Spec: docs/07-content/book-import-runbook.md §3. Four components of 25 points each:
Arabic ratio, structure, metadata and sanity. Score >= 70 is "ok", 40-69 "needs_review",
below 40 "failed" (likely scanned or broken).
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass

OK_THRESHOLD = 70
FAIL_THRESHOLD = 40
MAX_PAGES = 5000


@dataclass(frozen=True)
class QualityInput:
    arabic_ratio: float
    page_count: int
    empty_pages: int
    virtual_pages: bool
    heading_count: int
    has_title: bool
    has_contributor: bool
    has_year_or_publisher: bool
    garbage_ratio: float


@dataclass(frozen=True)
class QualityResult:
    score: int
    status: str  # "ok" | "needs_review" | "failed"
    warnings: list[str]


def garbage_ratio(text: str) -> float:
    """Share of non-space characters that look like extraction garbage.

    Counts U+FFFD, private-use, unassigned, surrogate and control characters, plus Latin
    Extended-B (U+0180-U+024F), where broken Arabic glyph maps in PDFs typically land.
    """
    total = bad = 0
    for ch in text:
        if ch.isspace():
            continue
        total += 1
        category = unicodedata.category(ch)
        if ch == "�" or category in ("Co", "Cn", "Cs", "Cc") or 0x0180 <= ord(ch) <= 0x024F:
            bad += 1
    return round(bad / total, 4) if total else 0.0


def assess(q: QualityInput) -> QualityResult:
    warnings: list[str] = []

    # Arabic ratio (25): full at >= 0.8, zero at <= 0.3, linear in between.
    if q.arabic_ratio >= 0.8:
        arabic = 25
    elif q.arabic_ratio <= 0.3:
        arabic = 0
    else:
        arabic = round(25 * (q.arabic_ratio - 0.3) / 0.5)
    if q.arabic_ratio < 0.8:
        warnings.append("low_arabic_ratio")

    # Structure (25): TOC with >= 3 headings (15) + real page boundaries, not virtual (10).
    structure = (15 if q.heading_count >= 3 else 0) + (0 if q.virtual_pages else 10)
    if q.heading_count < 3:
        warnings.append("few_headings")
    if q.virtual_pages:
        warnings.append("virtual_pages")

    # Metadata (25): title 10, at least one contributor 10, year or publisher 5.
    metadata = (10 if q.has_title else 0) + (10 if q.has_contributor else 0)
    metadata += 5 if q.has_year_or_publisher else 0
    if not q.has_title:
        warnings.append("no_metadata_title")
    if not q.has_contributor:
        warnings.append("no_contributors")

    # Sanity (25): page count in range (10), empty pages <= 2% (10), garbage <= 1% (5).
    sanity = 0
    if 1 <= q.page_count <= MAX_PAGES:
        sanity += 10
    else:
        warnings.append("page_count_out_of_range")
    if q.page_count and q.empty_pages / q.page_count <= 0.02:
        sanity += 10
    else:
        warnings.append("empty_pages")
    if q.garbage_ratio <= 0.01:
        sanity += 5
    else:
        warnings.append("garbage_text")

    score = arabic + structure + metadata + sanity
    if score >= OK_THRESHOLD:
        status = "ok"
    elif score >= FAIL_THRESHOLD:
        status = "needs_review"
    else:
        status = "failed"
    return QualityResult(score=score, status=status, warnings=warnings)
