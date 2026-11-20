---
name: sprint-review
description: Close a Huruf sprint — verify every task's evidence, run full test suites, prepare the client demo script, write the review and retro, update roadmap/PROGRESS and carry over unfinished work. Use as /sprint-review 04.
argument-hint: "[sprint number, two digits]"
disable-model-invocation: true
---

# Review sprint $ARGUMENTS

1. **Evidence audit:** for every task in `planning/sprints/sprint-$ARGUMENTS.md`, check that `[x]`
   tasks have evidence that holds up (the commit exists, the tests exist and pass). Use the
   `qa-engineer` subagent to verify the sprint goal end to end against acceptance criteria.
2. **Full gates:** run `/verify` on all areas (api, web, tools, docs).
3. **Demo script:** write a numbered, Arabic-friendly demo script (what to click, what to show)
   into the sprint file's "Review" section, ready for the client meeting.
4. **Exit criteria:** confirm each item. Unmet items are either carried over (moved to the next
   sprint file with a note) or turned into risks in `planning/risk-register.md`.
5. **Retro:** three bullets each for went well, to improve, and actions. Put actions into the next
   sprint's tasks or into CLAUDE.md/rules if they are about how Claude works (keep CLAUDE.md under
   200 lines).
6. **Tracking:**
   - In `tracking/PROGRESS.md`, mark the sprint row done (with velocity: estimated vs actual
     hours) and update milestones.
   - Add a release section to `tracking/CHANGELOG.md` if something was deployed.
   - Update `tracking/HANDOFF.md`.
7. Report to the user:
   - the sprint outcome;
   - the demo script location;
   - carry-overs;
   - client actions needed;
   - whether a payment milestone was reached (see `planning/roadmap.md`).
