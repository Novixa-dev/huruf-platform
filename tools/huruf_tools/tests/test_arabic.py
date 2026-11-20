"""Normalizer spec tests: golden fixtures (shared with PHP), invariants and PDF repair helpers."""

from __future__ import annotations

import unicodedata

import pytest

from huruf_tools.arabic import (
    NORMALIZER_VERSION,
    arabic_ratio,
    clean_display,
    fingerprint,
    fix_rtl_line,
    looks_reversed,
    normalize_with_offsets,
    repair_lam_alef_artifacts,
    search_key,
    source_span,
    unreverse_line,
)

from .conftest import FIXTURES, SENTENCES

GOLDEN = __import__("json").loads((FIXTURES / "arabic-normalization.golden.json").read_text("utf-8"))
TASHKEEL = {chr(c) for c in range(0x064B, 0x0660)} | {"ٰ"}


def test_fixture_version_matches_code() -> None:
    assert GOLDEN["normalizer_version"] == NORMALIZER_VERSION


def test_fixture_ids_are_unique() -> None:
    ids = [case["id"] for group in ("search_key", "clean_display", "offsets") for case in GOLDEN[group]]
    assert len(ids) == len(set(ids))


@pytest.mark.parametrize("case", GOLDEN["search_key"], ids=lambda c: c["id"])
def test_search_key_golden(case: dict) -> None:
    assert search_key(case["input"], **case.get("options", {})) == case["expected"], case["note"]


@pytest.mark.parametrize("case", GOLDEN["clean_display"], ids=lambda c: c["id"])
def test_clean_display_golden(case: dict) -> None:
    assert clean_display(case["input"]) == case["expected"], case["note"]


@pytest.mark.parametrize("case", GOLDEN["offsets"], ids=lambda c: c["id"])
def test_offsets_golden(case: dict) -> None:
    key, offsets = normalize_with_offsets(case["input"])
    assert key == case["key"]
    assert offsets == case["offsets"], case["note"]


ALL_INPUTS = [
    c["input"] for group in ("search_key", "clean_display", "offsets") for c in GOLDEN[group]
] + SENTENCES


@pytest.mark.parametrize("text", ALL_INPUTS)
def test_search_key_invariants(text: str) -> None:
    key = search_key(text)
    assert search_key(key) == key  # idempotent
    assert normalize_with_offsets(text)[0] == key  # one implementation
    assert "  " not in key and key == key.strip()
    for ch in key:
        category = unicodedata.category(ch)
        assert ch == " " or category[0] == "L" or category == "Nd", f"unexpected {ch!r}"
        assert ch not in TASHKEEL and ch != "ـ"


@pytest.mark.parametrize("text", ALL_INPUTS)
def test_offsets_point_inside_source(text: str) -> None:
    key, offsets = normalize_with_offsets(text)
    assert len(key) == len(offsets)
    assert offsets == sorted(offsets)
    assert all(0 <= o < len(text) for o in offsets)


def test_clean_display_never_removes_tashkeel() -> None:
    text = "قَالَ الْعَالِمُ: إِنَّ الْعِلْمَ نُورٌ"
    assert clean_display(text) == text


def test_source_span_reprojects_a_match_onto_the_original() -> None:
    text = "قَرَأْتُ الْكِتَابَ أَمْسِ"
    key, offsets = normalize_with_offsets(text)
    start = key.index("الكتاب")
    begin, end = source_span(text, offsets, start, len("الكتاب"))
    assert text[begin:end] == "الْكِتَابَ"  # the trailing fatha is included


def test_source_span_rejects_out_of_range() -> None:
    _, offsets = normalize_with_offsets("كتاب")
    with pytest.raises(ValueError):
        source_span("كتاب", offsets, 2, 5)


def test_arabic_ratio() -> None:
    assert arabic_ratio("كتاب") == 1.0
    assert arabic_ratio("book") == 0.0
    assert arabic_ratio("كتاب book") == 0.5
    assert arabic_ratio("123 ...") == 0.0


