# Huruf — Yemeni Digital Library (حروف — المكتبة الرقمية اليمنية)

Novixa is building **Huruf** for Dr. Mohammed bin Salem bin Ali Jaber (Dar Al-Wifaq). It is an
Arabic-first, **100% free-access** research library for Yemeni knowledge across **5 sections**
(`documents`, `manuscripts`, `books`, `theses_research`, `periodicals`) and all Yemeni
governorates, with:
- Arabic full-text, compound, semantic, and P2 cross-lingual search
- a customizable research reader with side-by-side comparison and deep-link citations
- granular free-access and multi-format download policies (`PDF`, `DOCX`, `TXT`, `EPUB`)
- library donations (+ opt-in donor wall) and optional Pro AI subscriptions (receipt + Sandbox/live card)
- Al-Maktaba Al-Shamela (`.db`/`.bok`), PDF, and Word import tools + AI research tools

All client material is **confidential**.

## Every session starts the same way
1. The SessionStart hook prints `tracking/HANDOFF.md`, the PROGRESS status, and the open tasks of
   the current sprint. Read them before doing anything else.
2. Work on **one task at a time**: the one named in HANDOFF "Next actions", or the user's request.
3. Read only the docs the task needs (doc map below). Don't load everything into context.
4. If `tracking/ONBOARDING-REPORT.md` does not exist yet, run `/onboard` first.

## How work gets done
Use `/implement-task <TASK-ID>`. It runs this loop:

**Explore** (plan mode) → **Plan** (written into the sprint file) → **Test first** → **Implement** →
**Verify** (`/verify`) → **Review** (fresh-context subagents) → **Track** → **Commit**.

- The full method is in `docs/05-ai-workflow/claude-operating-manual.md`.
- End every session with `/end-session`.
- If you have corrected course twice on the same problem, stop and record what you learned in
  HANDOFF. Recommend `/clear` and a sharper prompt.

## Repository map
```
apps/api/      Laravel 13 + Filament 5 (API, admin /admin, contributor portal /portal), PHP 8.4
apps/web/      Next.js 16 App Router + TypeScript + Tailwind (public site + reader), pnpm
tools/         Python huruf_tools: Arabic normalizer, corpus audit, extraction → HBIF JSON
docs/          product, architecture (+ADRs), design, engineering, AI workflow, client, content
planning/      roadmap, backlog (story IDs), sprints/sprint-NN.md (task checklists), risks
tracking/      PROGRESS, HANDOFF, SESSION-LOG, DECISIONS, CHANGELOG
data/          client files and import outputs: gitignored, never committed
compose.yaml   local services: postgres, redis, meilisearch, mailpit, rustfs (S3)
```
`apps/*` are created in Sprint 0 (tasks S00-T05 and S00-T06). Until then only `tools/` holds code.

## Commands
- Root: `make up`, `make down`, `make test`, `make lint`, `make check-docs`, `make tools-test`
- api: `php artisan test`, `./vendor/bin/pint`, `./vendor/bin/phpstan analyse`, `php artisan migrate`
- web: `pnpm dev`, `pnpm test`, `pnpm lint`, `pnpm typecheck`, `pnpm e2e`
- tools: `python3 -m pytest tools/huruf_tools -q`, `python3 -m huruf_tools audit data/raw/<batch>`

Run the narrowest test that proves the change, then the app's full suite before committing.

## Hard rules
- **IMPORTANT: Arabic-first and RTL.**
  - Use logical properties only: Tailwind `ms-/me-/ps-/pe-/start-/end-`, never `ml-/mr-/left-/right-`.
  - Never hard-code UI strings. Use translation keys and follow `docs/03-design/ui-copy-arabic.md`.
- **IMPORTANT: Client books and data never enter git, issues, PR text, or commit messages.**
  They live in `data/` (gitignored).
- **One normalizer per language.** The Arabic normalizer in Python and in PHP must both pass
  `tools/huruf_tools/fixtures/arabic-normalization.golden.json`. Change the spec first, then both
  implementations.
- **Access.** Every content-access decision goes through the backend `AccessResolver`. The frontend
  only renders what the API returns.
- **Money.** Integers in minor units plus an ISO 4217 currency. Never floats.
- **Secrets.** Never read, print, or commit `.env` files or keys. Use `.env.example` to document
  variables.
- **Migrations.** Never edit a migration already on `main`; add a new one. Migrations must be
  reversible.
- **Tests.**
  - Every behavior change ships with tests.
  - Every bug fix starts with a failing test.
  - Show evidence: commands and their output.
- **Docs stay true.** A change to behavior, schema, API, or architecture updates its doc in the same
  commit. A significant decision becomes an ADR (`/new-adr`).
- **Scope.** Build only what the task's acceptance criteria need. Ideas go to the Inbox section of
  `planning/backlog.md`.
- **Dependencies.** Prefer what is already installed. A new package needs a reason in the commit
  body (and an ADR if architectural).

## Doc map (read on demand)
| When working on… | Read |
|---|---|
| What we build, scope, FR IDs | `docs/01-product/prd.md`, `docs/01-product/vision-and-scope.md` |
| Roles and permissions | `docs/01-product/roles-and-permissions.md` |
| Pages and user journeys | `docs/01-product/sitemap-and-journeys.md` |
| Tables, relations, enums | `docs/02-architecture/data-model.md` |
| Endpoints and payloads | `docs/02-architecture/api-contract.md` |
| Search, Arabic normalization | `docs/02-architecture/search-and-arabic.md` + skill `arabic-text-normalization` |
| Access policies, orders, payments | `docs/02-architecture/access-and-commerce.md` + skills `access-policy`, `payments` |
| AI features and budgets | `docs/02-architecture/ai-features.md` |
| Book import and HBIF | `docs/02-architecture/import-pipeline.md`, `docs/07-content/book-import-runbook.md` |
| Reader | `docs/02-architecture/reader.md` |
| Security and privacy | `docs/02-architecture/security-and-privacy.md` |
| Hosting, CI/CD, backups | `docs/02-architecture/infrastructure-and-operations.md` |
| Why X was chosen | `docs/02-architecture/adr/` |
| UI, tokens, components | `docs/03-design/design-system.md`, `docs/03-design/ui-copy-arabic.md` |
| Code style, testing, DoD, git | `docs/04-engineering/*` |
| Client facts and open questions | `docs/06-client/*` |

Path-scoped conventions in `.claude/rules/` load automatically when you touch matching files.

## Subagents (`.claude/agents/`)
- **Implementers:** `backend-laravel`, `frontend-nextjs`, `search-engineer`, `import-engineer`
- **Reviewers (fresh context, read-only):** `code-reviewer`, `security-reviewer`,
  `arabic-ux-reviewer`, `qa-engineer`
- **Planning:** `architect`, `docs-keeper`

Delegate investigations that read many files to a subagent so the main context stays clean.

## When compacting
Preserve:
- the current task ID and its acceptance criteria
- files changed
- commands that failed and their errors
- decisions taken (and whether an ADR is pending)
- the next concrete step
