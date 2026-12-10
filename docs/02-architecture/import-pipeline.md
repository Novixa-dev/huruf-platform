# Import pipeline, Al-Maktaba Al-Shamela, and HBIF

Covers FR-IMP-01..06, FR-IMP-08, ADR-0006, and ADR-0012. Operating procedure:
`docs/07-content/book-import-runbook.md`.

## 1. Architecture (`ADR-0006`, `ADR-0012`)
Document and database extraction lives in **Python** (`tools/huruf_tools`), emitting validated
multi-volume **HBIF 1.0** JSON files (`tools/huruf_tools/huruf_tools/schemas/hbif-1.0.schema.json`).
Laravel (`php artisan huruf:import` and the permanent Filament Import UI) ingests valid HBIF and
attaches companion source/PDF files.

Per `NVX-HRF-2026-MOM-01` and `NVX-HRF-2026-SOW-03` §3.ي, the client's ~3,000 books come from three
primary sources:
1. **Al-Maktaba Al-Shamela («المكتبة الشاملة») databases** — part of the client's 700,000-page
   Shamela archive, already catalogued and indexed with volumes, printed page numbers, footnotes,
   and hierarchical tables of contents:
   - **Shamela v4 (`shamela_sqlite`):** SQLite 3 files (`master.db` catalog + per-book `<id>.db`
     with `page` and `title` tables), extracted natively with Python's built-in `sqlite3`.
   - **Shamela v3 (`shamela_bok`):** Microsoft Jet / Access `.bok` (`.mdb`) files (`Main` metadata +
     `b<id>` pages/parts/text + `t<id>` TOC), extracted via `mdbtools` (`mdb-tables`, `mdb-export`).
2. **PDF files (`pdf`):** either companion PDFs paired with a Shamela/Word text book (linked onto
   the same `Work` so researchers get searchable text **and** the original PDF side by side) or
   standalone text/scanned PDFs.
3. **Word and text documents (`docx`, `doc`, `txt`, `html`, `epub`):** converted and structured into
   volumes, pages, and TOC headings.

```mermaid
flowchart LR
  raw["data/raw/<batch>/*<br/>(Shamela .db/.bok · PDF · Word)"] --> audit[huruf_tools audit]
  audit --> report[audit-report.md + audit.json]
  raw --> extract[huruf_tools extract]
  extract --> hbif["data/hbif/<batch>/*.hbif.json<br/>+ extract-report.json"]
  hbif --> validate{HBIF Schema + Quality Score}
  validate -->|valid| ingest["php artisan huruf:import<br/>(+ companion PDF linking)"]
  validate -->|needs fix| tune[Tune extractor + synthetic test] --> extract
  ingest --> db[(Draft Works + Volumes + TOC + Pages + R2 PDFs)]
  db --> review[Filament review queue: 5% sample + score < 70]
  review --> publish[Rights check → Publish → Meilisearch]
```

## 2. Pipeline stages
| # | Stage | Tool | Output | Notes |
|---|---|---|---|---|
| 1 | Classify by magic bytes | `audit` | format, size, `sha256` | Detects `shamela_sqlite`, `shamela_master`, `shamela_bok`, `docx`, `doc`, `pdf` (text/mixed/scanned), `txt`, `html`, `epub`, `rtf`, `xlsx`/`csv` |
| 2 | Catalog & metadata lookup | `audit` / `extract` | metadata hints & Shamela IDs | Reads Shamela `master.db` / `Main` table, optional CSV/XLSX mapping sheet, or DOCX/PDF properties |
| 3 | Content extraction | `extract` | `RawDocument` (multi-volume pages, footnotes, TOC, or paragraphs) | Shamela preserves exact `part`, `page`, `footnotes`, and `title` hierarchy (`page_number_source = "shamela"`); PDF repairs RTL digits/brackets/presentation forms |
| 4 | Display cleaning | `arabic.clean_display` | normalized display text | Maps presentation forms (`U+FE70–U+FEFC`), strips bidi controls, preserves vocalization and original digits |
| 5 | Structure & TOC | `structure.py` | volumes, pages, TOC tree | Direct from Shamela tables when `shamela_*`; otherwise explicit page breaks, `[ص: 12]` markers, or ~1,800-char virtual pages + heading styles/keywords |
| 6 | Deduplication | `audit` / `ingest` | exact `sha256` + 5k-char `fingerprint` | Flags exact and near duplicates (e.g. a book present in both Shamela and DOCX, allowing merging/linking instead of duplicating) |
| 7 | Schema & quality gate | `hbif.validate` + `quality.py` | `0–100` score & warnings | Shamela books with real TOC, pages, and metadata typically score `90–100` |
| 8 | Ingest & PDF linking | `huruf:import` | Postgres rows + R2 media | Matches companion PDFs by `shamela_book_id`, manifest CSV, or normalized `title_norm + author_norm`, setting `has_text = true` and `has_pdf = true` |
| 9 | Permanent admin UI | Filament Import | batch review & re-process | Remains in `/admin` for the client's editorial team to add future works (`FR-IMP-05`) |

## 3. Scanned non-text PDFs boundary (`SOW-03` §7, `ADR-0012`)
- When a PDF has no text layer (`pdf_scanned`) **and** has a matching Shamela or Word text source,
  it attaches cleanly as the companion PDF of that text work.
- When a scanned manuscript, historical document, or book has **no text source**, it can be
  catalogued and published as a PDF/facsimile-view work (`has_text = false`, `has_pdf = true`) or
  listed in the batch exceptions report. Full OCR digitization of non-text scans is outside the
  baseline contract scope (`SOW-03` §7) unless agreed separately after inspection.

## 4. Re-imports and annotation stability
Re-importing a work preserves `(volume, seq)` stability by printed page number and re-anchors
reader highlights and notes via `{quote, prefix, suffix, content_hash}`.
