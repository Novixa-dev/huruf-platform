"""Pages and TOC: markers, breaks, virtual pages, physical pages and heading detection."""

from __future__ import annotations

import pytest

from huruf_tools.model import PageBreak, Paragraph, RawDocument
from huruf_tools.structure import build_structure, guess_marker_position, marker_stats

from .conftest import SENTENCES

P = Paragraph


def raw(*blocks, paged: bool = False) -> RawDocument:
    return RawDocument(format="docx", blocks=list(blocks), paged=paged)


def texts(structure) -> list[str]:
    return [page.text for page in structure.pages]


def test_line_markers_at_page_end() -> None:
    s = build_structure(raw(P("أ"), P("[ص: 1]"), P("ب"), P("[ص: 2]"), P("ج")))
    assert s.page_number_source == "markers"
    assert texts(s) == ["أ", "ب", "ج"]
    assert [p.printed_number for p in s.pages] == ["1", "2", "3"]  # trailing page gets last + 1


def test_line_markers_at_page_start() -> None:
    s = build_structure(raw(P("مقدمة"), P("[ص: 1]"), P("أ"), P("[ص: 2]"), P("ب")), marker_position="start")
    assert texts(s) == ["مقدمة", "أ", "ب"]
    assert [p.printed_number for p in s.pages] == [None, "1", "2"]  # front matter has no number


def test_inline_bracket_markers_split_paragraphs() -> None:
    s = build_structure(raw(P("نهاية الأولى [ص: 1] بداية الثانية [ص: 2]"), P("بقية")))
    assert texts(s) == ["نهاية الأولى", "بداية الثانية", "بقية"]


def test_other_marker_styles_on_their_own_line() -> None:
    s = build_structure(raw(P("أ"), P("(ص ١)"), P("ب"), P("-- ٢ --"), P("ج")))
    assert [p.printed_number for p in s.pages] == ["1", "2", "3"]


def test_inline_parenthesis_citation_is_not_a_marker() -> None:
    s = build_structure(raw(P("انظر تاريخ المدن (ص 12) وما بعدها."), P("نص آخر (ص 13) هنا.")))
    assert s.page_number_source == "virtual"
    assert "(ص 12)" in s.pages[0].text


def test_single_marker_is_ignored_with_a_warning() -> None:
    s = build_structure(raw(P("أ"), P("[ص: 5]"), P("ب")))
    assert s.page_number_source == "virtual"
    assert "single_page_marker_ignored" in s.warnings


def test_discontinuous_page_numbers_warn() -> None:
    blocks = []
    for n in (1, 2, 9, 3, 20, 4):
        blocks += [P("نص"), P(f"[ص: {n}]")]
    assert "page_numbers_not_continuous" in build_structure(raw(*blocks)).warnings


def test_dense_page_breaks_become_pages() -> None:
    s = build_structure(raw(P(SENTENCES[0]), PageBreak(), P(SENTENCES[1]), PageBreak(), P(SENTENCES[2])))
    assert s.page_number_source == "breaks"
    assert len(s.pages) == 3
    assert all(p.printed_number is None for p in s.pages)


def test_virtual_pages_keep_all_text_and_respect_the_target() -> None:
    paragraphs = [P(SENTENCES[i % 4] * 5) for i in range(12)]  # ~400-450 chars each
    s = build_structure(raw(*paragraphs), target_page_chars=1000)
    assert s.virtual_pages and len(s.pages) > 3
    assert all(len(p.text) <= 1500 + 2 * 450 for p in s.pages)
    assert "\n".join(texts(s)) == "\n".join(p.text for p in paragraphs)


def test_a_very_long_paragraph_is_split() -> None:
    long_text = " ".join(SENTENCES * 20)
    s = build_structure(raw(P(long_text)), target_page_chars=1000)
    assert len(s.pages) >= 5
    assert " ".join(texts(s)).split() == long_text.split()


def test_physical_pages_keep_printed_numbers() -> None:
    s = build_structure(raw(P("أ"), PageBreak("7"), P("ب"), PageBreak(None), paged=True))
    assert s.page_number_source == "pdf"
    assert [(p.seq, p.printed_number, p.text) for p in s.pages] == [(1, "7", "أ"), (2, None, "ب")]


def test_empty_document_has_one_empty_page() -> None:
    s = build_structure(raw())
    assert len(s.pages) == 1 and s.pages[0].text == ""


def test_invalid_options() -> None:
    with pytest.raises(ValueError):
        build_structure(raw(P("أ")), marker_position="middle")
    with pytest.raises(ValueError):
        build_structure(raw(P("أ")), target_page_chars=50)


# --- headings ------------------------------------------------------------------------------


def test_headings_from_styles_and_keywords() -> None:
    s = build_structure(
        raw(
            P("المقدمة", style="Heading 1"),
            P(SENTENCES[0]),
            P("الفصل الأول: النشأة"),
            P(SENTENCES[1]),
            P("المبحث الثاني"),
            P("عنوان فرعي", style="عنوان 2"),
            P(
                "الفصل في هذه المسألة يحتاج إلى نظر طويل في المصادر والمراجع المتعددة التي تناولت الموضوع من جوانبه كلها."
            ),
        )
    )
    assert [(t.title, t.level) for t in s.toc] == [
        ("المقدمة", 1),
        ("الفصل الأول: النشأة", 2),
        ("المبحث الثاني", 3),
        ("عنوان فرعي", 2),
    ]


def test_printed_toc_lines_are_not_headings() -> None:
    s = build_structure(raw(P("المقدمة ........ 5"), P("الفصل الأول\t12", style="TOC 1")))
    assert s.toc == []


def test_bold_lines_are_headings_only_without_styles() -> None:
    without_styles = build_structure(raw(P("رحلة إلى الشحر", bold=True), P(SENTENCES[0])))
    assert [t.title for t in without_styles.toc] == ["رحلة إلى الشحر"]
    with_styles = build_structure(
        raw(P("تمهيد", style="Heading 1"), P("رحلة إلى الشحر", bold=True), P(SENTENCES[0]))
    )
    assert [t.title for t in with_styles.toc] == ["تمهيد"]


def test_headings_point_to_their_page() -> None:
    s = build_structure(raw(P("الباب الأول"), P("أ"), P("[ص: 1]"), P("الفصل الثاني"), P("ب"), P("[ص: 2]")))
    assert [(t.title, t.page_seq) for t in s.toc] == [("الباب الأول", 1), ("الفصل الثاني", 2)]


# --- audit helpers -------------------------------------------------------------------------


def test_marker_stats() -> None:
    text = "أ [ص: 1] ب [ص: 2]\n(ص 3)\n-- 4 --\nانظر (ص 9) هنا"
    assert marker_stats(text) == {"bracket": 2, "paren": 1, "dashes": 1}


def test_guess_marker_position() -> None:
    page = SENTENCES[0] + " " + SENTENCES[1]
    at_end = f"{page} [ص: 1] {page} [ص: 2] {page} [ص: 3]"
    at_start = f"[ص: 1] {page} [ص: 2] {page} [ص: 3] {page}"
    assert guess_marker_position(at_end) == "end"
    assert guess_marker_position(at_start) == "start"
    assert guess_marker_position(page) == "unknown"
