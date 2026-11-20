# START HERE — building Huruf with Claude Code

> **بالعربية باختصار:** هذا المستودع هو «نظام تشغيل» مشروع حروف. يحتوي على:
> - الوثائق: المنتج، والبنية التقنية، والتصميم.
> - الخطة: خارطة الطريق، والمهام، والسبرنتات.
> - ملفات المتابعة.
> - إعدادات Claude Code: التعليمات، والوكلاء، والمهارات، والخطافات.
>
> يقرأ Claude هذه الملفات تلقائيًا ويعمل مهمةً مهمة بالترتيب، ويوثّق تقدّمه بعد كل خطوة. اتبع
> الخطوات أدناه مرة واحدة للإعداد، ثم استخدم «الحلقة اليومية».

This file is for **you (Abdulrahman / Novixa)**. `CLAUDE.md` is for Claude.

---

## 1. What is in this repository
| Folder | Purpose |
|---|---|
| `CLAUDE.md` | Short operating instructions Claude loads every session |
| `.claude/` | Settings, permissions, hooks, 10 subagents, 12 skills, path-scoped rules |
| `docs/` | Product (PRD with FR IDs), architecture and ADRs, design, engineering, AI workflow, client, content |
| `planning/` | Roadmap with milestones, backlog (stories `HRF-NNN`), 11 sprint files with task checklists, risks |
| `tracking/` | PROGRESS dashboard, HANDOFF (latest state), SESSION-LOG, DECISIONS, CHANGELOG |
| `tools/huruf_tools/` | **Working code already built in Sprint 0:** the Arabic normalizer, the corpus audit, DOCX/DOC/TXT/PDF extraction to HBIF JSON, and 263 tests |
| `scripts/check_docs.py` | Keeps docs consistent (links, IDs, cross-references) |
| `compose.yaml`, `Makefile` | Local services and shortcuts |

## 2. One-time machine setup
Install these. Exact versions are pinned in `docs/02-architecture/tech-stack.md` (S00-T02).

1. **Git**, **GitHub CLI** (`gh auth login`), **Docker Desktop**.
2. **PHP 8.4** (8.3 is not enough: Pest 5 and current Spatie packages need 8.4) and
   **Composer**. Laravel Herd works too on macOS and Windows.
3. **Node.js 24 LTS** and **pnpm** (`corepack enable`).
4. **Python 3.12+** and **LibreOffice** (converts old `.doc` books).
5. **Claude Code** (latest). Check it with `claude --version`, then run `/doctor` once inside a
   session.

Then:
```bash
git clone <your-private-repo-url> huruf && cd huruf   # or unzip the delivered archive
cp .env.example .env                                   # local service passwords only
make tools-install                                     # pip install -e tools/huruf_tools[dev]
make tools-test                                        # should be all green
make up                                                # postgres, redis, meilisearch, mailpit, rustfs
```

## 3. Claude Code setup (once)
Start Claude in the repo root with `claude`, then:

1. **Trust the project.** Approve the project MCP servers from `.mcp.json` (playwright,
   next-devtools) and the hooks when asked. Check them with `/mcp` and `/hooks`.
2. **Recommended plugins** from the official marketplace (`/plugin` → Discover). Install them at
   project scope:
   - `commit-commands@claude-plugins-official`: commit and PR helpers.
   - `security-guidance@claude-plugins-official`: security warnings while editing.
   - `typescript-lsp@claude-plugins-official` and `pyright-lsp@claude-plugins-official`: code
     intelligence. Search Discover for a **PHP** language-server plugin too.
   - `frontend-design@claude-plugins-official`: distinctive UI work, if listed.
   - The built-in `/code-review` skill is already available; you don't need to install it.

   Shell form: `claude plugin install <name>@claude-plugins-official`. If the marketplace is
   missing, run `/plugin marketplace add anthropics/claude-plugins-official`.
