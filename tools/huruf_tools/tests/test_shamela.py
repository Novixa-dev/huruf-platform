"""Tests for Al-Maktaba Al-Shamela extractors (v4 SQLite and v3 .bok) and multi-volume HBIF."""

from __future__ import annotations

import sqlite3
from pathlib import Path

from huruf_tools.audit import audit_files
from huruf_tools.extract import extract_file
from huruf_tools.formats import detect_format
from huruf_tools.hbif import validate
from huruf_tools.pipeline import ExtractOptions, extract_one


def _make_shamela_v4(tmp_path: Path, book_id: int = 42) -> tuple[Path, Path]:
    """Create a synthetic Shamela v4 SQLite book DB + sibling master.db."""
    master = tmp_path / "master.db"
    with sqlite3.connect(master) as conn:
        conn.execute("CREATE TABLE author (author_id INTEGER PRIMARY KEY, author_name TEXT)")
        conn.execute("CREATE TABLE category (category_id INTEGER PRIMARY KEY, category_name TEXT)")
        conn.execute(
            "CREATE TABLE book (book_id INTEGER PRIMARY KEY, book_name TEXT, author_id INTEGER, category_id INTEGER, betaka TEXT)"
        )
        conn.execute("INSERT INTO author VALUES (7, 'صلاح البكري')")
        conn.execute("INSERT INTO category VALUES (3, 'التاريخ والجغرافيا')")
        conn.execute(
            "INSERT INTO book VALUES (?, 'تاريخ حضرموت السياسي', 7, 3, 'كتاب في تاريخ حضرموت.')",
            (book_id,),
        )

    book_db = tmp_path / f"{book_id}.db"
    with sqlite3.connect(book_db) as conn:
        conn.execute(
            "CREATE TABLE page (id INTEGER PRIMARY KEY, content TEXT, page INTEGER, part INTEGER, foot TEXT, is_deleted INTEGER DEFAULT 0)"
        )
        conn.execute(
            "CREATE TABLE title (id INTEGER PRIMARY KEY, content TEXT, lvl INTEGER, page INTEGER, is_deleted INTEGER DEFAULT 0)"
        )
        conn.execute(
            "INSERT INTO page VALUES (10, '<p>مقدمة الجزء الأول في أخبار البلاد.</p>____\n(1) حاشية الصفحة الأولى.', 1, 1, NULL, 0)"
        )
        conn.execute(
            "INSERT INTO page VALUES (11, 'الفصل الأول: في ذكر المدن والقبائل.', 2, 1, 'حاشية مستقلة.', 0)"
        )
        conn.execute("INSERT INTO page VALUES (20, 'بداية الجزء الثاني في الحوادث المتأخرة.', 1, 2, NULL, 0)")
        conn.execute("INSERT INTO page VALUES (21, 'صفحة محذوفة.', 2, 2, NULL, 1)")
        conn.execute("INSERT INTO title VALUES (1, 'المقدمة', 1, 10, 0)")
        conn.execute("INSERT INTO title VALUES (2, 'الفصل الأول', 2, 11, 0)")
        conn.execute("INSERT INTO title VALUES (3, 'الجزء الثاني', 1, 20, 0)")
    return book_db, master


def test_shamela_v4_sqlite_detect_and_extract_multivolume_hbif(tmp_path: Path) -> None:
    book_db, master = _make_shamela_v4(tmp_path)
    assert detect_format(master) == "shamela_master"
    assert detect_format(book_db) == "shamela_sqlite"

    raw = extract_file(book_db)
    assert raw.format == "shamela_sqlite"
    assert raw.page_number_source == "shamela"
    assert raw.metadata_hints["title"] == "تاريخ حضرموت السياسي"
    assert raw.metadata_hints["author"] == "صلاح البكري"
    assert raw.metadata_hints["categories"] == ["التاريخ والجغرافيا"]
    assert len(raw.toc_hints) == 3

    hbif = extract_one(book_db, book_db.name, ExtractOptions())
    assert validate(hbif) == []
    assert hbif["quality"]["page_number_source"] == "shamela"
    assert hbif["quality"]["page_count"] == 3
    assert len(hbif["volumes"]) == 2
    assert hbif["volumes"][0]["number"] == 1
    assert hbif["volumes"][0]["pages"][0]["footnotes"] == ["(1) حاشية الصفحة الأولى."]
    assert hbif["volumes"][0]["pages"][1]["footnotes"] == ["حاشية مستقلة."]
    assert hbif["volumes"][1]["number"] == 2
    assert hbif["toc"][2] == {"title": "الجزء الثاني", "level": 1, "volume": 2, "page_seq": 1}


def test_shamela_v4_audit_excludes_master_from_book_count(tmp_path: Path) -> None:
    _make_shamela_v4(tmp_path)
    audit = audit_files(tmp_path)
    assert audit["summary"]["files"] == 2
    assert audit["summary"]["books"] == 1
    assert audit["summary"]["kinds"]["shamela_sqlite"] == 1
    assert audit["summary"]["scenario"] == "A"


def test_shamela_bok_detection_and_mocked_extraction(tmp_path: Path, monkeypatch) -> None:
    bok = tmp_path / "sample.bok"
    bok.write_bytes(b"\x00\x01\x00\x00Standard Jet DB\x00" + b"\x00" * 64)
    assert detect_format(bok) == "shamela_bok"

    monkeypatch.setattr("huruf_tools.extract.shamela.shutil.which", lambda name: f"/usr/bin/{name}")

    def fake_run_mdb(cmd: list[str]) -> str:
        if "mdb-tables" in cmd[0]:
            return "Main\nb55\nt55\n"
        table = cmd[-1]
        if table == "Main":
            return "bkid,bk,aut,betaka\n55,كتاب تجريبي,مؤلف تجريبي,نبذة مختصرة\n"
        if table == "b55":
            return "id,nass,page,part\n1,نص الصفحة الأولى من الشاملة.,1,1\n2,نص الصفحة الثانية.,2,1\n"
        if table == "t55":
            return "id,tit,lvl,sub\n1,الباب الأول,1,0\n"
        return ""

    monkeypatch.setattr("huruf_tools.extract.shamela._run_mdb", fake_run_mdb)
    raw = extract_file(bok)
    assert raw.format == "shamela_bok"
    assert raw.metadata_hints["title"] == "كتاب تجريبي"
    assert raw.metadata_hints["author"] == "مؤلف تجريبي"
    assert len(raw.toc_hints) == 1
