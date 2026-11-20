# Claude operating manual: how Huruf is built with Claude Code

This is the method. CLAUDE.md is the short version. The sources are listed in
`research-notes.md`.

## 1. The core constraint
Claude's context window fills fast, and quality drops as it fills. Everything below exists to keep
each session focused:
- small tasks;
- docs read on demand;
- subagents for exploration and review;
- `/clear` between tasks;
- state kept on disk (tracking files), not in the conversation.

## 2. Where knowledge lives
| Kind of knowledge | Lives in | Loaded |
|---|---|---|
| Always-true project rules | `CLAUDE.md` (kept under 200 lines) | Every session |
| Area conventions | `.claude/rules/*.md` with `paths:` | When matching files are read |
| Procedures and domain playbooks | `.claude/skills/*/SKILL.md` | On demand (`/name`, or auto by description) |
| Specialist roles | `.claude/agents/*.md` | When delegated |
| Deterministic guarantees | `.claude/hooks/*` via `settings.json` | Always (cannot be ignored) |
| Product, architecture, and design truth | `docs/**` | Read when the task needs it |
| Plan | `planning/**` (roadmap, backlog, sprints) | Current sprint, via the hook |
| Live state | `tracking/**` (HANDOFF, PROGRESS) | Every session, via the SessionStart hook |
| Personal machine notes | `CLAUDE.local.md` (gitignored), auto memory | Every session (local only) |

If Claude keeps ignoring a rule, it is too long, vague, or conflicting. Shorten it, move it to a
path rule, or enforce it with a hook.

## 3. Session protocol
1. **Start.** The SessionStart hook prints HANDOFF, PROGRESS status, open tasks, and git state.
   `/start-session` agrees on today's goal.
2. **One task per context.** Use `/implement-task <ID>`. Run `/clear` before starting an unrelated
   task.
3. **End.** `/end-session` updates tracking, rewrites HANDOFF, and commits. The Stop hook blocks
   ending with untracked code changes.
4. **Resume.** `claude --continue` (same session) or a fresh `claude` (the new session reads
   HANDOFF). Prefer fresh sessions; the files carry the memory.

## 4. The task loop (`/implement-task`)
| Phase | Mode | Output | Notes |
|---|---|---|---|
| Explore | Plan mode | Understanding, files involved | Delegate wide reads to an Explore subagent |
| Plan | Plan mode | A plan written into the sprint file under the task | Ask `architect` when schema, API, or infra change; Ctrl+G to edit the plan |
| Test first | Normal | Failing tests that encode the AC | Show the failure |
| Implement | Normal | The smallest passing change; docs updated | Large self-contained chunks go to implementer subagents |
| Verify | Normal | `/verify` evidence | Tests, lint, types, docs check; screenshots for UI |
| Review | Subagents (fresh context) | code-reviewer plus a domain reviewer | Fix BLOCKER and MAJOR; ignore speculative nits |
| Track | Normal | Sprint `[x]` with evidence, PROGRESS, CHANGELOG, DECISIONS | `docs-keeper` can do it |
| Commit | Normal | Conventional Commit with the task ID | No push without the user |

Skip plan mode only when the diff can be described in one sentence.

## 5. Prompting rules that work
- **Name the outcome, the files, the constraints, and the check:** "Implement X in Y following
  pattern Z; done when tests A and B pass and `/verify` is green."
- **Point to sources:** a doc section, an existing pattern file, or git history ("look at
  `WorkResource` and follow it").
- **Describe symptoms with evidence:** paste the error and say what "fixed" looks like.
- **Ask for evidence, not assurances:** test output, command output, screenshots.
- **For big features, interview first:** "Interview me with AskUserQuestion about the hard parts,
  then write the spec into the sprint task", then start a fresh session to implement.

## 6. Subagents: when to delegate
| Situation | Subagent |
|---|---|
| A design question; schema, API, or infra change; an ADR | `architect` (opus) |
| A large backend chunk with a clear plan | `backend-laravel` |
| Pages and components with a clear plan | `frontend-nextjs` |
| Normalization, index settings, relevance | `search-engineer` |
| Sample audit, extractor fixes, batch ingest | `import-engineer` |
| Before every commit (diff vs AC) | `code-reviewer` |
| Auth, access, payments, uploads, webhooks, AI, personal data | `security-reviewer` |
| UI and copy changes | `arabic-ux-reviewer` |
| Proving AC end to end; sprint review | `qa-engineer` |
| Tracking upkeep | `docs-keeper` |

The reviewer is never the writer: a fresh context judges the diff on its own terms. Tell reviewers
to report only correctness and requirement gaps, to avoid over-engineering.

## 7. Parallel work
- Independent tasks (for example S02 import tools and S02 Filament resources) run in **separate
  git worktrees**, each with its own `claude` session. Merge through PRs.
- Within one session, fan out read-only investigations to subagents (they run in the background
  by default).
- Never run two sessions on the same files or the same DB migration at once.

## 8. Context hygiene
- `/clear` between tasks.
- After two failed corrections, `/clear` and re-prompt with what you learned.
- `/compact Focus on <task>` when deep in one task. CLAUDE.md says what to preserve.
- Use `/btw` for side questions that shouldn't enter the history.
- Use a status line that shows context usage.

## 9. Safety and permissions
- `.claude/settings.json`:
  - **allows** routine commands;
  - **asks** before pushing, merging, adding or removing dependencies, and destructive DB
    commands;
  - **denies** reading `.env` files, force-pushing, `reset --hard`, and wiping the DB.
- Hooks block edits to secrets, `data/raw`, and migrations already on `main`. They auto-format
  edited files and enforce tracking.
- Auto mode is fine for routine work. Switch to manual approval for migrations against shared or
  staging DBs and for anything touching production.
- Client confidentiality: book text never goes into commits, docs, PRs, or prompts beyond what the
  task strictly needs.

## 10. Quality gates by moment
| Moment | Gate |
|---|---|
| Every edit | Formatter hook |
| Before commit | `/verify` plus code-reviewer (plus a domain reviewer) |
| End of session | `/end-session` (tracking plus HANDOFF), Stop hook |
| End of sprint | `/sprint-review`: QA evidence audit, full suites, demo script, retro |
| Before a launch | E2E J1–J8 (J9–J12 for P2), Lighthouse, k6, ZAP, security review, restore drill, client UAT |

## 11. Improving the system
At each sprint retro, turn repeated corrections into:
1. a line in CLAUDE.md (only if it is universal);
2. a path rule;
3. a skill;
4. a hook, if it must never be missed.

Prune CLAUDE.md when it grows; run `/doctor` for suggested cuts. Keep the prompt library current.
