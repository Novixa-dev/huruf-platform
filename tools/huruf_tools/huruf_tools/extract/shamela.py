"""Al-Maktaba Al-Shamela («المكتبة الشاملة») extractors: v4 SQLite (`.db`) and v3 Access (`.bok`).

Spec: ADR-0012 and docs/02-architecture/import-pipeline.md §1-2.
- Shamela v4 stores each book in a SQLite 3 database (`<book_id>.db`) with `page` and `title`
  tables, plus a shared `master.db` catalog database.
- Shamela v3 stores books in Microsoft Jet / Access `.bok` files with `b<id>` (pages/parts/text),
  `t<id>` (hierarchical TOC), and `Main` (metadata) tables, read via `mdbtools`.
"""

from __future__ import annotations

import csv
import html
import io
import re
import shutil
import sqlite3
import subprocess
from collections import Counter
from pathlib import Path
from typing import Any

from ..model import Block, ExtractionError, PageBreak, Paragraph, RawDocument, TocHint
from .hints import property_hints

_BOOK_TABLE_RE = re.compile(r"^b(\d+)$", re.IGNORECASE)
_TOC_TABLE_RE = re.compile(r"^t(\d+)$", re.IGNORECASE)
_BR_OR_BLOCK_END = re.compile(r"<\s*(?:br\s*/?|/p|/div|/tr|/li)\s*>", re.IGNORECASE)
_HTML_TAG = re.compile(r"<[^>]+>")
_FOOTNOTE_RULE = re.compile(r"(?:\n|>)\s*(?:_{4,}|-{5,}|<hr\s*/?>)\s*(?:\n|<br\s*/?>)", re.IGNORECASE)
_TO_WESTERN = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


def _clean_shamela_markup(raw_text: str) -> str:
    """Convert Shamela HTML/inline markup into clean plain-text lines."""
    if not raw_text:
        return ""
    text = raw_text.replace("\r\n", "\n").replace("\r", "\n")
    text = _BR_OR_BLOCK_END.sub("\n", text)
    text = _HTML_TAG.sub("", text)
    text = html.unescape(text).replace("\u00a0", " ")
    return "\n".join(line.strip() for line in text.split("\n") if line.strip())


def _split_body_and_footnotes(
    content: str, explicit_foot: str | None = None
) -> tuple[list[str], tuple[str, ...] | None]:
    """Separate page body paragraphs from inline or dedicated footnotes."""
    parts = _FOOTNOTE_RULE.split(content.replace("\r\n", "\n").replace("\r", "\n"), maxsplit=1)
    body_text = _clean_shamela_markup(parts[0])
    foot_chunks: list[str] = []
    if len(parts) > 1:
        cleaned_inline = _clean_shamela_markup(parts[1])
        if cleaned_inline:
            foot_chunks.extend(cleaned_inline.split("\n"))
    if explicit_foot:
        cleaned_explicit = _clean_shamela_markup(explicit_foot)
        if cleaned_explicit:
            foot_chunks.extend(cleaned_explicit.split("\n"))
    body_lines = [line for line in body_text.split("\n") if line]
    return body_lines, (tuple(foot_chunks) if foot_chunks else None)


def _is_deleted(value: Any) -> bool:
    if value is None:
        return False
    return str(value).strip().lower() in {"1", "true", "yes"}


def _parse_int(value: Any) -> int | None:
    if value is None:
        return None
    cleaned = str(value).strip().translate(_TO_WESTERN)
    if not cleaned:
        return None
    m = re.search(r"\d+", cleaned)
    return int(m.group(0)) if m else None


def _pick_col(columns: dict[str, str], candidates: tuple[str, ...]) -> str | None:
    for name in candidates:
        if name in columns:
            return columns[name]
    return None


