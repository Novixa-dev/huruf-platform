---
name: verify
description: Run Huruf's quality gates for whatever changed — formatters, linters, static analysis, type checks, unit/feature tests, docs integrity — and report evidence. Use before every commit and whenever asked to check work.
---

# Verify the current change

Changed files:
!`git status --porcelain | head -n 60 2>/dev/null || true`

Run only the gates for the areas that changed, plus the docs check. Run all gates if `compose.yaml`,
`.github/`, or `.claude/` changed.

| Area changed | Commands (from repo root) |
|---|---|
| `apps/api/**` | `cd apps/api && ./vendor/bin/pint --test && ./vendor/bin/phpstan analyse --no-progress && php artisan test --compact` |
| `apps/web/**` | `cd apps/web && pnpm lint && pnpm typecheck && pnpm test --run` (+ `pnpm e2e --grep <journey>` for UI journeys) |
| `tools/**`, `scripts/**` | `ruff format --check tools scripts && ruff check tools scripts && python3 -m pytest tools/huruf_tools -q` |
| normalizer (either language) | both suites above; the PHP parity test reads the golden fixtures |
| any `*.md` in docs, planning, tracking | `python3 scripts/check_docs.py` |

Rules:
- Paste each command and the last lines of its output (pass/fail counts). Do not claim success
  without output.
- If something fails, fix the root cause. Never skip, delete, or weaken a test or lint rule to get
  green, and never add `@phpstan-ignore` or `eslint-disable` without a written reason.
- If a gate cannot run (for example, the app is not scaffolded yet), say so explicitly.
- End with: `VERIFY: PASS` or `VERIFY: FAIL (<what>)`.
