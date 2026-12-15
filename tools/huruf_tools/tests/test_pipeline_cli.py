"""End to end: batch extraction, audit reports and the command line, on a synthetic batch."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from huruf_tools.audit import run_audit
from huruf_tools.cli import main
from huruf_tools.hbif import validate
from huruf_tools.pipeline import ExtractOptions, run_extract

from .conftest import SENTENCES, make_docx, make_pdf


def book_items(marker_count: int = 6) -> list[tuple]:
    items: list[tuple] = [("h", "المقدمة", 1)]
    for n in range(1, marker_count + 1):
        items += [("h", f"الفصل {n}", 2), ("p", SENTENCES[n % 4]), ("p", f"[ص: {n}]")]
    return items


@pytest.fixture
def batch(tmp_path: Path) -> Path:
    root = tmp_path / "raw" / "b01-sample"
    make_docx(root / "book-a.docx", book_items(), title="تاريخ المدن القديمة", author="مؤلف تجريبي")
    (root / "copies").mkdir()
    shutil.copy(root / "book-a.docx", root / "copies" / "book-a-copy.docx")
    (root / "book-b.txt").write_bytes("\n".join(SENTENCES * 30).encode("cp1256"))
    make_pdf(root / "scan.pdf", [[], [], []])
    (root / "page.html").write_text("<!doctype html><html><body>نص</body></html>", encoding="utf-8")
    (root / "photo.png").write_bytes(b"\x89PNG\r\n\x1a\n" + b"\x00" * 32)
    (root / "metadata.csv").write_text("file,title\nbook-a.docx,تاريخ\n", encoding="utf-8")
    (root / ".DS_Store").write_bytes(b"\x00")
    return root


def test_run_extract_on_a_mixed_batch(batch: Path, tmp_path: Path) -> None:
    out = tmp_path / "hbif" / "b01-sample"
    report = run_extract(batch, out, ExtractOptions())
    files = {entry["file"]: entry for entry in report["files"]}

    assert ".DS_Store" not in files  # hidden files are ignored
    assert report["counts"]["files"] == 7
    assert files["book-a.docx"]["status"] == "ok"
    assert files["book-a.docx"]["page_number_source"] == "markers"
    assert files["copies/book-a-copy.docx"]["duplicate_of"] == "book-a.docx"
    assert files["copies/book-a-copy.docx"]["duplicate_kind"] == "exact"
    assert files["book-b.txt"]["status"] == "needs_review"  # no metadata, virtual pages
    assert "encoding:cp1256" in files["book-b.txt"]["warnings"]
    assert (files["scan.pdf"]["status"], files["scan.pdf"]["reason"]) == ("failed", "scanned")
    assert files["page.html"]["reason"] == "format_planned:html"
    assert files["photo.png"]["reason"] == "image_scan"
    assert files["metadata.csv"]["reason"] == "metadata_file"
    assert report["failure_reasons"] == {"scanned": 1}

    document = json.loads((out / "book-a.docx.hbif.json").read_text(encoding="utf-8"))
    assert validate(document) == []
    assert document["metadata"]["title"] == "تاريخ المدن القديمة"
    assert document["metadata"]["contributors"] == [{"name": "مؤلف تجريبي", "role": "author"}]
    assert [p["printed_number"] for p in document["volumes"][0]["pages"]] == ["1", "2", "3", "4", "5", "6"]
    assert document["toc"][0] == {"title": "المقدمة", "level": 1, "volume": 1, "page_seq": 1}
    assert (out / "extract-report.json").exists()


def test_near_duplicates_are_detected(tmp_path: Path) -> None:
    root = tmp_path / "raw"
    root.mkdir()
    (root / "plain.txt").write_text("\n".join(SENTENCES * 10), encoding="utf-8")
    decorated = "\n".join(SENTENCES * 10).replace("الدراسة", "الدِّرَاسَةُ").replace("أن", "ان")
    (root / "decorated.txt").write_text(decorated, encoding="utf-8")
    report = run_extract(root, tmp_path / "out", ExtractOptions())
    files = {entry["file"]: entry for entry in report["files"]}
    assert files["plain.txt"]["duplicate_kind"] == "near"
    assert files["plain.txt"]["duplicate_of"] == "decorated.txt"


def test_audit_report(batch: Path, tmp_path: Path) -> None:
    out = tmp_path / "reports" / "b01-sample"
    audit = run_audit(batch, out)
    summary = audit["summary"]
    assert summary["files"] == 7 and summary["books"] == 6
    assert summary["kinds"]["docx"] == 2 and summary["kinds"]["pdf_scanned"] == 1
    assert summary["exact_duplicate_groups"] == [["book-a.docx", "copies/book-a-copy.docx"]]
    assert summary["scenario"] == "C"  # 2 of 6 books are scanned or images
    assert summary["files_with_markers"]["bracket"] == 2
    assert summary["suggested_page_marker_position"] == "end"

    markdown = (out / "audit-report.md").read_text(encoding="utf-8")
    assert "**C**" in markdown and "scan.pdf" in markdown
    for sentence in SENTENCES:  # reports never contain book text
        assert sentence not in markdown
        assert sentence not in (out / "audit.json").read_text(encoding="utf-8")


def test_audit_scenario_a(tmp_path: Path) -> None:
    root = tmp_path / "raw"
    for i in range(3):
        make_docx(root / f"b{i}.docx", [("p", SENTENCES[i]), ("p", SENTENCES[i + 1])])
    assert run_audit(root, tmp_path / "out")["summary"]["scenario"] == "A"


# --- command line ---------------------------------------------------------------------------


def test_cli_normalize(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["normalize", "إِنَّ الْكِتَابَ"]) == 0
    assert capsys.readouterr().out.strip() == "ان الكتاب"
    assert main(["normalize", "مكتبة", "--no-fold-teh-marbuta"]) == 0
    assert capsys.readouterr().out.strip() == "مكتبة"
    assert main(["normalize", "ﻻ", "--display"]) == 0
    assert capsys.readouterr().out.strip() == "لا"
    assert main(["normalize", "الْكِتَاب", "--offsets"]) == 0
    assert json.loads(capsys.readouterr().out) == {"key": "الكتاب", "offsets": [0, 1, 3, 5, 7, 8]}


def test_cli_version(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as info:
        main(["--version"])
    assert info.value.code == 0
    assert f"huruf_tools {__import__('huruf_tools').__version__} (normalizer v1)" in capsys.readouterr().out


def test_cli_extract_validate_and_audit(
    batch: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    out = tmp_path / "hbif"
    assert main(["extract", str(batch), "--out", str(out), "--target-page-chars", "1200"]) == 0
    assert "failed 1" in capsys.readouterr().out
    assert main(["validate", str(out)]) == 0
    assert "3/3 valid" in capsys.readouterr().out  # the scanned PDF produced no HBIF file

    broken = out / "broken.hbif.json"
    broken.write_text('{"hbif_version": "1.0"}', encoding="utf-8")
    assert main(["validate", str(broken)]) == 1
    assert "INVALID" in capsys.readouterr().out

    assert main(["audit", str(batch), "--out", str(tmp_path / "reports")]) == 0
    assert "scenario C" in capsys.readouterr().out


def test_cli_rejects_bad_input(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["extract", str(tmp_path / "missing"), "--out", str(tmp_path / "o")]) == 2
    assert main(["audit", str(tmp_path / "missing"), "--out", str(tmp_path / "o")]) == 2
    assert main(["validate", str(tmp_path)]) == 2
    file = tmp_path / "a.txt"
    file.write_text(SENTENCES[0], encoding="utf-8")
    assert main(["extract", str(file), "--out", str(tmp_path / "o"), "--target-page-chars", "10"]) == 2
