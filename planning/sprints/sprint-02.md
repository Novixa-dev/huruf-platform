# Sprint 02: Catalog admin, rights, editorial workflow, import v1 and the pilot batch

| | |
|---|---|
| Weeks | W4–W5 |
| Goal | Librarians manage the catalog in the admin, and the first 300 books flow from files to draft works through the full pipeline |
| Stories | HRF-032, HRF-033, HRF-035, HRF-040, HRF-050, HRF-051, HRF-052, HRF-053 |
| Estimate | 60 h of ~70 h capacity |
| Milestone | M2 Pilot (internal) |

## Entry criteria
- The P1 data model is frozen (M1).
- The full book set (M-04) received, or at least the pilot 300.

## Exit criteria
- 300 pilot books ingested as drafts, with a QA report and a client summary.
- Python and PHP normalizers agree on every golden case.
- Librarians can create, review and publish a work in the admin.

## Tasks
- [ ] **S02-T01** Extractor hardening on the real sample (HRF-050) · 8 h
  - AC: every problem found in S00-T08 reproduced as a synthetic fixture and fixed; HTML and EPUB extraction; optional metadata sheet (CSV/XLSX) mapped onto HBIF metadata; failure rate on the sample below 2%.
  - Plan:
  - Result:
- [ ] **S02-T02** PHP `ArabicNormalizer` port with golden parity tests (HRF-051) · 4 h
  - AC: `apps/api/app/Domain/Search/ArabicNormalizer.php` implements `searchKey`, `cleanDisplay`, `withOffsets`; a Pest test runs every case in `tools/huruf_tools/fixtures/arabic-normalization.golden.json`; same `NORMALIZER_VERSION`.
  - Plan:
  - Result:
- [ ] **S02-T03** `php artisan huruf:import` ingest command (HRF-051) · 6 h
  - AC: `--dry-run` report (new, updated, duplicates, unmatched people and publishers); idempotent by sha256; authority matching by normalized names; works created as `draft`, `needs_review` below score 70; queued page inserts; Pest tests with HBIF fixtures.
  - Plan:
  - Result:
- [ ] **S02-T04** Filament catalog resources (HRF-032) · 14 h
  - AC: type-aware work form; people, publishers, category tree, collections, serials, events and tags resources; Arabic labels; filters and bulk actions; policy-checked; Pest tests per resource.
  - Plan:
  - Result:
- [ ] **S02-T05** Editorial workflow and review queue (HRF-033) · 6 h
  - AC: submit, return with note, approve, publish, archive; state machine tests; review queue page; activity log entries.
  - Plan:
  - Result:
- [ ] **S02-T06** Rights holders and rights records (HRF-040) · 5 h
  - AC: verification status, documents on the private disk, expiry alerts; unverified rights force `metadata_only` (tested now, enforced by AccessResolver in S04).
  - Plan:
  - Result:
- [ ] **S02-T07** Settings pages: site, payments, AI, backups, search (HRF-035) · 4 h
  - AC: spatie/laravel-settings groups with Filament pages; validation; defaults per D-005 and D-006.
  - Plan:
  - Result:
- [ ] **S02-T08** Admin import UI (HRF-052) · 8 h
  - AC: batches list, upload, dry-run results, authority merges, approve and re-process; only staff with the import permission.
  - Plan:
  - Result:
- [ ] **S02-T09** Pilot batch b02: 300 books end to end (HRF-053) · 5 h
  - AC: runbook §2 followed; QA sample recorded in `data/reports/b02-pilot/qa.md`; counts in PROGRESS "Content migration"; Arabic summary sent to the client (counts only).
  - Plan:
  - Result:
- [ ] **S02-T10** Sprint review · 1 h
  - Result:

## Client this sprint
- Full book set (M-04) and rights confirmation for the pilot batch (M-05, Q-05).
- 50–100 real research queries for the search evaluation (M-12, Q-09).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
