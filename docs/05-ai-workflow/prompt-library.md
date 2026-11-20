# Prompt library

Copy and adapt these. Each prompt names the outcome, the sources, the constraints, and the check.

## Onboarding and planning
**Deep onboarding (first session):**
```
/onboard
```

**Refine a vague task before implementing:**
```
Read planning/sprints/sprint-04.md task S04-T03 and the FRs it cites. Interview me with
AskUserQuestion about the hard parts (edge cases, UX, data, tradeoffs) — skip obvious questions.
Then rewrite the task block with a precise plan and testable acceptance criteria. Don't write code.
```

**Architecture check:**
```
Use the architect subagent to check this plan against docs/02-architecture (data-model,
api-contract, access-and-commerce). Report conflicts, missing indexes/constraints, and whether an
ADR is needed. Plan: <paste>
```

## Implementation
**Standard task:**
```
/implement-task S03-T04
```

**Backend endpoint with a pattern to follow:**
```
Implement GET /api/v1/works/{slug}/pages/{seq} per docs/02-architecture/api-contract.md. Follow the
controller/request/resource pattern in app/Http/Controllers/Api/V1/WorkController.php. Access
must go through AccessResolver (see skill access-policy). Write Pest tests first covering 200,
402 with preview+offers, 403 metadata_only, 404, and guest vs subscriber. Run them, then /verify.
```

**UI page with a visual check:**
```
Build the work page (/works/[slug]) per docs/03-design/design-system.md §5 "Work". Server
component data via lib/api/server.ts with tag work:<slug>. All strings from messages/ar.json.
After building, use the Playwright MCP to screenshot at 390px and 1280px, compare with the
template notes, list differences and fix them. Then pnpm lint && pnpm typecheck && pnpm test.
```

**Normalizer change (spec first):**
```
Add support for <case>. Steps: 1) add golden cases to
tools/huruf_tools/fixtures/arabic-normalization.golden.json with expected outputs and notes;
2) update arabic.py and the PHP port; 3) bump NORMALIZER_VERSION in both; 4) run pytest -k arabic
and the Pest parity test; 5) record D-NNN in tracking/DECISIONS.md and note re-index needed.
```

## Data import
**Sample audit:**
```
Use the import-engineer subagent: run
python3 -m huruf_tools audit data/raw/b01-sample --out data/reports/b01-sample, read the report and
summarize format mix, extractable vs scanned, Arabic ratio, duplicates, page-marker style, and the
recommended scenario. No book text in the summary. Then propose extractor improvements with
synthetic test fixtures.
```

**Fix an extraction issue:**
```
Files <ids> in data/reports/b02/extract-report.json fail with "<reason>". Reproduce with a
synthetic fixture in tools/huruf_tools/tests/fixtures (no client text), write a failing test,
fix the extractor, re-run only those files, and report before/after counts.
```

## Review and verification
**Adversarial review against the plan:**
```
Use the code-reviewer subagent to review the current diff against task S05-T02's plan and
acceptance criteria. Report only gaps affecting correctness, requirements, security or tests.
```

**Payment safety pass:**
```
Use the security-reviewer subagent on the diff touching app/Domain/Commerce and
app/Http/Controllers/Webhooks. Focus: amount/currency checks, idempotency, webhook verification,
transactions, receipt privacy, audit logging.
```

**Prove a journey:**
```
Use the qa-engineer subagent to verify journey J4 (buy by bank transfer) end to end on the local
stack with seeded data. Produce the criterion→check→result table and add missing e2e assertions.
```

## Debugging
```
The search endpoint returns 0 hits for «الزكاة» but the book contains «الزكاة» on p.12.
Hypothesis order: query normalization, index settings, document normalization, filters. Write a
failing Pest test reproducing it with a 1-page fixture, find the root cause, fix, run search:eval.
```

## Sessions
```
/start-session
/end-session
/sprint-start 05
/sprint-review 05
/new-adr "Light Arabic stem field for pages index"
```
