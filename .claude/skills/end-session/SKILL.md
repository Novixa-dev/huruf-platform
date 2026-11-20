---
name: end-session
description: Close a Claude Code working session on Huruf — update sprint checkboxes, PROGRESS, CHANGELOG, DECISIONS, rewrite HANDOFF, append SESSION-LOG, run the docs check and commit tracking. Use as /end-session at the end of every session.
disable-model-invocation: true
---

# End the session cleanly

Recent commits this session:
!`git log --oneline -n 15 2>/dev/null || true`
Uncommitted:
!`git status --porcelain | head -n 40 2>/dev/null || true`

1. List what was completed (task IDs plus commit hashes), what is in progress, and what is blocked.
2. Delegate to the `docs-keeper` subagent with that list, the decisions taken, and the exact next
   step. It updates:
   - the sprint file;
   - `tracking/PROGRESS.md`, `CHANGELOG.md`, and `DECISIONS.md`;
   - `HANDOFF.md` (rewritten, at most 60 lines);
   - `SESSION-LOG.md` (appended).
3. Run `python3 scripts/check_docs.py` and fix any problems.
4. If code is uncommitted and the work is in a good state, commit it, then commit the tracking
   update as `chore(tracking): session <YYYY-MM-DD>`. If the code is mid-change, commit nothing but
   make HANDOFF explain exactly where it stopped.
5. Print the new HANDOFF "Next actions" section to the user and suggest the first command for the
   next session.
