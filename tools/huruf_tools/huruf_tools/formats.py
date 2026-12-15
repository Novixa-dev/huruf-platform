"""File format detection by content (magic bytes), not by extension."""

from __future__ import annotations

import hashlib
import re
import sqlite3
import zipfile
from pathlib import Path

# Formats huruf_tools can extract today; the others are reported by the audit.
EXTRACTABLE = frozenset({"docx", "doc", "txt", "pdf", "shamela_sqlite", "shamela_bok"})
PLANNED = frozenset({"html", "epub", "rtf", "odt"})  # HRF-050
METADATA = frozenset({"xlsx", "xls", "csv", "shamela_master"})
IMAGES = frozenset({"image"})

_OLE = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
_SQLITE_MAGIC = b"SQLite format 3\x00"
_JET_SIGNATURES = (b"Standard Jet DB", b"Standard ACE DB")
_SHAMELA_BOOK_TABLE = re.compile(r"^b\d+$", re.IGNORECASE)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _zip_kind(path: Path) -> str:
    try:
        with zipfile.ZipFile(path) as zf:
            names = set(zf.namelist())
            if "word/document.xml" in names:
                return "docx"
            if "xl/workbook.xml" in names:
                return "xlsx"
            if "mimetype" in names:
                mimetype = zf.read("mimetype").decode("ascii", "ignore").strip()
                if mimetype == "application/epub+zip":
                    return "epub"
                if mimetype == "application/vnd.oasis.opendocument.text":
                    return "odt"
    except (zipfile.BadZipFile, OSError):
        return "unknown"
    return "zip"


def _sqlite_kind(path: Path) -> str:
    """Classify a SQLite database as Shamela v4 book DB, Shamela master catalog DB, or sqlite."""
    try:
        uri = f"file:{path.resolve().as_posix()}?mode=ro"
        with sqlite3.connect(uri, uri=True) as conn:
            rows = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        tables = {str(r[0]).lower() for r in rows if r and r[0]}
    except (sqlite3.Error, OSError):
        return "unknown"
    has_pages = bool(tables & {"page", "pages"} or any(_SHAMELA_BOOK_TABLE.match(t) for t in tables))
    if has_pages:
        return "shamela_sqlite"
    if tables & {"book", "books", "main"} and tables & {"author", "authors", "category", "categories", "cat"}:
        return "shamela_master"
    if path.name.lower() in {"master.db", "main.db"} and tables:
        return "shamela_master"
    return "sqlite"


def _looks_like_text(head: bytes) -> bool:
    if head.startswith((b"\xff\xfe", b"\xfe\xff", b"\xef\xbb\xbf")):
        return True
    if b"\x00" in head:
        return False
    controls = sum(1 for b in head if b < 9 or 13 < b < 32)
    return controls <= max(2, len(head) // 100)


def detect_format(path: Path) -> str:
    """Return one of: docx, doc, xlsx, xls, epub, odt, zip, pdf, shamela_sqlite, shamela_master,
    shamela_bok, sqlite, rtf, html, txt, csv, image, empty, unknown."""
    with path.open("rb") as fh:
        head = fh.read(8192)
    if not head:
        return "empty"
    if head.startswith(b"%PDF"):
        return "pdf"
    if head.startswith(_SQLITE_MAGIC):
        return _sqlite_kind(path)
    if len(head) >= 20 and head[4:19] in _JET_SIGNATURES:
        return "shamela_bok"
    if head.startswith(b"PK\x03\x04"):
        return _zip_kind(path)
    if head.startswith(_OLE):
        return "xls" if path.suffix.lower() == ".xls" else "doc"
    if head.startswith(b"{\\rtf"):
        return "rtf"
    if head.startswith((b"\x89PNG", b"\xff\xd8\xff", b"II*\x00", b"MM\x00*", b"GIF8")):
        return "image"
    if _looks_like_text(head):
        lowered = head.lstrip(b"\xef\xbb\xbf \t\r\n").lower()
        if lowered.startswith((b"<!doctype html", b"<html")):
            return "html"
        return "csv" if path.suffix.lower() == ".csv" else "txt"
    return "unknown"