def _assemble_shamela_document(
    *,
    fmt: str,
    page_rows: list[dict[str, Any]],
    toc_rows: list[dict[str, Any]],
    metadata_hints: dict[str, Any],
    warnings: list[str] | None = None,
) -> RawDocument:
    """Turn normalized Shamela page and TOC records into a multi-volume RawDocument."""
    if not page_rows:
        raise ExtractionError("no_pages", "Shamela book contains zero active pages")

    # Map distinct non-empty `part` numbers in order of appearance onto contiguous 1..V volumes.
    part_to_volume: dict[int, int] = {}
    for row in page_rows:
        part_num = row["part"]
        if part_num not in part_to_volume:
            part_to_volume[part_num] = len(part_to_volume) + 1

    blocks: list[Block] = []
    seq_per_vol: Counter[int] = Counter()
    id_to_target: dict[int, tuple[int, int]] = {}
    printed_to_target: dict[tuple[int, str], tuple[int, int]] = {}

    for row in page_rows:
        vol = part_to_volume[row["part"]]
        seq_per_vol[vol] += 1
        seq = seq_per_vol[vol]
        body_lines, footnotes = _split_body_and_footnotes(row["content"], row.get("foot"))
        for line in body_lines:
            blocks.append(Paragraph(line))
        printed = row["printed"]
        blocks.append(PageBreak(printed_number=printed, volume=vol, footnotes=footnotes))
        if row["id"] is not None:
            id_to_target[row["id"]] = (vol, seq)
        if printed is not None:
            printed_to_target.setdefault((vol, printed), (vol, seq))

    toc_hints: list[TocHint] = []
    for trow in toc_rows:
        title = _clean_shamela_markup(trow["title"])
        if not title:
            continue
        ref = trow["page_ref"]
        part_hint = part_to_volume.get(trow.get("part") or 1, 1)
        target = id_to_target.get(ref) if ref is not None else None
        if target is None and ref is not None:
            target = printed_to_target.get((part_hint, str(ref)))
        if target is None:
            continue
        vol, page_seq = target
        level = min(max(trow["level"] or 1, 1), 6)
        toc_hints.append(TocHint(title=title, level=level, page_seq=page_seq, volume=vol))

    return RawDocument(
        format=fmt,
        blocks=blocks,
        paged=True,
        page_number_source="shamela",
        toc_hints=toc_hints,
        metadata_hints=metadata_hints,
        warnings=list(warnings or []),
    )


# --- SQLite (Shamela v4) -------------------------------------------------------------------


def _table_columns(conn: sqlite3.Connection, table: str) -> dict[str, str]:
    rows = conn.execute(f'PRAGMA table_info("{table}")').fetchall()
    return {str(r[1]).lower(): str(r[1]) for r in rows}


def _find_master_db(book_path: Path) -> Path | None:
    for folder in (book_path.parent, book_path.parent.parent):
        for candidate_name in ("master.db", "main.db", "Master.db", "Main.db"):
            candidate = folder / candidate_name
            if candidate.is_file() and candidate.resolve() != book_path.resolve():
                return candidate
    return None


