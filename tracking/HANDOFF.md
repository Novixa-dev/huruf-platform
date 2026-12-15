# Handoff

_Rewritten at every `/end-session` (60 lines max). Last update: 2026-12-15, SOW v3.0 alignment session._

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

## Next actions (developer machine)
1. Install prerequisites in `START-HERE.md` §2 (PHP 8.4, Docker, Node 24, pnpm, Python 3.12,
   LibreOffice, `mdbtools` on Linux/WSL) and run `make up`.
2. Run `/implement-task S00-T05` to scaffold `apps/api` (Laravel 13 + Filament 5 + Boost).
3. Run `/implement-task S00-T06` to scaffold `apps/web` (Next.js 16 + Tailwind v4 Huruf tokens).
4. Once `b01-sample` arrives (`M-02`), place it in `data/raw/b01-sample/` and run
   `/implement-task S00-T08`.

## Open questions (client)
- `Q-09` (50–100 search evaluation queries), `Q-16` (exact Shamela DB version & PDF naming on
  `b01-sample`), `Q-17` (preferred domain & public support bank accounts).

## Gotchas
- PHP 8.4 required (`apps/api`).
- MinIO is retired; `compose.yaml` uses RustFS locally (`D-008`).
- Never commit anything under `data/` or commercial pricing/receipts (`D-014`).
- `.bok` extraction requires `mdbtools` (`mdb-tables`, `mdb-export`) in PATH (installed in CI).