def test_fingerprint_ignores_diacritics_and_hamza_forms() -> None:
    plain = " ".join(SENTENCES)
    decorated = plain.replace("الكتاب", "الْكِتَابُ").replace("أن", "ان")
    assert fingerprint(plain) == fingerprint(decorated)
    assert fingerprint(plain) != fingerprint(plain + " فصل إضافي")
    assert len(fingerprint(plain)) == 64


# --- PDF repair helpers ---------------------------------------------------------------------


def test_looks_reversed_detects_visual_order() -> None:
    text = " ".join(SENTENCES)
    assert not looks_reversed(text)
    assert looks_reversed(text[::-1])


def test_looks_reversed_needs_enough_evidence() -> None:
    assert not looks_reversed("ةبتكم")  # one reversed word is not enough


def test_looks_reversed_uses_presentation_forms() -> None:
    logical = "ﻟﻜﺘﺎﺏ " * 6  # initial … final glyphs, logical order
    assert not looks_reversed(logical)
    assert looks_reversed(logical[::-1])


@pytest.mark.parametrize(
    ("extracted", "logical"),
    [
        ("ةنس دلو 1445 ةنيدملا يف", "ولد سنة 1445 في المدينة"),
        ("ةنس دلو1445 ةنيدملا يف", "ولد سنة1445 في المدينة"),  # MuPDF output; one space is lost
        ("يف بتك Hello World", "كتب في Hello World"),
        ("انه )قحلملا( رظنا", "انظر (الملحق) هنا"),
        ("٥٤٤١ ةنس", "سنة ١٤٤٥"),
    ],
)
def test_unreverse_line_reverses_each_rtl_run_in_place(extracted: str, logical: str) -> None:
    assert unreverse_line(extracted) == logical


@pytest.mark.parametrize(
    ("extracted", "logical"),
    [
        ("ولد سنة ٥٤٤١ في المدينة", "ولد سنة ١٤٤٥ في المدينة"),  # Arabic-Indic run reversed
        ("ولد في ٢١/٣/٥٤٤١ في المدينة", "ولد في ١٤٤٥/٣/١٢ في المدينة"),
        ("في المدينة1445 ولد سنة", "ولد سنة 1445 في المدينة"),  # runs in visual order
        ("في كتابHello World ذكر", "ذكر Hello World في كتاب"),
        ("انظر )الملحق( هنا", "انظر (الملحق) هنا"),  # mirrored brackets
        (".انتهى الكتاب", "انتهى الكتاب."),  # final punctuation comes out first
        ("٤١", "١٤"),  # a page number in Arabic-Indic digits
    ],
)
def test_fix_rtl_line_repairs_mupdf_output(extracted: str, logical: str) -> None:
    assert fix_rtl_line(extracted, rtl_paragraph=True) == (logical, True)


def test_fix_rtl_line_uses_the_arabic_majority_by_default() -> None:
    assert fix_rtl_line("ولد سنة ٥٤٤١")[1]
    assert not fix_rtl_line("في كتابHello World ذكر")[1]  # more Latin than Arabic letters


@pytest.mark.parametrize(
    "line", ["The word كتاب means book (see p. 5)", "تتناول هذه الدراسة تاريخ المدن", "12"]
)
def test_fix_rtl_line_leaves_other_lines_alone(line: str) -> None:
    assert fix_rtl_line(line) == (line, False)


def test_repair_lam_alef_artifacts() -> None:
    text, fixed = repair_lam_alef_artifacts("الفصل األول واإلسالم واآلخر")
    assert text == "الفصل الأول والإسالم والآخر"  # mid-word «سالم» cannot be repaired safely
    assert fixed == 3


def test_repair_lam_alef_leaves_normal_text_alone() -> None:
    text = " ".join(SENTENCES)
    assert repair_lam_alef_artifacts(text) == (text, 0)
