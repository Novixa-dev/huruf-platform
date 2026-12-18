# Progress

<!-- status:start -->
Current sprint: S00 (Foundation, SOW v3.0 alignment & discovery), week 1 of 20.
Health: engineering green; SOW v3.0 (`NVX-HRF-2026-SOW-03`), `huruf_tools` 0.2.0 (Shamela + multi-volume HBIF), and official Huruf green palette integrated; waiting on client M-01 (countersigned agreement & 1st payment) and M-02 (`b01-sample`).
Done: S00-T01, S00-T02, S00-T03, S00-T04, S00-T05, S00-T07 (6 of 9 tasks).
In progress: S00-T06 (CI green and live on staging; only the Next DevTools MCP check is left).
Staging: live at `https://huruf-platform.novixa.dev` since 2026-12-18, serving the library interface (`frontend/`, `sha-5863434`); lean limits for the shared server.
Next: S00-T09.
Blocked: S00-T08 (sample audit of `b01-sample`) waits for M-02.
<!-- status:end -->

## Sprints
| Sprint | Weeks | Dates | Status | Tasks done | Estimate (h) | Actual (h) | Notes |
|---|---|---|---|---|---|---|---|
| S00 | W1 | `1–7 Dec 2026` (target) | in progress | 5/9 | 38 | — | SOW v3.0 docs & `huruf_tools` 0.2.0 ready |
| S01 | W2–3 | `8–21 Dec 2026` | planned | 0/7 | 54 | | M1 at the end |
| S02 | W4–5 | `22 Dec – 4 Jan` | planned | 0/11 | 70 | | Pilot 300 books (Shamela + PDF/Word) |
| S03 | W6–7 | `5–18 Jan 2027` | planned | 0/11 | 67 | | Staging live |
| S04 | W8–9 | `19 Jan – 1 Feb` | planned | 0/13 | 78 | | |
| S05 | W10–11 | `2–15 Feb 2027` | planned | 0/17 | 88 | | Feature-complete P1 |
| S06 | W12 | `16–22 Feb 2027` | planned | 0/5 | 31 | | M3 Phase 1 launch |
| S07 | W13–14 | `23 Feb – 8 Mar` | planned | 0/7 | 50 | | Ask Huruf + cross-lingual + Sandbox card |
| S08 | W15–16 | `9–22 Mar 2027` | planned | 0/5 | 30 | | English UI + `/portal` |
| S09 | W17–18 | `23 Mar – 5 Apr` | planned | 0/5 | 25 | | M4 Map, Timeline, Dictionary, Push/WhatsApp |
| S10 | W19–20 | `6–19 Apr 2027` | planned | 0/6 | 38 | | M5 PWA + Tauri Desktop + Android + Stores |

## Milestones
| Milestone | Target | Status | Evidence |
|---|---|---|---|
| M0 Kickoff & sample audit | W1 | waiting for M-01 & M-02 | Novixa signed agreement `2026-11-27`; S00-T07 done |
| M1 Design and architecture approved | end of W3 | not started | |
| M2 Pilot (internal) | end of W5 | not started | |
| M3 Phase 1 launch | end of W12 | not started | |
| M4 Phase 2 feature-complete on staging | end of W18 | not started | |
| M5 Final delivery | end of W20 | not started | |

## Content migration
| Batch | Files received | Audited | Extracted (ok / review / failed) | Ingested | Published | Notes |
|---|---|---|---|---|---|---|
| b01-sample | — | — | — | — | — | waiting for M-02 (Shamela, PDF, Word sample) |

## Quality gates
| Gate | Latest result | Date |
|---|---|---|
| Python tools tests (`pytest tools/huruf_tools -q`) | 265 passed, 1 skipped (LibreOffice not installed on Windows) | 2026-12-15 |
| Python lint & format (`ruff check`, `ruff format --check`) | clean | 2026-12-15 |
| Docs integrity (`scripts/check_docs.py`) | 0 errors (98 files; 14 ADR, 26 D, 127 FR, 83 HRF, 15 M, 17 Q, 16 R, 96 TASK) | 2026-12-15 |
| API tests | not scaffolded yet (S00-T05) | |
| Web tests | not scaffolded yet (S00-T06) | |
| Search evaluation | from S03 | |
| E2E journeys | from S03 (J1–J8 gate at S06) | |