3. **Laravel Boost and Next.js:** these are added in Sprint 0 (tasks S00-T05 and S00-T06). Boost
   gives Claude version-correct Laravel docs, a database schema tool, and tinker. Next.js 16 ships
   `AGENTS.md` with bundled docs and a dev-server MCP endpoint.
4. **Status line** (optional): run `/statusline` and show context usage, so you know when to
   `/clear`.

Skills that may already be in your Claude account (for example `agent-protocols`,
`backend-design`, `ui-consistency`, `laravel-best-practices`) are useful extras. The project's own
skills in `.claude/skills/` are the source of truth for how Huruf is built.

## 4. First session (≈30–45 minutes)
```text
claude
/onboard                          ← Claude reads EVERY doc and writes tracking/ONBOARDING-REPORT.md
```
Read the report, answer its questions, and fix any contradictions it found. Then:
```text
/clear
/sprint-start 00                  ← checks entry criteria and orders the tasks
/implement-task S00-T05           ← (example) scaffold the Laravel API following the plan
```

## 5. The daily loop
```text
claude                            ← the SessionStart hook prints HANDOFF + PROGRESS + open tasks
/start-session                    ← agree today's 1–3 tasks
/implement-task <TASK-ID>         ← explore → plan → tests → code → verify → review → track → commit
/clear                            ← between unrelated tasks
/end-session                      ← updates tracking, rewrites HANDOFF, commits
```
Rules of thumb that save the most time:
- **One task per session context.** Use `/clear` between tasks. The handoff files carry the memory.
- **Give Claude a way to check its work:** tests, `/verify`, and Playwright screenshots. Ask for
  evidence, not claims.
- **After two failed corrections, stop.** Run `/clear` and restate the task with what you learned.
- **Use plan mode** (Shift+Tab) for anything that touches more than two files. You can press
  Ctrl+G to edit the plan.
- **Run independent tasks in parallel** with git worktrees: `git worktree add ../huruf-<task> -b
  <task>`, then start `claude` inside that folder. Good pairs: import tools with web UI, or search
  with admin.

## 6. The sprint loop (every 2 weeks)
1. `/sprint-start NN` on day one.
2. During the sprint, run the daily loop on the sprint's tasks.
3. `/sprint-review NN` on the last day. It writes the demo script for Dr. Mohammed, carries
   unfinished work over, and updates milestones.
4. Payment milestones and client gates are listed in `planning/roadmap.md`.

## 7. Working with the client's books
- Put received files in `data/raw/<batch-id>/`. The folder is gitignored, and the hooks block edits
  to `data/raw/`.
- First batch: the 30–50 book sample. Run `python3 -m huruf_tools audit data/raw/b01-sample --out
  data/reports/b01-sample`. The report recommends scenario A, B, or C and drives the import plan
  (`docs/07-content/book-import-runbook.md`).

## 8. Safety
- **Permissions:** `.claude/settings.json` allows routine commands. It asks before
  push/merge/dependency changes and destructive DB commands, and denies reading `.env` files and
  force-pushing.
- **Hooks:**
  - block edits to secrets, client originals, and migrations already on main;
  - auto-format edited files;
  - stop Claude from finishing with code changes it has not tracked. To opt out for one session,
    start Claude with `HURUF_SKIP_TRACKING_CHECK=1`.
- **Never paste** client book text or personal data into prompts that leave your machine, beyond
  what the work needs.

## 9. Troubleshooting
| Symptom | Fix |
|---|---|
| Claude ignores a rule | CLAUDE.md is too long or the rule is vague. Prune it, or move the rule to `.claude/rules/` or a hook |
| Context feels "foggy" | `/clear` and restart from HANDOFF. Use subagents for big investigations |
| Laravel Boost MCP fails | It only runs with `APP_ENV=local` or `APP_DEBUG=true`. Check `apps/api/.env` |
| next-devtools tools empty | Start `pnpm dev` in `apps/web` first |
| Hook not firing | Check `/hooks` and `claude --debug`. Scripts must be readable by bash |
