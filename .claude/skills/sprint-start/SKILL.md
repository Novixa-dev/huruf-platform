---
name: sprint-start
description: Open a Huruf sprint — check entry criteria and dependencies, confirm task plans and acceptance criteria are concrete, order the tasks, and set PROGRESS to the new sprint. Use as /sprint-start 04.
argument-hint: "[sprint number, two digits]"
disable-model-invocation: true
---

# Start sprint $ARGUMENTS

1. Read `planning/sprints/sprint-$ARGUMENTS.md` completely, and the previous sprint's "Review"
   section.
2. **Entry criteria:** confirm each item in the sprint's "Entry criteria" list. Report any that
   fail and propose how to handle them (descope, swap, or wait for the client).
3. **Task quality:** every task needs a goal, story IDs, acceptance criteria (testable), and
   dependencies. Fix vague tasks in the file now, and ask the user only when scope is genuinely
   unclear.
4. **Order:** sort tasks by dependency and risk (riskiest first), and mark tasks that can run in
   parallel worktrees.
5. **Capacity:** sum the estimates and compare with capacity (about 35 focused hours per week).
   If over, propose what to move to the next sprint.
6. **Update tracking:**
   - In `tracking/PROGRESS.md`, set `Current sprint: S$ARGUMENTS` in the status block and set the
     sprint row to "in progress".
   - In `tracking/HANDOFF.md`, list the first 3 tasks as Next actions.
7. Show the user the ordered task list, risks, and anything that needs the client this sprint.
