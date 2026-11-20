# Session log

Append-only. One dated entry per working session (5–10 lines): what changed, evidence, next.

## 2026-11-20 · Setup session (Claude, claude.ai workspace)
- Researched Claude Code best practices (memory, rules, skills, subagents, hooks, permissions,
  plugins) and framework agent tooling (Laravel Boost, Next.js MCP); notes in
  `docs/05-ai-workflow/research-notes.md`.
- Built the Claude Code layer: CLAUDE.md, 6 path rules, 10 agents, 12 skills, 4 hooks,
  settings and MCP config (S00-T01).
- Wrote docs 01–07, the roadmap, the backlog (HRF-001…194), 11 sprint files, the risk register
  and the tracking files.
- Pinned versions from Packagist, npm and Docker Hub (S00-T02): PHP 8.4 required, RustFS
  replaces MinIO, TypeScript 7 deferred (D-008, D-010).
- Built `huruf_tools` 0.1.0 (S00-T03): 263 tests passing, ruff clean; measured MuPDF's
  right-to-left behavior on real generated PDFs and handled it (D-009).
- Added compose services, Makefile and CI (S00-T04). `make check-docs`: 0 errors.
- Commits: 81102a2 (bootstrap) and the tracking commit that follows it.
- Next: `/onboard` on the developer machine, then S00-T05 and S00-T06.
