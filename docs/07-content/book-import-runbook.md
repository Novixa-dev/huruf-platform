# Book import runbook (Novixa-internal)

Operating runbook for importing the client's **~3,000 books** (from **Al-Maktaba Al-Shamela
«المكتبة الشاملة»**, **PDF**, and **Word**) into Huruf (`NVX-HRF-2026-SOW-03` §3.ي, `ADR-0012`).

## 0. Non-negotiable principles
- **Never modify client originals.** Raw files sit read-only under `data/raw/<batch>/` (gitignored
  and protected by `.claude/hooks/protect-files.sh`).
- **Preserve Shamela's existing cataloging and TOC first.** Where a work comes from Al-Maktaba
  Al-Shamela (`.db` SQLite v4 or `.bok` Jet v3), its volume (`part`), printed page (`page`),
  footnotes, and hierarchical `title` TOC are used directly (`page_number_source = "shamela"`).
- **Link companion PDFs to structured text.** Whenever both a text source (Shamela or Word) and a
  PDF exist for the same work, link them onto a single `Work` (`has_text = true`, `has_pdf = true`)
  so researchers read clean text and view the original PDF side by side.
- **No book text in git, chats, issues, or reports.** Reports contain file names, Shamela IDs, and
  numeric metrics only (validation excerpts truncated to 80 chars).
- **Scanned non-text PDFs (`SOW-03` §7):** image-only PDFs without a matching text file may be
  ingested as PDF-view works (`has_text = false`) or listed in the batch exceptions report; OCR
  transcription is outside baseline contract scope unless separately agreed (`D-022`).
- **Rights check (`Q-05`, `FR-RGT-03`):** only public-domain or rights-authorized batches move to
  `published`; unverified works stay `metadata_only`.

## 1. Batch schedule (`NVX-HRF-2026-SOW-03` §3.ي, §6)
| Batch | Content | Target window | Size |
|---|---|---|---|
| `b01-sample` | Representative sample across Shamela DB, PDF, and Word — demonstrated to Dr. Mohammed before bulk runs | W1 | 30–50 |
| `b02-pilot` | First tuned pilot batch + companion PDF pairing | W4–W5 | ~300 |
| `b03…b08` | Remaining corpus in ~500-book batches (cumulative `X / 3,000` reported every Thursday) | W6–W10 | ~500 each |
| Reconciliation | Final count audit and Arabic exceptions report | W11 | Full 3,000 |

## 2. Step-by-step procedure per batch
1. **Receive:** copy files into `data/raw/<batch>/` (including `master.db` or mapping sheet if
   provided) and log source Drive link + date in `data/reports/<batch>/RECEIPT.md`.
2. **Audit:**
   `python3 -m huruf_tools audit data/raw/<batch> --out data/reports/<batch>`
   Inspect `audit-report.md`: format breakdown (`shamela_sqlite`, `shamela_bok`, `pdf_text`,
   `pdf_scanned`, `docx`, `doc`, `txt`), Arabic ratio, companion PDF candidates, and duplicates.
3. **Verify Shamela & marker parameters:**
   - For `shamela_sqlite` (`.db`): verify whether `master.db` is present in the folder (or pass it
     at the batch root so book titles, authors, categories, and bios populate automatically).
   - For `shamela_bok` (`.bok`): ensure `mdbtools` (`mdb-tables`, `mdb-export`) is installed on the
     runner (`sudo apt-get install mdbtools` on Linux/WSL).
   - For Word/TXT files with printed markers: spot-check 3 files to confirm
     `--page-marker-position end|start`.
4. **Extract to HBIF:**
   `python3 -m huruf_tools extract data/raw/<batch> --out data/hbif/<batch> [--page-marker-position end]`
5. **Triage extraction failures:** group `extract-report.json` failures by reason code. Reproduce
   any new Shamela/PDF/Word quirk with a **synthetic** fixture test in `tools/huruf_tools/tests/`,
   fix the extractor, and re-run affected files.
6. **Dry-run ingest & companion PDF matching:**
   `php artisan huruf:import data/hbif/<batch> --pdf-dir=data/raw/<batch> --dry-run`
   Review matched companion PDFs, duplicates, and unmatched people/publishers.
7. **Resolve authorities:** merge author/publisher name variants in Filament (`Import → Authorities`).
8. **Ingest:**
   `php artisan huruf:import data/hbif/<batch> --pdf-dir=data/raw/<batch>`
   Creates `draft` works with volumes, TOC sections, pages, and attached private PDFs. Items scoring
   `< 70` are flagged `needs_review`.
9. **QA sampling:** inspect 100% of items scoring `< 70` plus a random 5% sample of `>= 70`:
   - title, contributors, 5-section assignment, and governorate tags;
   - multi-volume TOC jumps vs original Shamela/print TOC;
   - 3 random pages (printed page numbers, footnotes, preserved diacritics);
   - companion PDF alignment where linked.
   Record results in `data/reports/<batch>/qa.md`.
10. **Thursday client update** (Arabic, counts only): cumulative `X / 3,000` imported, batch QA
    pass count, exceptions needing client input (e.g. non-text scans, missing rights confirmation).
11. **Publish:** once rights basis (`M-05`) is verified on the batch, publish and index into
    Meilisearch, then update `tracking/PROGRESS.md` ("Content migration").

## 3. Quality score (`0–100`)
| Component | Weight | Rule |
|---|---|---|
| Arabic ratio | 25 | `>= 0.80` full points; linear down to `0` at `<= 0.30` |
| Structure | 25 | TOC present (`>= 3` headings) = `15`; real page boundaries (`shamela`, `pdf`, `markers`, `breaks`, not `virtual`) = `10` |
| Metadata | 25 | Title `10` + at least one contributor `10` + year or publisher `5` |
| Sanity | 25 | Page count in `1..5000` (`10`) + empty pages `<= 2%` (`10`) + garbage ratio `<= 1%` (`5`) |

## 4. Common format issues and deterministic fixes
| Symptom | Cause | Resolution |
|---|---|---|
| Shamela inline tags or footnote separator (`____` / `<span ...>`) | Shamela v3/v4 markup conventions | `extract/shamela.py` strips presentational tags, converts heading markers, and splits footnote blocks cleanly into `page.footnotes` |
| Shamela `.bok` fails with `mdbtools_missing` | Running on a machine without `mdb-export` | Run extraction in WSL / Linux / Docker container with `apt install mdbtools` |
| PDF glyphs in `U+FE70–U+FEFC` or NBSP `\xa0` | Legacy Arabic PDF font encoding | `extract/pdf.py` normalizes presentation forms via `clean_display` before RTL and lam-alef repairs |
| Reversed PDF lines or mirrored brackets/numbers | Visual-order PDF producer or MuPDF coordinate ordering | Automatic `looks_reversed` + `unreverse_line` and `fix_rtl_line` (`D-009`) |
| Same book exists in Shamela `.db` and `.pdf` | Companion source pair | Do **not** import as two separate works; attach the PDF as `pdf_volumes` on the Shamela text work |
| PDF has `< 20` chars/page and no Shamela/Word twin | Scanned image-only PDF | Classified `pdf_scanned`; either publish as PDF-view (`has_text = false`) or list in exceptions (`SOW-03` §7) |
