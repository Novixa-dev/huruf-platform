# Handoff

_Rewritten at every `/end-session` (60 lines max). Last update: 2026-11-20, setup session._

## Where we are
- Sprint 00 (W1, Foundation and discovery): 4 of 9 tasks done.
- The repository, documentation, plans, tracking and the Claude Code operating system are in
  place. `huruf_tools` v0.1 works end to end on synthetic data (263 tests).
- The project has not formally started: the agreement and first payment (M-01) and the book
  sample (M-02) are pending on the client side.

## Just done
- S00-T01 Claude Code operating system and all docs.
- S00-T02 versions pinned: PHP 8.4 required (D-010); RustFS replaces MinIO locally (D-008).
- S00-T03 `huruf_tools`: normalizer (golden fixtures), audit, DOCX/DOC/TXT/PDF extraction to
  HBIF, schema validation, quality score, duplicates. PDF right-to-left repairs (D-009).
- S00-T04 compose services, Makefile, CI (guards, tools, docs).

## Next actions (developer machine)
1. Install the prerequisites in START-HERE §2 (PHP 8.4, Docker, Node 24, pnpm, Python 3.12,
   LibreOffice, Claude Code), then `/doctor` inside Claude Code.
2. In the repo root: `claude`, then `/onboard` (reads every doc once and writes
   `tracking/ONBOARDING-REPORT.md`), then `/clear`.
3. `make tools-install && make test && make check-docs` (all should pass).
4. `cp .env.example .env` (set local passwords) and `make up`.
5. `/implement-task S00-T05` (scaffold apps/api; the plan is drafted in sprint-00).
6. `/implement-task S00-T06` (scaffold apps/web).
7. When the client sends the sample: copy it to `data/raw/b01-sample/` and run
   `/implement-task S00-T08`.

## Open questions (client)
- Q-01 Saudi CR and linked bank account (card payments), Q-02 file formats, Q-05 rights per
  batch, Q-11 milestone approver. Full list: `docs/06-client/open-questions.md`.

## Gotchas
- PHP 8.4, not 8.3: Pest 5 and current Spatie packages refuse 8.3.
- MinIO images are gone from Docker Hub; `compose.yaml` uses RustFS plus an aws-cli bucket job.
- Read "PDF text" in `tools/huruf_tools/README.md` before touching `extract/pdf.py`.
- Never commit anything under `data/`. Hooks block edits to `data/raw/`, `.env*` and migrations
  already on `main`.
- The Stop hook refuses to end a session with code changes but no tracking update. Bypass only
  deliberately: `HURUF_SKIP_TRACKING_CHECK=1`.
- `git push` and dependency changes always ask first (settings.json).