def _read_sqlite_metadata(
    conn: sqlite3.Connection, tables: dict[str, str], book_id: int | None
) -> dict[str, Any]:
    hints: dict[str, Any] = {}
    book_table = tables.get("book") or tables.get("books") or tables.get("main")
    if not book_table:
        return hints
    cols = _table_columns(conn, book_table)
    id_col = _pick_col(cols, ("book_id", "id", "bkid"))
    title_col = _pick_col(cols, ("book_name", "title", "bk", "name"))
    author_col = _pick_col(cols, ("author_name", "author", "aut", "author_id", "authno"))
    cat_col = _pick_col(cols, ("category_name", "category", "cat", "category_id", "cat_id"))
    info_col = _pick_col(cols, ("betaka", "description", "info", "card"))
    pub_col = _pick_col(cols, ("publisher", "pub", "nashir"))
    year_col = _pick_col(cols, ("year_hijri", "hijri_year", "release_year", "year"))

    if not title_col:
        return hints

    select_cols = [c for c in (id_col, title_col, author_col, cat_col, info_col, pub_col, year_col) if c]
    quoted = ", ".join(f'"{c}"' for c in select_cols)
    if book_id is not None and id_col:
        row = conn.execute(
            f'SELECT {quoted} FROM "{book_table}" WHERE "{id_col}" = ? LIMIT 1', (book_id,)
        ).fetchone()
    else:
        row = conn.execute(f'SELECT {quoted} FROM "{book_table}" LIMIT 1').fetchone()
    if not row:
        return hints

    record = dict(zip(select_cols, row, strict=False))
    raw_title = str(record.get(title_col) or "").strip()
    raw_author: str | None = None

    if author_col and record.get(author_col) is not None:
        val = record[author_col]
        author_table = tables.get("author") or tables.get("authors") or tables.get("aut")
        if (author_table and isinstance(val, int)) or (author_table and str(val).isdigit()):
            acols = _table_columns(conn, author_table)
            aid = _pick_col(acols, ("author_id", "id", "authid"))
            aname = _pick_col(acols, ("author_name", "name", "aut"))
            if aid and aname:
                arow = conn.execute(
                    f'SELECT "{aname}" FROM "{author_table}" WHERE "{aid}" = ? LIMIT 1', (int(val),)
                ).fetchone()
                if arow and arow[0]:
                    raw_author = str(arow[0]).strip()
        if raw_author is None and not str(val).isdigit():
            raw_author = str(val).strip()

    hints.update(property_hints(raw_title or None, raw_author))

    if cat_col and record.get(cat_col) is not None:
        cval = record[cat_col]
        cat_table = tables.get("category") or tables.get("categories") or tables.get("cat")
        cat_name: str | None = None
        if cat_table and (isinstance(cval, int) or str(cval).isdigit()):
            ccols = _table_columns(conn, cat_table)
            cid = _pick_col(ccols, ("category_id", "id", "catid"))
            cname = _pick_col(ccols, ("category_name", "name", "cat"))
            if cid and cname:
                crow = conn.execute(
                    f'SELECT "{cname}" FROM "{cat_table}" WHERE "{cid}" = ? LIMIT 1', (int(cval),)
                ).fetchone()
                if crow and crow[0]:
                    cat_name = str(crow[0]).strip()
        elif not str(cval).isdigit():
            cat_name = str(cval).strip()
        if cat_name:
            hints["categories"] = [cat_name]

    if info_col and record.get(info_col):
        desc = _clean_shamela_markup(str(record[info_col]))
        if desc:
            hints["description"] = desc[:2000]
    if pub_col and record.get(pub_col):
        pub = str(record[pub_col]).strip()
        if pub:
            hints["publisher"] = pub
    if year_col and record.get(year_col):
        yr = _parse_int(record[year_col])
        if yr and 1 <= yr <= 1600:
            hints["year_hijri"] = yr
        elif yr and 1600 < yr <= 2100:
            hints["year_gregorian"] = yr
    if id_col and record.get(id_col) is not None:
        parsed_id = _parse_int(record[id_col])
        if parsed_id is not None:
            hints["shamela_book_id"] = parsed_id
    return hints


