# Sprint 00: Foundation and discovery

| | |
|---|---|
| Weeks | W1 (calendar dates set at kickoff, when M-01 lands) |
| Goal | A working repository that Claude Code can operate safely, the import tooling proven on synthetic data, both apps scaffolded, and the client's sample audited so the import scenario is known |
| Stories | HRF-001, HRF-002, HRF-003, HRF-004, HRF-005, HRF-006 |
| Estimate | 36 h of ~35 h capacity (tooling work started before the agreement) |
| Milestone | **M0 Kickoff** (agreement signed, first payment, sample received) |

Task states: `[ ]` todo · `[~]` in progress · `[x]` done (evidence on the Result line) · `[!]` blocked (reason on the line).

## Entry criteria
- The client accepted the proposal direction (v2) and the agreement is ready to sign.
- Tooling prerequisites on the developer machine: Git, gh, Docker, PHP 8.4 + Composer, Node 24 LTS + pnpm, Python 3.12+, LibreOffice, Claude Code (START-HERE §2).

## Exit criteria
- `make test`, `make lint` and `make check-docs` pass locally and in CI.
- `make up` starts all local services; `apps/api` and `apps/web` run against them.
- The b01 sample is audited, the import scenario (A/B/C) is recorded in DECISIONS, and the client has the Arabic summary.
- Sprint 01 is planned (`/sprint-start 01`).

## Tasks
- [x] **S00-T01** Repository and Claude Code operating system (HRF-001) · 8 h
  - AC: CLAUDE.md under 200 lines with the session protocol and a doc map; path-scoped rules; specialist subagents; workflow and domain skills; hooks wired in `.claude/settings.json` (session state, file protection, formatting, tracking enforcement); START-HERE guide; product, architecture, design, engineering, AI-workflow, client and content docs; planning and tracking files.
  - Plan: done in the setup session (see SESSION-LOG 2026-11-20).
  - Result: CLAUDE.md 116 lines; 6 rules, 10 agents, 12 skills, 4 hooks (`bash -n` clean; protect-files verified to block .env, data/raw and keys); `make check-docs` → 0 errors. Commit 81102a2.
- [x] **S00-T02** Verify and pin stack versions (HRF-001) · 1 h
  - AC: `docs/02-architecture/tech-stack.md` lists exact versions with the date; compose images pinned; incompatibilities recorded as decisions.
  - Result: commit 81102a2. Pinned 2026-11-20 from Packagist, npm and Docker Hub. Findings: PHP 8.4 is required (Pest 5, activitylog 5, laravel-backup 10); MinIO images are no longer published → RustFS for local S3 (D-008); TypeScript 7 deferred.
- [x] **S00-T03** `huruf_tools` v0.1: normalizer, audit, extraction to HBIF (HRF-002) · 10 h
  - AC: normalizer passes the golden fixtures and invariants (idempotent, offsets exact); `audit`, `extract`, `validate`, `normalize` commands; DOCX, DOC (LibreOffice), TXT (encoding detection) and PDF (PyMuPDF) extractors; HBIF 1.0 JSON Schema; quality score; duplicates; reports never contain book text.
  - Result: commit 81102a2. `make tools-test` → 263 passed (53 golden cases; real DOCX/DOC/PDF fixtures built in tests); `make tools-lint` clean. PDF right-to-left repairs verified against MuPDF 1.28 behavior (D-009).
- [x] **S00-T04** Local services, Makefile and CI (HRF-003) · 3 h
  - AC: `compose.yaml` (postgres, redis, meilisearch, mailpit, rustfs + bucket job) on 127.0.0.1; `.env.example`; Makefile targets used in CLAUDE.md; CI jobs: guards (no client data or secrets, hooks parse), tools, docs.
  - Result: commit 81102a2. `docker compose config -q` passes; CI workflow validated as YAML. The first real `make up` happens on the developer machine in S00-T05 (no Docker daemon in the setup environment).
