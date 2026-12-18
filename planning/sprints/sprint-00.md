# Sprint 00: Foundation, SOW v3.0 alignment, and Week 1 sample audit

| | |
|---|---|
| Weeks | W1 (target `1–7 Dec 2026`, anchored on M-01 agreement signature & 1st payment) |
| Goal | A working repository aligned with Final Scope v3.0 (`NVX-HRF-2026-SOW-03`), Shamela/PDF/Word import tooling proven on synthetic fixtures, both apps scaffolded, and the client's 30–50 book sample audited |
| Stories | HRF-001, HRF-002, HRF-003, HRF-004, HRF-005, HRF-006 |
| Estimate | 38 h across the 4-engineer team |
| Milestone | **M0 Kickoff & sample audit** |

Task states: `[ ]` todo · `[~]` in progress · `[x]` done (evidence on the Result line) · `[!]` blocked (reason on the line).

## Entry criteria
- Client approved the Integrated platform scope (`NVX-HRF-2026-MOM-01` and `NVX-HRF-2026-SOW-03` v3.0).
- Developer machine prerequisites: Git, `gh`, Docker, PHP 8.4 + Composer, Node 24 LTS + pnpm, Python 3.12+, LibreOffice (`mdbtools` on Linux/WSL for `.bok`), Claude Code (START-HERE §2).

## Exit criteria
- `make test`, `make lint`, and `make check-docs` pass locally and in CI.
- `make up` starts all local services; `apps/api` and `apps/web` run against them.
- The `b01-sample` batch (Shamela DB, PDF, Word) is audited, the exact Shamela schema (Q-16) and import scenario (A/B/C) are recorded in DECISIONS, and the sample output is demonstrated to Dr. Mohammed.
- Sprint 01 is planned (`/sprint-start 01`).

## Tasks
- [x] **S00-T01** Repository, Claude Code operating system, and SOW v3.0 documentation baseline (HRF-001) · 8 h
  - AC: CLAUDE.md under 200 lines with session protocol and doc map; path-scoped rules; specialist subagents; workflow and domain skills; hooks wired in `.claude/settings.json`; `.gitattributes` LF enforcement; product, architecture, design, engineering, AI-workflow, client, and content docs aligned with `NVX-HRF-2026-SOW-03` v3.0; `make check-docs` → 0 errors.
  - Plan: bootstrap in setup session (2026-11-20), then full SOW v3.0 alignment pass (2026-12-10).
  - Result: 6 rules, 10 agents, 12 skills, 4 LF bash hooks; ADR-0001…0013 and D-001…026 recorded; `make check-docs` → 0 errors.
- [x] **S00-T02** Verify and pin stack versions (HRF-001) · 1 h
  - AC: `docs/02-architecture/tech-stack.md` lists exact versions with date; compose images pinned; incompatibilities recorded as decisions.
  - Result: pinned from Packagist, npm, PyPI, and Docker Hub. PHP 8.4 required (D-010); RustFS replaces MinIO locally (D-008); PyMuPDF pinned to `<2` to preserve tested RTL extraction without `onnxruntime` bloat.
- [x] **S00-T03** `huruf_tools`: Arabic normalizer, corpus audit, and Shamela/DOCX/DOC/TXT/PDF extraction to multi-volume HBIF (HRF-002) · 12 h
  - AC: normalizer passes all golden fixtures and invariants; `audit`, `extract`, `validate`, `normalize` CLI commands; Shamela v4 SQLite (`.db`) and v3 Access (`.bok`), DOCX, DOC (LibreOffice), TXT, and PDF (PyMuPDF) extractors; multi-volume HBIF 1.0 JSON Schema validation; quality score; duplicates; reports never contain book text.
  - Result: all `pytest` tests passing (including golden Arabic normalization, real DOCX/PDF fixtures, and synthetic Shamela v4 SQLite / v3 `.bok` multi-volume fixtures); `ruff` lint and format clean.
- [x] **S00-T04** Local services, Makefile, `.gitattributes`, and CI (HRF-003) · 3 h
  - AC: `compose.yaml` (postgres, redis, meilisearch, mailpit, rustfs + bucket init) bound to `127.0.0.1`; `.env.example`; `.gitattributes` preserving LF on Windows/Linux; Makefile targets; CI jobs (`guard`, `tools`, `docs`).
  - Result: `compose.yaml`, `Makefile`, `.gitattributes`, and `.github/workflows/ci.yml` verified.
