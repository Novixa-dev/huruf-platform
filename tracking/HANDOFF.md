# Handoff

_Rewritten at every `/end-session` (60 lines max). Last update: 2026-12-18, library interface live on staging._

## Where we are
- Sprint 00 (W1, Foundation & SOW v3.0 alignment): **5 of 9 tasks done**.
- The repository is fully updated to match **Final Scope v3.0 (`NVX-HRF-2026-SOW-03`)**,
  `NVX-HRF-2026-MOM-01`, `NVX-HRF-2026-AGR-01`, `NVX-HRF-2026-PMP-01`, and the official Huruf
  (`حروف / HORUF`) logo & brochure received `2026-12-01`.
- `huruf_tools` 0.2.0 supports Al-Maktaba Al-Shamela v4 SQLite (`.db` + `master.db`) and v3 `.bok`
  (via `mdbtools`), multi-volume HBIF 1.0 with footnotes/TOC, and PDF presentation-form fixes
  (265 tests passing, `ruff` clean, `check_docs.py` 0 errors).

## Just done
- `.gitattributes` added to enforce LF on hooks, Makefile, and Python scripts across Windows/Linux.
- Added `ADR-0011` (free-access library, donations + donor wall, optional Pro AI subscriptions),
  `ADR-0012` (Shamela import + companion PDF linking + out-of-scope OCR boundary), `ADR-0013`
  (PWA + Tauri Desktop + Android APK + P2 stores), amended `ADR-0008` (Sandbox-tested card gateway),
  and recorded `D-015…D-026`.
- Updated client dossier (`Q-01…Q-15` answered, `Q-16/Q-17` added), PRD v2.0, 5-section + 22
  governorate schema, API contract, design system (official Huruf sage/leaf green palette),
  roadmap, backlog, and S00–S10 sprint plans.
- Upgraded `huruf_tools` to `0.2.0` with Shamela extractors and multi-volume HBIF.

## Next actions
1. Staging is live at `https://huruf-platform.novixa.dev` (`sha-5863434`) and serves the library
   interface from `frontend/` (demo data; axe 0 violations at 320–1440 px). Next: connect it to the
   API (sections, search, reader) instead of `libraryData.ts`, and decide whether `apps/web` is kept
   or merged into `frontend/`. Fill in storage (R2) and mail in `/opt/huruf-platform/.env`.
2. Close S00-T06: run `pnpm dev` in `apps/web` and check that the Next DevTools MCP connects.
3. Once `b01-sample` arrives (`M-02`), place it in `data/raw/b01-sample/` and run
   `/implement-task S00-T08`.

## Open questions (client)
- `Q-09` (50–100 search evaluation queries), `Q-16` (exact Shamela DB version & PDF naming on
  `b01-sample`), `Q-17` (preferred domain & public support bank accounts).

## Gotchas
- The shared VPS is short on memory (7.7 GB, swap full) and disk. Staging runs lean (2.5 GB memory
  and 10 GB disk floors); raise the limits with the server's RAM before importing the library.
  `/opt/hadramout-center/backups` (49 GB) may grow nightly: the owner should check its retention.
- Unused Huruf images on the server can disappear (something outside Huruf removed `sha-65293b6`).
  Rerun the workflow without `tag` to rebuild instead of relying on a saved tag.
- PHP 8.4 required (`apps/api`), with `intl`, `pdo_pgsql`, `redis`, `mbstring`, `zip`, and `gd`. Where
  `php` is an older version, call `php8.4`.
- `/admin` and `/horizon` are closed outside `local` until S01-T05.
- The `api` container must not use `init: true`: its image's supervisor has to be process 1. Laravel
  containers stop with `SIGTERM` (the image's `SIGQUIT` is ignored), and `scheduler` needs its own
  health check (the image's probes a web server).
- Slow networks: `docker pull` and pnpm restart big downloads from zero. Retry, or fetch with resumable
  downloads.
- MinIO is retired; `compose.yaml` uses RustFS locally (`D-008`).
- Never commit anything under `data/` or commercial pricing/receipts (`D-014`).
- `.bok` extraction requires `mdbtools` (`mdb-tables`, `mdb-export`) in PATH (installed in CI).
