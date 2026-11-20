---
name: implement-task
description: Run the full Huruf delivery loop for one sprint task — explore, plan, test-first implementation, verification, fresh-context review, tracking and commit. Use as /implement-task S03-T04.
argument-hint: "[TASK-ID e.g. S03-T04]"
disable-model-invocation: true
---

# Implement task $ARGUMENTS

Follow these phases in order. Do not skip any. Keep the user informed with one line per phase.

## 1. Locate and understand (read-only)
- Find the task block: `grep -n "$ARGUMENTS" planning/sprints/*.md`. Read the whole block: goal,
  story IDs, plan, acceptance criteria, dependencies.
- If a dependency is not `[x]`, stop and report it.
- Open the FRs and stories it cites (`docs/01-product/prd.md`, `planning/backlog.md`), and only the
  architecture or design docs the doc map in CLAUDE.md points to for this area.
- Inspect the existing code it touches. If that means reading many files, delegate to an Explore
  subagent and ask for a summary.
- Mark the task `[~]` in the sprint file.

## 2. Plan (use plan mode for anything touching more than 2 files)
Write a short plan under the task's `Plan:` line in the sprint file:
- files to add or change;
- schema and API changes;
- tests to write;
- risks;
- the verification commands.

If the plan changes a table, endpoint, index, external service, or cross-app contract, ask the
`architect` subagent to check it first. If the plan is significant, run `/new-adr`.

## 3. Tests first
Write the failing tests that encode the acceptance criteria. Run them and show that they fail for
the right reason.

## 4. Implement
- Make the smallest change that passes the tests, following `.claude/rules/*`.
- Delegate to `backend-laravel`, `frontend-nextjs`, `search-engineer`, or `import-engineer` when the
  work is large and self-contained.
- Update the docs affected (data model, API contract, design) in the same change.

## 5. Verify
Run `/verify`. Paste the evidence: commands and the summary of their results. For UI work, add
screenshots at 390px and 1280px with the Playwright MCP.

## 6. Review in fresh contexts
- Always: the `code-reviewer` subagent against the task's acceptance criteria.
- Also, depending on what the task touched:
  - auth, access, payments, uploads, webhooks, AI, or personal data → `security-reviewer`;
  - UI or copy → `arabic-ux-reviewer`;
  - a user journey → `qa-engineer`.

Fix BLOCKER and MAJOR findings and re-run `/verify`. Note any MINOR findings you deliberately did
not address.

## 7. Track
- Tick the task `[x]` and add evidence (tests and commit) on its `Result:` line.
- Update the `tracking/PROGRESS.md` sprint row and status block.
- Add user-visible changes to `tracking/CHANGELOG.md` under Unreleased.
- Add any decision to `tracking/DECISIONS.md`.
- Run `python3 scripts/check_docs.py`.

## 8. Commit
Use Conventional Commits with the task ID in the scope, e.g. `feat(S03-T04): arabic keyword search
with facets`. The body says what, why, and how it was verified. One task per commit (or a small
series). Do not push unless the user asks.
