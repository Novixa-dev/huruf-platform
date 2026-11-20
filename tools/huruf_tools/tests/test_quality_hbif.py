"""Quality score (runbook §3) and HBIF build/validation."""

from __future__ import annotations

import copy

import pytest

from huruf_tools.hbif import build_document, empty_metadata, validate
from huruf_tools.model import Paragraph, RawDocument
from huruf_tools.quality import QualityInput, assess, garbage_ratio
from huruf_tools.structure import build_structure

PERFECT = QualityInput(
    arabic_ratio=0.95,
    page_count=120,
    empty_pages=0,
    virtual_pages=False,
    heading_count=12,
    has_title=True,
    has_contributor=True,
    has_year_or_publisher=True,
    garbage_ratio=0.0,
)


def with_(**changes) -> QualityInput:
    return QualityInput(**{**PERFECT.__dict__, **changes})


def test_perfect_document_scores_100() -> None:
    result = assess(PERFECT)
    assert (result.score, result.status, result.warnings) == (100, "ok", [])


def test_typical_docx_without_metadata_needs_review() -> None:
    result = assess(
        with_(virtual_pages=True, has_title=False, has_contributor=False, has_year_or_publisher=False)
    )
    assert result.score == 65 and result.status == "needs_review"
    assert {"virtual_pages", "no_metadata_title", "no_contributors"} <= set(result.warnings)


def test_arabic_ratio_component_is_linear() -> None:
    assert assess(with_(arabic_ratio=0.6)).score == 90  # 15 of 25
    assert assess(with_(arabic_ratio=0.2)).score == 75


def test_broken_document_fails() -> None:
    result = assess(
        with_(
            arabic_ratio=0.1,
            heading_count=0,
            virtual_pages=True,
            has_title=False,
            has_contributor=False,
            has_year_or_publisher=False,
            empty_pages=40,
            garbage_ratio=0.2,
        )
    )
    assert result.status == "failed" and result.score < 40
    assert {"garbage_text", "empty_pages", "low_arabic_ratio"} <= set(result.warnings)


def test_garbage_ratio() -> None:
    assert garbage_ratio("") == 0.0
    assert garbage_ratio("abc�") == 0.25
    assert garbage_ratio("ﺍǄﻔﺼﻞ") > 0  # Latin Extended-B from a broken glyph map
    assert garbage_ratio("كتاب جميل 12") == 0.0


# --- HBIF ------------------------------------------------------------------------------------


def make_document() -> dict:
    structure = build_structure(
        RawDocument(
            format="docx",
            blocks=[
                Paragraph("المقدمة", "Heading 1"),
                Paragraph("نص"),
                Paragraph("[ص: 1]"),
                Paragraph("الفصل الأول"),
                Paragraph("نص"),
                Paragraph("[ص: 2]"),
            ],
        )
    )
    metadata = empty_metadata() | {
        "title": "كتاب تجريبي",
        "contributors": [{"name": "مؤلف", "role": "author"}],
    }
    source = {
        "filename": "book.docx",
        "sha256": "a" * 64,
        "fingerprint": "b" * 64,
        "format": "docx",
        "tool": "huruf_tools 0.1.0",
        "normalizer_version": 1,
        "extracted_at": "2026-11-20T10:00:00Z",
    }
    quality = {
        "score": 90,
        "arabic_ratio": 1.0,
        "page_count": 2,
        "virtual_pages": False,
        "heading_count": 2,
        "warnings": [],
    }
    return build_document(source=source, metadata=metadata, structure=structure, quality=quality)


def test_built_document_is_valid() -> None:
    document = make_document()
    assert validate(document) == []
    assert [p["printed_number"] for p in document["volumes"][0]["pages"]] == ["1", "2"]
    assert [t["page_seq"] for t in document["toc"]] == [1, 2]


@pytest.mark.parametrize(
    ("mutate", "expected"),
    [
        (lambda d: d.pop("toc"), "'toc' is a required property"),
        (lambda d: d.update(hbif_version="2.0"), "hbif_version"),
        (lambda d: d["source"].update(sha256="xyz"), "source/sha256"),
        (lambda d: d["metadata"].update(type="novel"), "metadata/type"),
        (lambda d: d["metadata"].update(extra=1), "Additional properties"),
        (lambda d: d["volumes"][0]["pages"][1].update(seq=5), "without gaps"),
        (lambda d: d["toc"][0].update(page_seq=9), "toc/0"),
        (lambda d: d["quality"].update(page_count=7), "quality/page_count"),
    ],
)
def test_validation_catches_problems(mutate, expected: str) -> None:
    document = copy.deepcopy(make_document())
    mutate(document)
    errors = validate(document)
    assert errors and any(expected in e for e in errors), errors


def test_validation_messages_do_not_leak_long_text() -> None:
    document = make_document()
    document["toc"][0]["title"] = "نص طويل " * 50
    errors = validate(document)
    assert errors and all(len(e) < 120 for e in errors)
