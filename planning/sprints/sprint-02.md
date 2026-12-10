# Sprint 02: Filament admin, rights registry, Shamela/PDF/Word import pipeline, and 300-book pilot

| | |
|---|---|
| Weeks | W4–W5 (`22 Dec 2026 – 4 Jan 2027`) |
| Goal | Editorial staff manage the 5-section catalog, rights, and settings in Filament, and the first 300 books (from Al-Maktaba Al-Shamela, PDF, and Word, with companion PDFs linked) flow end to end into draft works |
| Stories | HRF-032, HRF-033, HRF-035, HRF-040, HRF-050, HRF-051, HRF-052, HRF-053, HRF-057 |
| Estimate | 70 h across the 4-engineer team |
| Milestone | M2 Pilot (300 books) & admin ready for staging |

## Entry criteria
- P1 data model frozen (M1).
- Sample `b01-sample` audited and pilot batch `b02-pilot` (300 books) received (M-02, M-04).

## Exit criteria
- 300 pilot books ingested as drafts (with Shamela TOC/volumes/pages preserved and companion PDFs attached where present), QA report recorded, and Thursday client count updated.
- Python and PHP Arabic normalizers match 100% on golden fixtures.
- Librarians can create, classify by section & governorate, attach rights, review, and publish a work in Filament.

## Tasks
- [ ] **S02-T01** Document extractor hardening on real sample issues (HRF-050) · 8 h
  - AC: every issue found in `S00-T08` reproduced as a synthetic test and fixed; `DOC` (LibreOffice), `HTML`, and `EPUB` extraction; optional CSV/XLSX metadata mapping onto HBIF; sample failure rate `< 2%`.
  - Plan:
  - Result:
- [ ] **S02-T02** PHP `ArabicNormalizer` port with golden parity tests (HRF-051) · 4 h
  - AC: `apps/api/app/Domain/Search/ArabicNormalizer.php` implements `searchKey`, `cleanDisplay`, `withOffsets`; Pest parity suite passes every case in `tools/huruf_tools/fixtures/arabic-normalization.golden.json` with identical `NORMALIZER_VERSION`.
  - Plan:
  - Result:
- [ ] **S02-T03** `php artisan huruf:import` ingest command with companion PDF linking (HRF-051, HRF-057) · 6 h
  - AC: `--dry-run` report (new, updated, duplicates, unmatched people/publishers, matched companion PDFs); idempotent by `sha256`; multi-volume & TOC insertion; attaches companion PDF/DOCX/EPUB files to the created work; Pest tests.
  - Plan:
  - Result:
- [ ] **S02-T04** Filament catalog resources across the 5 sections and governorates (HRF-032) · 14 h
  - AC: type-aware work form, governorate multi-select, people, publishers/institutions, 5-section category tree, collections & curated reading lists, serials, events, and tags in Arabic RTL; policy-protected; Pest tests per resource.
  - Plan:
  - Result:
- [ ] **S02-T05** Editorial workflow and review queue (`draft` → `in_review` → `published`) (HRF-033) · 6 h
  - AC: submit, return with reviewer comment, approve, publish, archive; state-machine tests; dedicated review queue; audit log entries.
  - Plan:
  - Result:
- [ ] **S02-T06** Rights holders and per-work rights registry (HRF-040) · 5 h
  - AC: source, permission basis, private attachment uploads, availability scope notes, verification, and 30-day expiry alerts; unverified rights force `metadata_only` (`FR-RGT-03`).
  - Plan:
  - Result:
- [ ] **S02-T07** Typed system settings: site identity, cost-feature switches/quotas/monthly caps, payment methods, notification channels, backups, search (HRF-035) · 5 h
  - AC: `spatie/laravel-settings` groups with Filament pages; per-feature kill switches, audience selectors (`public`/`registered`/`subscribers`), monthly spend caps, and payment/notification toggles; encrypted secrets; defaults per D-006, D-016, D-017.
  - Plan:
  - Result:
- [ ] **S02-T08** Permanent Filament import UI for staff (HRF-052) · 8 h
  - AC: upload batches (Shamela `.db`/`.bok`, DOCX/DOC, PDF, optional metadata sheet), live extraction status, quality scores, companion PDF pairing review, authority merges, approve, and re-process.
  - Plan:
  - Result:
- [ ] **S02-T09** Pilot batch `b02-pilot`: 300 books end to end (HRF-053) · 5 h
  - AC: runbook §2 executed; QA sample recorded in `data/reports/b02-pilot/qa.md`; PROGRESS "Content migration" updated; Arabic batch summary sent in Thursday report.
  - Plan:
  - Result:
- [ ] **S02-T10** Sprint review · 1 h
  - Result:
- [ ] **S02-T11** Al-Maktaba Al-Shamela corpus tuning (`master.db` metadata enrichment, category/governorate mapping, and PDF pairing manifest) (HRF-057) · 8 h
  - AC: maps Shamela author bios/dates, book descriptions, and Shamela categories onto Huruf's 5-section taxonomy; matches companion PDFs by book ID or normalized title+author; tested on synthetic v4 SQLite and v3 `.bok` corpora.
  - Plan:
  - Result:

## Client this sprint
- Deliver remaining batches of the 3,000-book corpus (M-04) and confirm rights basis for `b02-pilot` (M-05, Q-05).
- Review drafted researcher search queries (M-12, Q-09).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
