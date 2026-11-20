"""Extractors on synthetic files: DOCX, DOC (LibreOffice), TXT encodings and PDF."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from huruf_tools.extract import extract_file
from huruf_tools.formats import detect_format
from huruf_tools.model import ExtractionError, PageBreak

from .conftest import SENTENCES, make_docx, make_pdf, soffice_available, visual

# --- DOCX ----------------------------------------------------------------------------------


def test_docx_paragraphs_styles_bold_breaks_and_tables(tmp_path: Path) -> None:
    path = make_docx(
        tmp_path / "book.docx",
        [
            ("h", "المقدمة", 1),
            ("p", SENTENCES[0]),
            ("b", "تنبيه مهم"),
            ("break",),
            ("p", SENTENCES[1]),
            ("table", [["الاسم", "الوفاة"], ["عالم", "1200"]]),
        ],
        title="كتاب تجريبي",
        author="مؤلف تجريبي",
    )
    raw = extract_file(path)
    paragraphs = raw.paragraphs()
    assert raw.format == "docx" and not raw.paged
    assert (paragraphs[0].text, paragraphs[0].style) == ("المقدمة", "Heading 1")
    assert paragraphs[1].text == SENTENCES[0]
    assert paragraphs[2].bold and paragraphs[2].text == "تنبيه مهم"
    assert any(isinstance(b, PageBreak) for b in raw.blocks)
    assert "الاسم | الوفاة" in [p.text for p in paragraphs]
    assert "tables_flattened" in raw.warnings
    assert raw.metadata_hints == {"title": "كتاب تجريبي", "author": "مؤلف تجريبي"}


def test_docx_junk_properties_are_ignored(tmp_path: Path) -> None:
    path = make_docx(
        tmp_path / "x.docx", [("p", SENTENCES[0])], title="Microsoft Office User", author="admin"
    )
    assert extract_file(path).metadata_hints == {}


def test_docx_without_text_fails(tmp_path: Path) -> None:
    path = make_docx(tmp_path / "empty.docx", [])
    with pytest.raises(ExtractionError) as info:
        extract_file(path)
    assert info.value.reason == "no_text"


def test_broken_docx_fails_cleanly(tmp_path: Path) -> None:
    import zipfile

    path = tmp_path / "broken.docx"
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("word/document.xml", "<not-xml")
    with pytest.raises(ExtractionError) as info:
        extract_file(path)
    assert info.value.reason == "unreadable_docx"


@pytest.mark.skipif(not soffice_available(), reason="LibreOffice not installed")
def test_doc_is_converted_with_libreoffice(tmp_path: Path) -> None:
    docx_path = make_docx(tmp_path / "src" / "legacy.docx", [("h", "الفصل الأول", 1), ("p", SENTENCES[2])])
    subprocess.run(
        [
            "soffice",
            f"-env:UserInstallation=file://{tmp_path}/lo",
            "--headless",
            "--convert-to",
            "doc",
            "--outdir",
            str(tmp_path),
            str(docx_path),
        ],
        check=True,
        capture_output=True,
        timeout=180,
    )
    doc_path = tmp_path / "legacy.doc"
    assert detect_format(doc_path) == "doc"
    raw = extract_file(doc_path)
    assert raw.format == "doc" and "converted_from_doc" in raw.warnings
    assert SENTENCES[2] in [p.text for p in raw.paragraphs()]


# --- TXT -----------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("encoding", "prefix", "warning"),
    [
        ("utf-8", b"", None),
        ("utf-8", b"\xef\xbb\xbf", None),
        ("utf-16", b"", "encoding:utf-16"),
        ("cp1256", b"", "encoding:cp1256"),
    ],
)
def test_txt_encodings(tmp_path: Path, encoding: str, prefix: bytes, warning: str | None) -> None:
    text = "\n".join(SENTENCES)
    path = tmp_path / "book.txt"
    path.write_bytes(prefix + text.encode(encoding))
    raw = extract_file(path)
    assert [p.text for p in raw.paragraphs()] == SENTENCES
    assert (warning in raw.warnings) if warning else not raw.warnings


def test_txt_form_feed_is_a_page_break(tmp_path: Path) -> None:
    path = tmp_path / "book.txt"
    path.write_text(f"{SENTENCES[0]}\f{SENTENCES[1]}", encoding="utf-8")
    raw = extract_file(path)
    assert sum(isinstance(b, PageBreak) for b in raw.blocks) == 1


def test_txt_forced_encoding(tmp_path: Path) -> None:
    path = tmp_path / "book.txt"
    path.write_bytes(SENTENCES[0].encode("cp1256"))
    assert extract_file(path, encoding="cp1256").paragraphs()[0].text == SENTENCES[0]
    with pytest.raises(ExtractionError):
        extract_file(path, encoding="no-such-codec")


# --- PDF -----------------------------------------------------------------------------------


@pytest.mark.parametrize(("footer", "expected"), [("14", "14"), ("١٤", "14"), ("- ١٤ -", "14")])
def test_pdf_pages_footer_numbers_and_running_header(
    tmp_path: Path, font: str, footer: str, expected: str
) -> None:
    pages = [[visual("تاريخ المدن"), visual(SENTENCES[i]), footer] for i in range(4)]
    raw = extract_file(make_pdf(tmp_path / "book.pdf", pages, font=font))
    assert raw.paged
    assert [b.printed_number for b in raw.blocks if isinstance(b, PageBreak)] == [expected] * 4
    assert [p.text for p in raw.paragraphs()] == SENTENCES  # running header and numbers removed
    assert "reversed_text_fixed" not in raw.warnings


def test_pdf_mixed_direction_lines_are_repaired(tmp_path: Path, font: str) -> None:
    # Glyph order of correctly laid-out lines: right-to-left runs reversed, numbers and Latin
    # left to right, displayed (mirrored) bracket shapes.
    lines = {
        "ةنيدملا يف ١٤٤٥ ةنس دلو": "ولد سنة ١٤٤٥ في المدينة",
        "ةنيدملا يف 1445 ةنس دلو": "ولد سنة 1445 في المدينة",
        "انه (قحلملا) رظنا": "انظر (الملحق) هنا",
        "باتك يف Hello World ركذ": "ذكر Hello World في كتاب",
    }
    raw = extract_file(
        make_pdf(tmp_path / "mixed.pdf", [[visual(s) for s in SENTENCES] + list(lines)], font=font)
    )
    assert [p.text for p in raw.paragraphs()] == SENTENCES + list(lines.values())
    assert any(w.startswith("rtl_lines_reordered:") for w in raw.warnings)


def test_pdf_written_left_to_right_is_restored(tmp_path: Path, font: str) -> None:
    raw = extract_file(make_pdf(tmp_path / "ltr.pdf", [SENTENCES, SENTENCES], font=font))
    assert "reversed_text_fixed" in raw.warnings
    assert [p.text for p in raw.paragraphs()] == SENTENCES * 2


def test_pdf_lam_alef_artifacts_are_repaired(tmp_path: Path, font: str) -> None:
    pages = [[visual("الفصل األول"), visual(SENTENCES[0])]]
    raw = extract_file(make_pdf(tmp_path / "artifact.pdf", pages, font=font))
    assert raw.paragraphs()[0].text == "الفصل الأول"
    assert "lam_alef_artifacts:1" in raw.warnings


def test_scanned_pdf_is_rejected(tmp_path: Path) -> None:
    path = make_pdf(tmp_path / "scan.pdf", [[], [], ["12"]])
    with pytest.raises(ExtractionError) as info:
        extract_file(path)
    assert info.value.reason == "scanned"


def test_unsupported_format(tmp_path: Path) -> None:
    path = tmp_path / "page.html"
    path.write_text("<!doctype html><html><body>نص</body></html>", encoding="utf-8")
    assert detect_format(path) == "html"
    with pytest.raises(ExtractionError) as info:
        extract_file(path)
    assert info.value.reason == "unsupported_format"


@pytest.mark.parametrize(
    ("name", "content", "expected"),
    [
        ("a.png", b"\x89PNG\r\n\x1a\n" + b"\x00" * 20, "image"),
        ("a.bin", b"\x00\x01\x02\x03" * 10, "unknown"),
        ("a.txt", b"", "empty"),
        ("a.csv", "عنوان,مؤلف\n".encode(), "csv"),
        ("a.rtf", b"{\\rtf1 hello}", "rtf"),
        ("a.doc", b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" + b"\x00" * 20, "doc"),
        ("a.xls", b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1" + b"\x00" * 20, "xls"),
    ],
)
def test_detect_format_by_content(tmp_path: Path, name: str, content: bytes, expected: str) -> None:
    path = tmp_path / name
    path.write_bytes(content)
    assert detect_format(path) == expected
