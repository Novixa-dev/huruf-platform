# Research notes: building large projects with Claude Code

Collected on 2026-11-20 to design this repository's workflow. Re-verify before relying on details;
Claude Code changes frequently.

## Key findings applied here
| Finding | Applied as |
|---|---|
| The context window is the main constraint, and performance degrades as it fills. | `/clear` per task, subagents for exploration, state on disk, short CLAUDE.md |
| Give Claude a check it can run (tests, build, screenshots); ask for evidence. | `/verify` skill, the evidence rule in the DoD, Playwright MCP screenshots |
| Explore, then plan, then code, then commit; plan mode for multi-file changes; skip planning for one-sentence diffs. | The `/implement-task` loop |
| CLAUDE.md is loaded every session; keep it short and specific (under about 200 lines); include commands, non-default style, gotchas; exclude anything inferable from code. | CLAUDE.md (about 110 lines) plus the doc map |
| `@imports` organize but do not save context (imported files load at launch). | No big imports in CLAUDE.md; docs read on demand |
| `.claude/rules/*.md` with `paths:` frontmatter load only when matching files are read. | 6 rules files |
| Subdirectory CLAUDE.md files load on demand; the project-root CLAUDE.md survives compaction; nested ones are re-loaded when their files are read again. | Laravel Boost's `apps/api/CLAUDE.md` and Next's `apps/web/CLAUDE.md` stay nested |
| Skills: `.claude/skills/<name>/SKILL.md`; commands merged into skills; frontmatter `disable-model-invocation`, `allowed-tools`, `context: fork`, `paths`, `argument-hint`; `$ARGUMENTS`; `` !`cmd` `` injection; keep SKILL.md under 500 lines. | 12 skills |
| A skill named `verify` is run before each commit per Claude Code's commit instructions. | `.claude/skills/verify` |
| Subagents: `.claude/agents/*.md` with `name`, `description`, `tools`/`disallowedTools`, `model`, `effort`, `memory`, `isolation: worktree`, and more. They run in separate contexts, and fresh-context reviewers avoid self-grading bias. | 10 agents; reviewers are separate from implementers |
| Hooks are deterministic, unlike CLAUDE.md. SessionStart stdout is added to context. PreToolUse exit 2 blocks the call. A Stop hook can block stopping (exit 2); check `stop_hook_active` to avoid loops. `$CLAUDE_PROJECT_DIR` is exported to hook processes. | 4 hooks |
| Permission rules: `Bash(npm run test *)` wildcards; deny beats ask beats allow; `Read(./.env)` deny patterns. | `.claude/settings.json` |
| Writer/Reviewer pattern and adversarial review in a fresh subagent; tell reviewers to flag only correctness and requirement gaps. | code-reviewer instructions |
| After two failed corrections, `/clear` and re-prompt. | CLAUDE.md and the operating manual |
| Let Claude interview you (AskUserQuestion) for big features, then implement in a fresh session. | Prompt library |
| Laravel Boost provides AI guidelines, agent skills, and an MCP server (docs search, schema, tinker). It writes its guidelines inside a block in CLAUDE.md or AGENTS.md and only runs locally or in debug. | S00-T05, tooling-setup §5 |
| Next.js 16 ships bundled version-matched docs plus AGENTS.md (with CLAUDE.md importing it), and next-devtools-mcp connects to the dev server's `/_next/mcp`. | S00-T06, `.mcp.json` |
| The official plugin marketplace `claude-plugins-official` is available by default; install with `/plugin install <name>@claude-plugins-official`. | START-HERE §3 |

## Domain research used in the architecture
- Meilisearch supports Arabic in its Charabia tokenizer (article segmentation, decomposition,
  digit conversion, nonspacing-mark removal). It offers hybrid search with configurable embedders,
  localized attributes, index swaps, and (in 2026) a native MCP endpoint. → ADR-0005
- Moyasar requires a valid Saudi commercial registration (or a freelance license) and a linked
  Saudi bank account. It supports mada, Visa, MasterCard, Apple Pay, and STC Pay, has webhooks,
  and recommends server-side verification of payment status, amount, and currency. → ADR-0008
- Cloudflare R2: about $0.015 per GB-month, free egress, and a 10 GB free tier (2026 pricing
  pages). → ADR-0009
- Laravel 13 and Filament 5 (Livewire 4) are current; Filament 5 had no new features over v4
  besides Livewire 4 support at release. → ADR-0002

## Sources
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices.md)
- [How Claude remembers your project (CLAUDE.md, rules, imports)](https://code.claude.com/docs/en/memory)
- [Skills](https://code.claude.com/docs/en/skills.md)
- [Subagents](https://code.claude.com/docs/en/sub-agents.md)
- [Hooks](https://code.claude.com/docs/en/Hooks)
- [Permissions](https://code.claude.com/docs/en/permissions)
- [Plugins: discover and install](https://code.claude.com/docs/en/discover-plugins)
- [Laravel Boost](https://laravel.com/docs/boost)
- [Next.js MCP guide](https://nextjs.org/docs/app/guides/mcp) · [Next.js 16.2 AI improvements](https://nextjs.org/blog/next-16-2-ai)
- [Meilisearch language support](https://meilisearch.com/docs/resources/help/language)
- [Moyasar FAQ](https://www.moyasar.com/en/resources/faqs) · [Moyasar docs](https://docs.moyasar.com/)
- [Cloudflare R2 pricing summary (Upstash)](https://upstash.com/kb/cloudflare-r2-pricing-in-2026-storage-operations-and-real-monthly-bills)
