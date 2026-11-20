# Book import runbook (Novixa-internal)

This is how Novixa takes the client's ~3,000 books from raw files to published works. The import is
delivered as a service to the client. These tools and steps are internal.

## 0. Principles
- Originals are never modified. Every output can be reproduced from `data/raw` plus the tool
  version.
- Deterministic first; AI only for suggestions, and a human reviews them.
- No book text in chats, commits, tickets, or reports. Reports contain counts, IDs, and
  80-character snippets at most.
- Nothing is published without verified rights (Q-05).

## 1. Batches
| Batch | Content | When | Size |
|---|---|---|---|
| b01-sample | The client's 30–50 representative books | W1 | 30–50 |
| b02-pilot | The first 300 books after tuning | W5 | 300 |
| b03…b0N | The remaining books in batches of about 500 | W7–W11 | about 500 each |

## 2. Steps per batch
1. **Receive:** copy into `data/raw/<batch>/` (read-only) and record the source (link or drive)
   and date in `data/reports/<batch>/RECEIPT.md`.
2. **Audit:** `python3 -m huruf_tools audit data/raw/<batch> --out data/reports/<batch>`. Read
   `audit-report.md`.
3. **Decide parameters:** the page-marker position (`end` or `start`), the target virtual page
   size, and whether `.doc` conversion is needed (LibreOffice).
4. **Extract:**
   `python3 -m huruf_tools extract data/raw/<batch> --out data/hbif/<batch> [--page-marker-position end] [--target-page-chars 1800]`
5. **Triage failures:** group `extract-report.json` errors by reason. Fix tools through tests
   (see the `book-import` skill), then re-run the affected files.
6. **Dry-run ingest:** `php artisan huruf:import data/hbif/<batch> --dry-run`. It reports new and
   updated works, duplicates, unmatched people, and unmatched publishers.
7. **Resolve people and publishers:** merge suggestions in the admin (Import → Batch →
   Authorities).
8. **Ingest:** `php artisan huruf:import data/hbif/<batch>`. Works are created as `draft`;
   items with a score below 70 become `needs_review`.
9. **QA sample:** review all items scoring below 70, plus a random 5% of the rest. Check:
   - the title and metadata;
   - TOC versus source;
   - 3 random pages against the source;
   - printed page numbers;
   - diacritics preserved.

   Record each result in `data/reports/<batch>/qa.md`.
10. **Report to the client** (Arabic, counts only): imported, needing review, failed (with
    reasons), duplicates. Ask the client to confirm rights for the batch (M-05).
11. **Publish:** after rights confirmation, bulk-submit for review, then the librarian publishes
    (or uses a bulk publish action with an audit trail).
12. **Track:** add a line to `tracking/PROGRESS.md` under "Content migration" (batch, counts,
    date).

## 3. Quality score (0–100)
| Component | Weight | Rule |
|---|---|---|
| Arabic ratio | 25 | ≥0.8 earns full points; scaled down to 0 at 0.3 |
| Structure | 25 | TOC present (≥3 headings) earns 15; real page numbers (not virtual) earn 10 |
| Metadata | 25 | Title 10, at least one contributor 10, year or publisher 5 |
| Sanity | 25 | Page count within the expected range; no empty pages over 2%; no long garbage runs (non-letter ratio) |

Below 70 the item gets `needs_review`. Below 40 it is likely scanned or broken and gets
`failed: low_quality`, flagged for OCR consideration (P2).

## 4. Common issues and fixes
| Symptom | Likely cause | Fix |
|---|---|---|
| Words appear reversed (ةباتك) | The PDF producer wrote Arabic left to right | `looks_reversed` + `unreverse_line` (automatic, warning `reversed_text_fixed`); verify on a sample |
| Numbers reversed («٥٤٤١»), brackets mirrored, final «.» at the line start, words around Latin text out of order | How MuPDF orders right-to-left lines | `fix_rtl_line` (automatic, warning `rtl_lines_reordered:N`); spot-check 3 pages |
| «الأول» appears as «األول» | Lam-alef ligature in the PDF | Word-initial cases repaired automatically (`lam_alef_artifacts:N`); mid-word cases («السالم» for «السلام») need review. Prefer the DOCX source when the client has it |
| Letters like ﻛﺘﺎﺏ | Presentation forms | `clean_display` maps them (automatic) |
| One giant page | No page breaks or markers | Virtual pages (automatic); set `printed_number` to null |
| Page numbers shifted by one | Marker at the page start, not the end | Re-run with `--page-marker-position start` |
| Mojibake (ÇáßÊÇÈ) | cp1256 decoded as Latin-1 | charset-normalizer handles it; force with `--encoding cp1256` if needed |
| No text in PDF | Scanned | Mark `scanned`; OCR in P2, by agreement |
| Footnotes inline | Source formatting | Accept in P1; a footnote detector may be added later |

## 5. Timeline at scenario A or B
- **Extraction:** minutes per batch.
- **Human work:** mostly the QA sample and the authority (people and publisher) merges, about 1–2
  minutes per sampled book.
- **Budget:** about 80 hours of review assistant time across all batches. Track actual hours in
  PROGRESS.