- [ ] **S00-T05** Scaffold `apps/api`: Laravel 13, Filament 5, Pest, Larastan, Pint, Sanctum, Scout, Horizon, Boost (HRF-004) · 6 h · needs PHP 8.4 and Docker running
  - AC: `php artisan test` passes, including a health endpoint test (DB, Redis, Meilisearch); `./vendor/bin/pint --test` and `./vendor/bin/phpstan analyse` clean; `/admin` login renders in Arabic RTL; Boost MCP appears in `/mcp`; CI `api` job green.
  - Plan (draft; confirm in plan mode):
    1. `make up`, then `composer create-project laravel/laravel:^13.11 apps/api`.
    2. `php artisan install:api` (Sanctum); require filament/filament ^5.11, laravel/scout, meilisearch/meilisearch-php, laravel/horizon, spatie/laravel-permission, spatie/laravel-activitylog, spatie/laravel-settings, spatie/laravel-medialibrary, spatie/laravel-backup, league/flysystem-aws-s3-v3 (ask before each `composer require`).
    3. Dev: pestphp/pest ^5 + pest-plugin-laravel (`pest --init`), larastan/larastan (phpstan.neon level 6), laravel/boost (`boost:install`, choose Claude Code).
    4. `.env.example` for the compose services; `APP_LOCALE=ar`, `APP_TIMEZONE=Asia/Aden`; S3 disks for RustFS.
    5. `php artisan filament:install --panels` → AdminPanelProvider at `/admin`, Arabic locale, RTL.
    6. Domain folders per `.claude/rules/backend-laravel.md`; problem+json exception rendering; `GET /api/v1/health`.
    7. Root `.mcp.json`: add `laravel-boost`; delete `apps/api/.mcp.json`; keep `apps/api/CLAUDE.md`.
    8. CI job `api`: PHP 8.4, postgres service, composer install, pint --test, phpstan, pest.
  - Result:
- [ ] **S00-T06** Scaffold `apps/web`: Next.js 16, TypeScript, Tailwind v4, shadcn/ui, next-intl, Vitest, Playwright (HRF-005) · 5 h
  - AC: `pnpm lint && pnpm typecheck && pnpm test && pnpm build` pass; a Playwright smoke test with axe passes on the home page; `<html lang="ar" dir="rtl">` with strings from `messages/ar.json`; Next DevTools MCP connects; CI `web` job green.
  - Plan (draft; confirm in plan mode):
    1. `pnpm create next-app@16.4 apps/web --ts --tailwind --eslint --app --src-dir --import-alias "@/*" --use-pnpm`; keep the generated AGENTS.md and CLAUDE.md.
    2. next-intl (`ar` default, no prefix); fonts with next/font (IBM Plex Sans Arabic, Amiri); logical Tailwind classes only.
    3. `pnpm dlx shadcn@4.23 init`; DirectionProvider `rtl`.
    4. Vitest + Testing Library; Playwright + @axe-core/playwright smoke test.
    5. `lib/api/server.ts` and `lib/api/client.ts` stubs (Sanctum cookie flow, `NEXT_PUBLIC_API_URL`).
    6. package scripts: dev, build, test, lint, typecheck, e2e. CI job `web`: Node 24, pnpm, lint, typecheck, test, build.
    7. The placeholder page is temporary: the design system arrives in S01-T02.
  - Result:
- [!] **S00-T07** Client kickoff: send the open questions and the materials checklist; record answers (HRF-006) · 2 h · waiting for the agreement (M-01)
  - AC: Q-01…Q-15 and M-01…M-14 sent in Arabic; answers recorded in `docs/06-client/open-questions.md` and DECISIONS; Saudi CR details (Q-01, M-06) requested in week 1.
  - Result:
- [!] **S00-T08** Audit the sample batch b01 and decide the import scenario (HRF-006) · 2 h · waiting for the sample (M-02)
  - AC: `data/reports/b01-sample/audit-report.md` exists; marker position checked on three books by hand; scenario recorded as a decision; problems found on real files reproduced as synthetic test cases for S02-T01; client summary in Arabic (counts only).
  - Plan: runbook §2 steps 1–5 (`audit`, then `extract` with the suggested options, then review the extract report).
  - Result:
- [ ] **S00-T09** Sprint 0 review and Sprint 1 planning · 1 h
  - AC: `/sprint-review 00` done; `/sprint-start 01` done with plans for its first three tasks; PROGRESS updated.
  - Result:

## Client this sprint
- Sign the agreement and make the first payment (M-01).
- Send the 30–50 book sample (M-02), any existing metadata (M-03) and the Saudi CR details (M-06).
- Answer the kickoff questions, starting with Q-01, Q-02, Q-05 and Q-11.

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity (estimated vs actual hours):
- Retro (keep / change / try):
