---
name: book-import
description: Operating procedure for auditing and importing client book batches into Huruf (audit → extract → HBIF validate → ingest dry-run → ingest → review 5% sample → report). Use when handling files in data/raw, running huruf_tools, or the huruf:import command.
paths:
  - "tools/huruf_tools/**"
  - "apps/api/app/Domain/Import/**"
  - "apps/api/app/Console/Commands/*Import*"
---

# Book import procedure

Full runbook: `docs/07-content/book-import-runbook.md`. Architecture:
`docs/02-architecture/import-pipeline.md`.

1. **Receive.** Client files go to `data/raw/<batch-id>/` (for example `b01-sample`,
   `b02-main-1`). Never edit them.
2. **Audit.**
   ```
   python3 -m huruf_tools audit data/raw/<batch> --out data/reports/<batch>
   ```
   Read `audit-report.md`: the format mix, text vs scanned, Arabic ratio, duplicates, page-marker
   style, and the recommended scenario.
3. **Extract.**
   ```
   python3 -m huruf_tools extract data/raw/<batch> --out data/hbif/<batch> [--page-marker-position end|start] [--target-page-chars 1800]
   ```
   Every output file is validated against the HBIF schema. Failures are listed in
   `extract-report.json`.
4. **Fix systematically.** Group failures by cause. Fix the extractor with a synthetic fixture
   and a test, then re-run only the affected files.
5. **Dry-run ingest.** `php artisan huruf:import data/hbif/<batch> --dry-run` reports what would
   be created or merged, plus duplicates, unknown people, and unknown publishers.
6. **Ingest.** `php artisan huruf:import data/hbif/<batch>` creates works as **draft** with status
   `needs_review` when the quality score is below 70.
7. **Review a 5% sample** in Filament (Import → Batch → Review). Compare the text with the source
   file, and check the table of contents, page numbers, and metadata. Record each result in the
   batch report.
8. **Report.** Write `data/reports/<batch>/batch-summary.md` (counts and issues, no book text) and
   add a one-line summary to `tracking/PROGRESS.md` under "Content migration".

Never publish imported works automatically. Publication follows the editorial workflow after
rights are verified.
