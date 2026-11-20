# Tooling setup: Claude Code, plugins, MCP servers and skills

Checked against the Claude Code documentation on 2026-11-20 (sources in `research-notes.md`).
Re-check names in `/plugin` → Discover before installing; marketplaces change.

## 1. Claude Code
- Install the latest Claude Code and keep it updated. Run `/doctor` once.
- **Recommended model use:**
  - main sessions on the strongest available model;
  - reviewer and architect subagents pinned to `opus` with high effort;
  - `docs-keeper` on `sonnet`.

  `/model` and agent frontmatter control this.
- **Permission modes:**
  - auto mode (a classifier reviews risky actions) or manual mode for daily work;
  - `plan` mode for exploration;
  - never `bypassPermissions` on your main machine.

## 2. Project configuration (committed)
| File | What it does |
|---|---|
| `CLAUDE.md` | Rules, protocol, doc map |
| `.claude/settings.json` | Permissions (allow, ask, deny) and hooks (SessionStart, PreToolUse, PostToolUse, Stop) |
| `.claude/hooks/*.sh` | session-start (inject state), protect-files, format-file, stop-tracking-check |
| `.claude/rules/*.md` | Path-scoped conventions (backend, frontend, python, docs, security, arabic-rtl) |
| `.claude/agents/*.md` | 10 subagents (see the operating manual §6) |
| `.claude/skills/*/SKILL.md` | Workflows: onboard, start-session, implement-task, verify, end-session, sprint-start, sprint-review, new-adr. Knowledge: arabic-text-normalization, access-policy, book-import, payments |
| `.mcp.json` | Project MCP servers: playwright and next-devtools now; laravel-boost added in S00-T05 |

Personal and machine-specific overrides go in `.claude/settings.local.json` and `CLAUDE.local.md`.
Both are gitignored.

## 3. MCP servers
| Server | Why | Config |
|---|---|---|
| **Playwright** (`@playwright/mcp`) | Claude drives a real browser to verify UI, take RTL screenshots, and run journeys | In `.mcp.json` |
| **Next.js DevTools** (`next-devtools-mcp`) | Live errors, routes, and version-matched Next.js docs from the running dev server | In `.mcp.json`; needs `pnpm dev` running |
| **Laravel Boost** (`php artisan boost:mcp`) | Version-correct Laravel and Filament docs search, DB schema, routes, tinker, logs | Added in S00-T05: `{"command":"php","args":["apps/api/artisan","boost:mcp"]}`; works only with `APP_ENV=local` or `APP_DEBUG=true` |
| GitHub | Issues and PRs | Prefer the `gh` CLI (more context-efficient); the GitHub plugin is optional |
| Meilisearch (optional) | Recent Meilisearch versions expose a native MCP endpoint (bearer auth) | Add only if useful during S03 or S04 search tuning; use a search-only key |

## 4. Plugins (official marketplace `claude-plugins-official`)
Install at project scope: `/plugin install <name>@claude-plugins-official`, or from the shell with
`claude plugin install <name>@claude-plugins-official`.

| Plugin | Use |
|---|---|
| `commit-commands` | Commit and PR helpers |
| `security-guidance` | Inline security warnings while editing |
| `typescript-lsp` | Code intelligence for apps/web |
| `pyright-lsp` | Code intelligence for tools/ |
| PHP code-intelligence plugin (search Discover for "php") | apps/api |
| `frontend-design` (if listed) | Stronger UI craft for pages and components |

**Bundled skills** already available: `/code-review` (reviews the diff in a fresh subagent),
`/simplify`, `/debug`, and `/batch` (fan-out changes across worktrees). The project's own `verify`
skill is run before commits automatically by Claude Code's commit instructions.

## 5. Framework-provided agent context
- **Laravel Boost** (`composer require laravel/boost --dev && php artisan boost:install`):
  - Choose Claude Code when asked. It writes `apps/api/CLAUDE.md` with guidelines inside a
    `<laravel-boost-guidelines>` block, plus agent skills and `.mcp.json` entries.
  - Keep `apps/api/CLAUDE.md`. It loads on demand when Claude works in apps/api.
  - Delete the generated `apps/api/.mcp.json`; the root `.mcp.json` is the one Claude reads when
    started at the repo root.
  - Re-run `php artisan boost:update` after upgrades.
- **Next.js 16:** `create-next-app` generates `AGENTS.md` (pointing to the bundled docs in
  `node_modules/next/dist/docs/`) and a `CLAUDE.md` that imports it. Keep both in `apps/web`.

## 6. CLI tools Claude should use
`gh` (GitHub), `docker compose`, `php artisan`, `composer`, `pnpm`, `npx playwright`, `python3`,
`ruff`, `jq` (optional), `soffice` (LibreOffice, for .doc conversion), `tesseract` (P2 OCR).
