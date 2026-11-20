# Progress

<!-- status:start -->
Current sprint: S00 (Foundation and discovery), week 1 of 20. Calendar dates are set at kickoff (M-01).
Health: engineering green; waiting for the client on M-01 (agreement and first payment) and M-02 (sample).
Done: S00-T01, S00-T02, S00-T03, S00-T04 (4 of 9 tasks).
Next: S00-T05 scaffold apps/api, then S00-T06 scaffold apps/web (on the developer machine).
Blocked: S00-T07 (kickoff questions) waits for M-01; S00-T08 (sample audit) waits for M-02.
<!-- status:end -->

## Sprints
| Sprint | Weeks | Dates | Status | Tasks done | Estimate (h) | Actual (h) | Notes |
|---|---|---|---|---|---|---|---|
| S00 | W1 | at kickoff | in progress | 4/9 | 36 | — | Tooling built before kickoff |
| S01 | W2–3 | | planned | 0/7 | 53 | | M1 at the end |
| S02 | W4–5 | | planned | 0/10 | 60 | | Pilot 300 books |
| S03 | W6–7 | | planned | 0/10 | 61 | | Staging live |
| S04 | W8–9 | | planned | 0/11 | 67 | | |
| S05 | W10–11 | | planned | 0/13 | 71 | | Feature-complete P1 |
| S06 | W12 | | planned | 0/5 | 31 | | M3 Phase 1 launch |
| S07 | W13–14 | | planned | 0/7 | 51 | | |
| S08 | W15–16 | | planned | 0/7 | 40 | | |
| S09 | W17–18 | | planned | 0/10 | 39 | | M4 |
| S10 | W19–20 | | planned | 0/5 | 31 | | M5 final delivery |

## Milestones
| Milestone | Target | Status | Evidence |
|---|---|---|---|
| M0 Kickoff | W1 | waiting for the agreement and first payment (M-01) | |
| M1 Design and architecture approved | end of W3 | not started | |
| M2 Pilot (internal) | end of W5 | not started | |
| M3 Phase 1 launch | end of W12 | not started | |
| M4 Phase 2 feature-complete on staging | end of W18 | not started | |
| M5 Final delivery | end of W20 | not started | |

## Content migration
| Batch | Files received | Audited | Extracted (ok / review / failed) | Ingested | Published | Notes |
|---|---|---|---|---|---|---|
| b01-sample | — | — | — | — | — | waiting for M-02 |

## Quality gates
| Gate | Latest result | Date |
|---|---|---|
| Python tools tests (`make tools-test`) | 263 passed | 2026-11-20 |
| Python lint (`make tools-lint`) | clean | 2026-11-20 |
| Docs integrity (`make check-docs`) | 0 errors | 2026-11-20 |
| API tests | not scaffolded yet (S00-T05) | |
| Web tests | not scaffolded yet (S00-T06) | |
| Search evaluation | from S03 | |
| E2E journeys | from S03 (J1–J8 gate at S06) | |
