# Git workflow

- **Branches:**
  - `main` is always green and deployable to staging.
  - Feature branches are named `<task-id>-<slug>` (for example `S03-T04-arabic-search`).
  - Parallel work uses worktrees, as `git worktree add ../huruf-S03-T04 -b S03-T04-arabic-search`.
- **Commits:** Conventional Commits with the task ID as scope:
  - `feat(S03-T04): keyword search with facets`
  - `fix(S04-T02): resume position for guests`
  - `docs(adr): ADR-0011 light stem field`
  - `chore(tracking): session 2026-11-21`
  - `test(S05-T03): duplicate receipt conflict`

  The body says what changed, why, and how it was verified.
- **Small commits:** one task is one commit, or a short series. Never mix unrelated changes.
- **PRs** (when working with GitHub, even solo):
  - open one per task or story;
  - CI must be green;
  - the code-reviewer subagent summary goes in the PR description;
  - squash-merge.

  Pushing and merging require the user's confirmation; settings put them under "ask".
- **Tags and releases:** `v0.N.0` per sprint deploy to staging; `v1.0.0` at the Phase 1 launch;
  `v2.0.0` at Phase 2 completion. The CHANGELOG section moves from Unreleased to the tag.
- **Never commit:**
  - `.env*` (except `.env.example`);
  - anything under `data/`;
  - build outputs (`vendor/`, `node_modules/`, `.next/`);
  - receipts or client documents.

  `.gitignore` enforces this, and the hooks guard secrets.
