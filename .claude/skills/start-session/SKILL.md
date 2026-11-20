---
name: start-session
description: Re-orient at the start of a Huruf working session — confirm state from HANDOFF/PROGRESS, check the environment is healthy, and agree the session goal and first task. Use as /start-session (the SessionStart hook already printed the state).
disable-model-invocation: true
---

# Start a working session

1. Summarize in 5 lines from the hook output above:
   - the current sprint and milestone;
   - what was done last;
   - the next actions;
   - blockers;
   - uncommitted changes.

   If the hook output is missing, read `tracking/HANDOFF.md` and `tracking/PROGRESS.md`.
2. **Environment check.** Run each only if the thing exists:
   - `docker compose ps`
   - `cd apps/api && php artisan about --only=environment`
   - `cd apps/web && pnpm -v`
   - `python3 -m huruf_tools --version`

   Report anything down.
3. If there are uncommitted changes from a previous session, find out what they are (`git diff
   --stat`) and propose whether to finish, commit, or stash them.
4. Propose the session goal: 1–3 tasks from HANDOFF Next actions, sized to the time the user has.
   Ask the user to confirm or change it.
5. When confirmed, start the first one with `/implement-task <ID>`.
