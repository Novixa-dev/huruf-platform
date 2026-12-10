# ADR-0012: Al-Maktaba Al-Shamela import, companion PDF linking, and out-of-scope OCR boundary

- **Status:** Accepted
- **Date:** 2026-11-27
- **Deciders:** Client (Dr. Mohammed), Novixa (Abdulrahman, Saeed), Claude (architect subagent)
- **Related:** FR-IMP-01, FR-IMP-02, FR-IMP-04, FR-IMP-06, FR-CAT-08, FR-CAT-09, ADR-0006

## Context
When the initial architecture was drafted (ADR-0006), the format of the client's ~3,000 books was
an open question (`Q-02`, `Q-03`). In `NVX-HRF-2026-MOM-01` and `NVX-HRF-2026-SOW-03` §3.ي, the
client clarified that:
1. the 700,000 pages mentioned in the brochure reside on **Al-Maktaba Al-Shamela
   («المكتبة الشاملة»)**, and the ~3,000 books are part of that collection — already catalogued and
   indexed there — alongside **PDF** and **Word (`DOCX`/`DOC`)** files;
2. Novixa will treat Shamela's existing cataloging, volume/page numbering, and table of contents as
   the primary structural source when available, and will **link a work's PDF file to its
   structured text** whenever both are provided;
3. scanned image-only PDFs that lack extractable text may be catalogued and displayed as PDF /
   facsimile works, whereas **OCR / text transcription of non-text scanned material and linguistic
   proofreading are outside the contract scope** (`SOW-03` §7) unless separately agreed after
   inspection.

Al-Maktaba Al-Shamela uses two database families in the wild:
- **Shamela v4:** SQLite 3 databases (`master.db` for catalog/authors/categories metadata plus
  per-book `<book_id>.db` containing `page` and `title` tables).
- **Shamela v3 and legacy exports:** Microsoft Jet / Access `.bok` (or `.mdb`) files containing
  `Main` metadata and `b<id>` (pages, parts, text) plus `t<id>` (hierarchical TOC) tables.

## Options considered
1. **Ask the client to export Shamela books manually to TXT/HTML first:** shifts burden to the
   client and loses volume boundaries, printed page numbers, footnotes, and hierarchical TOC links.
2. **Extend `huruf_tools` and HBIF to natively audit and extract Shamela v4 SQLite and Shamela v3
   `.bok` into multi-volume HBIF JSON, and match companion PDFs during ingest:** preserves exact
   printed page numbers, parts/volumes, footnotes, and TOC trees while keeping Laravel's
   HBIF-only ingestion boundary (ADR-0006) intact.

## Decision
Adopt Option 2:
- **`huruf_tools` format detection & extraction:** detect `shamela_sqlite` (SQLite 3 book and
  master DBs via Python's built-in `sqlite3`) and `shamela_bok` (Jet/ACE `.bok`/`.mdb` via
  `mdbtools` CLI utilities `mdb-tables` / `mdb-export`, or ODBC fallback on Windows).
- **HBIF multi-volume & Shamela provenance:** extend `hbif-1.0.schema.json` compatibly so
  `source.format` accepts `shamela_sqlite` and `shamela_bok`, `quality.page_number_source` accepts
  `shamela`, and `build_document` emits all volumes (`part` 1..N) with their real TOC entries and
  footnotes rather than collapsing into a single volume.
- **Companion PDF linking:** `huruf:import` (and batch manifest matching by Shamela book ID,
  normalized title + author, or explicit mapping CSV) attaches the matching PDF to the ingested
  text work so the reader offers both searchable text and side-by-side / original PDF viewing.
- **Scanned PDFs & OCR boundary:** `audit` flags `pdf_scanned` items so they can either be imported
  as PDF/facsimile-only works (`has_text = false`) or listed in the batch exceptions report; OCR
  pipeline work is deferred out of baseline scope per `SOW-03` §7.

## Consequences
- **Positive:** leverages the rich cataloging and TOC already built in Shamela, dramatically
  improving quality scores and printed-page citation accuracy while keeping the Week 1 sample audit
  first in the critical path.
- **Negative or risks:** Shamela v3/v4 table schemas vary slightly across releases; the Week 1
  sample (`b01-sample`) will validate exact column names before bulk batches run. Linux CI/Docker
  containers install `mdbtools` alongside `libreoffice-writer` when `.bok` files are present.
- **Follow-ups:** implement Shamela detection, audit probing, and extraction in `tools/huruf_tools`,
  and test against synthetic v4 SQLite and v3 `.bok` fixtures.