def extract_shamela_sqlite(path: Path) -> RawDocument:
    """Extract a Shamela v4 SQLite book database (and enrich from sibling `master.db` if found)."""
    uri = f"file:{path.resolve().as_posix()}?mode=ro"
    try:
        conn = sqlite3.connect(uri, uri=True)
    except sqlite3.Error as exc:
        raise ExtractionError("unreadable_sqlite", type(exc).__name__) from exc

    stem_book_id = int(path.stem) if path.stem.isdigit() else None
    warnings: list[str] = []

    with conn:
        table_rows = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
        tables = {str(r[0]).lower(): str(r[0]) for r in table_rows if r and r[0]}

        page_table = tables.get("page") or tables.get("pages")
        toc_table = tables.get("title") or tables.get("titles")
        if not page_table:
            for low, orig in tables.items():
                m = _BOOK_TABLE_RE.match(low)
                if m:
                    page_table = orig
                    stem_book_id = stem_book_id or int(m.group(1))
                    toc_table = toc_table or tables.get(f"t{m.group(1)}")
                    break
        if not page_table:
            raise ExtractionError("not_shamela_book", "no page or b<id> table found")

        pcols = _table_columns(conn, page_table)
        id_col = _pick_col(pcols, ("id", "page_id", "rowid"))
        text_col = _pick_col(pcols, ("content", "nass", "text", "body"))
        page_col = _pick_col(pcols, ("page", "pagenum", "printed_number"))
        part_col = _pick_col(pcols, ("part", "volume", "vol", "juz"))
        foot_col = _pick_col(pcols, ("foot", "footnote", "footnotes", "hashiya"))
        del_col = _pick_col(pcols, ("is_deleted", "deleted"))
        if not text_col:
            raise ExtractionError("invalid_shamela_schema", f"{page_table} has no content/nass column")

        order_by = f'"{id_col}" ASC' if id_col else "ROWID ASC"
        select_exprs = [
            f'"{id_col}"' if id_col else "ROWID",
            f'"{text_col}"',
            f'"{page_col}"' if page_col else "NULL",
            f'"{part_col}"' if part_col else "1",
            f'"{foot_col}"' if foot_col else "NULL",
            f'"{del_col}"' if del_col else "0",
        ]
        raw_pages = conn.execute(
            f'SELECT {", ".join(select_exprs)} FROM "{page_table}" ORDER BY {order_by}'
        ).fetchall()

        page_rows: list[dict[str, Any]] = []
        for row_id, content, printed_val, part_val, foot_val, deleted_val in raw_pages:
            if _is_deleted(deleted_val):
                continue
            printed_num = _parse_int(printed_val)
            part_num = _parse_int(part_val) or 1
            page_rows.append(
                {
                    "id": _parse_int(row_id),
                    "content": str(content or ""),
                    "printed": str(printed_num) if printed_num is not None else None,
                    "part": max(1, part_num),
                    "foot": str(foot_val) if foot_val else None,
                }
            )

        toc_rows: list[dict[str, Any]] = []
        if toc_table:
            tcols = _table_columns(conn, toc_table)
            tid_col = _pick_col(tcols, ("id", "rowid"))
            ttitle_col = _pick_col(tcols, ("content", "title", "tit", "name"))
            tlvl_col = _pick_col(tcols, ("lvl", "level", "depth"))
            tpage_col = _pick_col(tcols, ("page", "page_id", "sub", "pagenum"))
            tpart_col = _pick_col(tcols, ("part", "volume"))
            tdel_col = _pick_col(tcols, ("is_deleted", "deleted"))
            if ttitle_col and tpage_col:
                torder = f'"{tid_col}" ASC' if tid_col else "ROWID ASC"
                tselect = [
                    f'"{ttitle_col}"',
                    f'"{tlvl_col}"' if tlvl_col else "1",
                    f'"{tpage_col}"',
                    f'"{tpart_col}"' if tpart_col else "NULL",
                    f'"{tdel_col}"' if tdel_col else "0",
                ]
                for t_title, t_lvl, t_page, t_part, t_del in conn.execute(
                    f'SELECT {", ".join(tselect)} FROM "{toc_table}" ORDER BY {torder}'
                ).fetchall():
                    if _is_deleted(t_del):
                        continue
                    toc_rows.append(
                        {
                            "title": str(t_title or ""),
                            "level": _parse_int(t_lvl) or 1,
                            "page_ref": _parse_int(t_page),
                            "part": _parse_int(t_part),
                        }
                    )

        hints = _read_sqlite_metadata(conn, tables, stem_book_id)

    if stem_book_id is not None:
        hints.setdefault("shamela_book_id", stem_book_id)

    if "title" not in hints:
        master = _find_master_db(path)
        if master is not None:
            try:
                m_uri = f"file:{master.resolve().as_posix()}?mode=ro"
                with sqlite3.connect(m_uri, uri=True) as mconn:
                    mtables = {
                        str(r[0]).lower(): str(r[0])
                        for r in mconn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
                        if r and r[0]
                    }
                    master_hints = _read_sqlite_metadata(mconn, mtables, hints.get("shamela_book_id"))
                    for key, value in master_hints.items():
                        hints.setdefault(key, value)
            except sqlite3.Error:
                warnings.append("master_db_unreadable")

    return _assemble_shamela_document(
        fmt="shamela_sqlite",
        page_rows=page_rows,
        toc_rows=toc_rows,
        metadata_hints=hints,
        warnings=warnings,
    )


# --- Access .bok (Shamela v3 via mdbtools) -------------------------------------------------


def mdbtools_available() -> bool:
    return bool(shutil.which("mdb-tables") and shutil.which("mdb-export"))


def _run_mdb(cmd: list[str]) -> str:
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=120,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise ExtractionError("mdbtools_timeout") from exc
    if proc.returncode != 0:
        raise ExtractionError("mdbtools_failed", (proc.stderr or proc.stdout).strip()[:80])
    return proc.stdout


