# Import pipeline and HBIF

Covers FR-IMP-01..07. The operating procedure is `docs/07-content/book-import-runbook.md`.

## 1. Design (ADR-0006)
Messy-document extraction lives in **Python** (`tools/huruf_tools`), which has the better
document ecosystem: python-docx, PyMuPDF, charset-normalizer, LibreOffice, and Tesseract.

The Python tools emit **HBIF** (Huruf Book Interchange Format), a validated JSON contract. Laravel
only ingests HBIF. The same Python package runs:
- **offline**, on Novixa's machine, for the 3,000-book migration;
- **inside the api container**, for admin uploads: the `ExtractUploadedFile` job runs
  `python3 -m huruf_tools extract <file> --out <tmp>`.

```mermaid
flowchart LR
  raw[data/raw/<batch>/*] --> audit[huruf audit] --> report[audit-report.md + audit.json]
  raw --> extract[huruf extract] --> hbif[data/hbif/<batch>/*.hbif.json + extract-report.json]
  hbif --> validate{schema + quality}
  validate -->|ok| ingest[php artisan huruf:import --dry-run → real]
  validate -->|fail| fix[fix extractor / manual structure] --> extract
  ingest --> db[(works draft + volumes + sections + pages)]
  db --> review[Filament review queue: 5% sample + all score<70]
  review --> publish[editorial workflow → publish → index]
```

## 2. Stages
| # | Stage | Tool | Output | Notes |
|---|---|---|---|---|
| 1 | Receive and classify | `audit` | per-file format (by magic bytes), size, sha256 | Formats: docx, doc, rtf, txt, html, epub, pdf (text, scanned, or mixed), xlsx/csv (metadata), zip (expanded) |
| 2 | Metadata | `audit` / `extract --metadata data/raw/<batch>/metadata.xlsx` | per-file hints | Matched on file name or ID column; otherwise from docx core properties and the title page |
| 3 | Text extraction | `extract` | `RawDocument` (paragraphs with style and bold info, page breaks, footnotes where available) | DOC converted with `soffice --headless --convert-to docx`; TXT decoded with charset-normalizer (UTF-8, cp1256, utf-16) |
| 4 | Cleaning | `arabic.clean_display` | cleaned paragraphs | Fixes presentation forms and bidi junk, and repairs reversed PDF lines (`looks_reversed`) |
| 5 | Structure | `structure.py` | volumes, pages, TOC | Pages from explicit page breaks, then page markers (`[ص: 12]`, `(ص 12)`, `-- 12 --`), then virtual pages of about 1,800 characters at paragraph boundaries. Headings from Word styles (Heading N / «عنوان N»), keyword patterns (الباب، الفصل، المبحث، المطلب، المقدمة، الخاتمة، تمهيد، القسم، الجزء), and short bold lines |
| 6 | Duplicates | `audit` / `ingest` | sha256 (exact), plus a fingerprint: the sha256 of the first 5,000 characters of `search_key(text)` (near-duplicate) | Duplicates are reported; never silently merged |
| 7 | Validation | `hbif.validate` | schema errors, plus a quality score | Score components: Arabic ratio, page count sanity, TOC presence, metadata completeness, page-number continuity |
| 8 | Ingest | `huruf:import` | DB rows | Idempotent per sha256. People and publishers are matched by `name_norm` and variants, or created and flagged |
| 9 | Review | Filament | approve, fix, re-process | Every item with score < 70, plus a random 5% of the rest |
| 10 | Index | jobs | Meilisearch | Only after publish |

## 3. HBIF 1.0 (abridged)
The schema file is `tools/huruf_tools/huruf_tools/schemas/hbif-1.0.schema.json`.
```json
{
  "hbif_version": "1.0",
  "source": {"filename": "book-0001.docx", "sha256": "…", "format": "docx",
             "tool": "huruf_tools 0.1.0", "normalizer_version": 1, "extracted_at": "2026-11-20T10:00:00Z"},
  "metadata": {"title": "…", "subtitle": null, "type": "book", "language": "ar",
               "contributors": [{"name": "…", "role": "author"}], "publisher": null,
               "year_hijri": null, "year_gregorian": null, "edition": null,
               "categories": [], "keywords": [], "description": null, "ai_suggested": []},
  "volumes": [{"number": 1, "title": null,
               "pages": [{"seq": 1, "printed_number": "1", "text": "…", "footnotes": null}]}],
  "toc": [{"title": "المقدمة", "level": 1, "volume": 1, "page_seq": 1}],
  "quality": {"score": 86, "arabic_ratio": 0.94, "page_count": 212, "virtual_pages": false,
              "heading_count": 17, "warnings": ["no_metadata_title"]}
}
```

## 4. Scenarios (confirmed by the sample audit in S00)
| Scenario | Profile | Plan |
|---|---|---|
| A: clean | ≥85% DOCX or text PDF, Arabic ratio ≥0.8, usable metadata | Automatic extraction; 5% review; about 2 weeks of calendar for 3,000 books |
| B: mixed | Mixed formats, missing metadata, few page markers | Extractor tuning per sub-format; the AI cataloging assistant for metadata; 10–20% review |
| C: poor | ≥30% scanned or unextractable | Text items as in B. Scanned items go to the P2 OCR pipeline, marked unverified, and are discussed with the client (`docs/06-client/open-questions.md` Q-02) |

## 5. Admin upload (FR-IMP-05)
- Filament: Import → New batch → upload up to 50 files plus an optional metadata sheet.
- A job extracts each file, and progress updates live.
- The results table shows score, warnings, and duplicates. Actions: preview the HBIF (pages and
  TOC), edit metadata, approve, re-process with options (page-marker position, target page
  chars), or reject.
- On approve, the ingest job creates draft works in the review queue.

## 6. Re-import and annotations
Re-importing a work keeps `seq` stable where page boundaries match (by printed number). Annotations
are re-anchored using `{quote, prefix, suffix, content_hash}`, with fuzzy matching. Annotations
that cannot be re-anchored are kept as "detached" and the user is notified.
