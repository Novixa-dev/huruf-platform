# Definition of Done

## A task is done when all of these hold
- [ ] Every acceptance criterion in the sprint task is met, and each is proven by an automated
      test or a recorded check.
- [ ] `/verify` passes for the touched areas, and its output is pasted (summary) in the task's
      Result line.
- [ ] The `code-reviewer` subagent verdict is APPROVE, or its BLOCKER and MAJOR findings are
      fixed.
- [ ] `security-reviewer` passed if the task touched auth, access, payments, uploads, webhooks,
      AI, or personal data.
- [ ] `arabic-ux-reviewer` passed if the task touched UI or copy, with screenshots at 390 and 1280
      px.
- [ ] Docs updated in the same commit where behavior, schema, API, or architecture changed.
      ADR written if the decision is significant.
- [ ] Tracking updated: task `[x]` with evidence, the PROGRESS row, CHANGELOG (user-visible
      changes), and DECISIONS when there was a decision.
- [ ] Committed with a Conventional Commit that includes the task ID. No secrets, no client data,
      no debug leftovers.

## A story (HRF-NNN) is done when
- All its tasks are done, and it works end to end on local (and on staging once staging exists).
- The PRD FRs it covers meet their AC column.

## A sprint is done when
- Its exit criteria are met or explicitly carried over (`/sprint-review`).
- A demo script is written and the client demo is held (or scheduled).
- No P1 bug older than 3 days is open.

## A phase (release) is done when
- Journeys pass e2e, performance budgets pass, the security checklist passes, and the backup
  restore drill passes.
- The client has accepted it in writing (WhatsApp or email is enough), matching the payment
  milestone in `planning/roadmap.md`.