- [x] **S00-T05** Scaffold `apps/api`: Laravel 13, Filament 5, Pest, Larastan, Pint, Sanctum, Scout, Horizon, Boost (HRF-004) · 6 h · needs PHP 8.4 and Docker running
  - AC: `php artisan test` passes, including `GET /api/v1/health` (DB, Redis, Meilisearch); `./vendor/bin/pint --test` and `./vendor/bin/phpstan analyse` clean; `/admin` login renders in Arabic RTL; Boost MCP configured; CI `api` job green.
  - Plan (draft; confirm in plan mode):
    1. `make up`, then `composer create-project laravel/laravel:^13.11 apps/api`.
    2. `php artisan install:api` (Sanctum); require `filament/filament:^5.11`, `laravel/scout`, `meilisearch/meilisearch-php`, `laravel/horizon`, `spatie/laravel-permission`, `spatie/laravel-activitylog`, `spatie/laravel-settings`, `spatie/laravel-medialibrary`, `spatie/laravel-backup`, `league/flysystem-aws-s3-v3`.
    3. Dev: `pestphp/pest:^5` + `pest-plugin-laravel`, `larastan/larastan` (level 6), `laravel/boost` (`boost:install` for Claude Code).
    4. `.env.example` for compose services; `APP_LOCALE=ar`, `APP_TIMEZONE=Asia/Aden`; S3 public/private disks on RustFS.
    5. `php artisan filament:install --panels` → `AdminPanelProvider` at `/admin` in Arabic RTL with Huruf sage-green theme tokens.
    6. Domain folders per `.claude/rules/backend-laravel.md`; `application/problem+json` exception rendering; `GET /api/v1/health`.
    7. Root `.mcp.json`: register `laravel-boost`; keep `apps/api/CLAUDE.md`.
    8. CI job `api`: PHP 8.4, Postgres service, `pint --test`, `phpstan`, `pest`.
  - Result: scaffold in place. Pest 16 passed on PHP 8.4.28 (health, problem+json, RTL admin login, proxy, Horizon), Pint and PHPStan level 6 clean, `composer audit` clean. Ran in `staging` mode: migrations up and down, Horizon supervisor running, `/api/v1/health` 200, and 503 when Meilisearch stops. Local run used PostgreSQL 16; CI uses 18. Docker image built and released with `deploy/scripts/remote-deploy.sh` against real PostgreSQL 18, Redis, Meilisearch and nginx: all containers healthy, `/`, `/api/v1/health`, `/admin/login` 200 through nginx, second release took a database dump first. CI `api` job green on `main` (`65293b6`, `2bb0933`); first staging release `sha-2bb0933` live on `huruf-platform.novixa.dev` on 2026-12-18 (`/api/v1/health` 200 with database, Redis and Meilisearch ok).
- [~] **S00-T06** Scaffold `apps/web`: Next.js 16, TypeScript, Tailwind v4, shadcn/ui, next-intl, Vitest, Playwright (HRF-005) · 5 h
  - AC: `pnpm lint && pnpm typecheck && pnpm test && pnpm build` pass; Playwright smoke test with `axe` passes on home page; `<html lang="ar" dir="rtl">` with strings from `messages/ar.json` and official Huruf green CSS tokens; Next DevTools MCP connects; CI `web` job green.
  - Plan (draft; confirm in plan mode):
    1. `pnpm create next-app@16.4 apps/web --ts --tailwind --eslint --app --src-dir --import-alias "@/*" --use-pnpm`; keep generated `AGENTS.md`.
    2. `next-intl` (`ar` default without prefix); `next/font` (`IBM Plex Sans Arabic`, `Amiri`); logical Tailwind classes only.
    3. `pnpm dlx shadcn@4.23 init`; `DirectionProvider` RTL; apply Huruf brand tokens (`#668766` / `#3D5A3E`, `#B0CE80`).
    4. Vitest + Playwright + `@axe-core/playwright`; CI job `web`.
  - Result: scaffold in place (Next.js 16.5). ESLint, Prettier, `tsc`, Vitest (2) and `next build` pass; Playwright with `axe` 4 passed at 390 px and 1280 px, including an Arabic 404. Docker image runs as `node` with all capabilities dropped. CI `web` job green on `main` (`65293b6`, `2bb0933`); home page live on staging. Pending: Next DevTools MCP connection not checked (it needs `pnpm dev` running).
- [x] **S00-T07** Record scope-review answers (`MOM-01` & `SOW-03`) and update open questions & materials checklist (HRF-006) · 2 h
  - AC: answers to Q-01…Q-15 recorded in `docs/06-client/open-questions.md` and `tracking/DECISIONS.md` (D-015…D-026); follow-up items Q-16 (exact Shamela DB schema) and Q-17 (preferred domain & support accounts) tracked alongside M-01…M-15.
  - Result: completed from `NVX-HRF-2026-MOM-01`, `NVX-HRF-2026-SOW-03`, and `2026-12-01` logo delivery (commits `16034cd`, `1fbc63d`).
- [!] **S00-T08** Audit the Week 1 sample batch `b01-sample` (Shamela, PDF, Word) and review sample output with client (HRF-006) · 2 h · waiting for M-01 & M-02
  - AC: `data/reports/b01-sample/audit-report.md` generated; Shamela format (`.bok` vs v4 SQLite `master.db`, Q-16) and companion PDF naming verified; scenario recorded in DECISIONS; real-file edge cases reproduced as synthetic tests for S02-T01; Arabic sample summary shared with Dr. Mohammed.
  - Plan: runbook §2 steps 1–5 (`huruf_tools audit`, then `extract`, then inspect sample TOC/pages/PDF pairing).
  - Result:
- [ ] **S00-T09** Sprint 0 review and Sprint 1 planning · 1 h
  - AC: `/sprint-review 00` done; `/sprint-start 01` done with task plans; PROGRESS updated.
  - Result:

## Client this sprint
- Countersign Agreement `NVX-HRF-2026-AGR-01` and transfer 1st milestone payment (M-01).
- Send `b01-sample` (30–50 books across Shamela, PDF, and Word) plus Shamela format/catalog DB (M-02, M-03, Q-16) and preferred domain name (M-09, Q-17).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity (estimated vs actual hours):
- Retro (keep / change / try):