def _export_mdb_rows(path: Path, table: str) -> list[dict[str, str]]:
    mdb_export = shutil.which("mdb-export")
    if not mdb_export:
        raise ExtractionError("mdbtools_missing", "install mdbtools (mdb-tables, mdb-export)")
    csv_text = _run_mdb([mdb_export, str(path), table])
    reader = csv.DictReader(io.StringIO(csv_text))
    return [{(k or "").strip().lower(): (v or "") for k, v in row.items()} for row in reader]


def extract_shamela_bok(path: Path) -> RawDocument:
    """Extract a Shamela v3 `.bok` (Microsoft Jet / Access) file using `mdbtools`."""
    mdb_tables = shutil.which("mdb-tables")
    if not mdb_tables or not shutil.which("mdb-export"):
        raise ExtractionError("mdbtools_missing", "install mdbtools (mdb-tables, mdb-export)")

    raw_list = _run_mdb([mdb_tables, "-1", str(path)])
    tables = {line.strip().lower(): line.strip() for line in raw_list.splitlines() if line.strip()}

    book_id: int | None = None
    page_table: str | None = None
    for low, orig in sorted(tables.items()):
        if m := _BOOK_TABLE_RE.match(low):
            page_table = orig
            book_id = int(m.group(1))
            break
    if not page_table:
        page_table = tables.get("page") or tables.get("pages")
    if not page_table:
        raise ExtractionError("not_shamela_bok", "no b<id> table found in .bok file")

    toc_table = tables.get(f"t{book_id}") if book_id is not None else None
    toc_table = toc_table or next(
        (orig for low, orig in sorted(tables.items()) if _TOC_TABLE_RE.match(low)),
        tables.get("title"),
    )

    exported_pages = _export_mdb_rows(path, page_table)
    exported_pages.sort(key=lambda r: _parse_int(r.get("id")) or 0)
    page_rows: list[dict[str, Any]] = []
    for row in exported_pages:
        if _is_deleted(row.get("is_deleted")):
            continue
        content = row.get("nass") or row.get("content") or row.get("text") or ""
        printed_num = _parse_int(row.get("page") or row.get("pagenum"))
        part_num = _parse_int(row.get("part") or row.get("volume")) or 1
        page_rows.append(
            {
                "id": _parse_int(row.get("id")),
                "content": content,
                "printed": str(printed_num) if printed_num is not None else None,
                "part": max(1, part_num),
                "foot": row.get("foot") or row.get("footnote") or None,
            }
        )

    toc_rows: list[dict[str, Any]] = []
    if toc_table:
        exported_toc = _export_mdb_rows(path, toc_table)
        for trow in exported_toc:
            toc_rows.append(
                {
                    "title": trow.get("tit") or trow.get("title") or trow.get("content") or "",
                    "level": _parse_int(trow.get("lvl") or trow.get("level")) or 1,
                    "page_ref": _parse_int(trow.get("id") or trow.get("page") or trow.get("sub")),
                    "part": _parse_int(trow.get("part")),
                }
            )
            # In Shamela v3 `t<id>`, `id` is typically the target `b<id>.id` page row while `sub` is parent!
            if "id" in trow and "sub" in trow and _parse_int(trow.get("page")) is None:
                toc_rows[-1]["page_ref"] = _parse_int(trow.get("id"))

    hints: dict[str, Any] = {}
    if book_id is not None:
        hints["shamela_book_id"] = book_id
    main_table = tables.get("main") or tables.get("book")
    if main_table:
        main_rows = _export_mdb_rows(path, main_table)
        target_row = next(
            (r for r in main_rows if book_id is not None and _parse_int(r.get("bkid")) == book_id),
            main_rows[0] if main_rows else None,
        )
        if target_row:
            hints.update(
                property_hints(
                    target_row.get("bk") or target_row.get("title"),
                    target_row.get("aut") or target_row.get("author"),
                )
            )
            if betaka := _clean_shamela_markup(target_row.get("betaka") or ""):
                hints["description"] = betaka[:2000]
            if (cat := (target_row.get("cat") or "").strip()) and not cat.isdigit():
                hints["categories"] = [cat]

    return _assemble_shamela_document(
        fmt="shamela_bok",
        page_rows=page_rows,
        toc_rows=toc_rows,
        metadata_hints=hints,
    )
