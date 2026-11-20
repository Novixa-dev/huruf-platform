# Roadmap

- **Timeline:** relative weeks. W1 starts when M-01 lands (agreement signed and first payment).
  Calendar dates are filled in at kickoff in `tracking/PROGRESS.md`.
- **Sprints:** 2 weeks each, except S00 and S06, which are 1 week.
- **Capacity assumption:** one senior developer with Claude Code, about 35 focused hours per week.

## Phases and sprints
| Sprint | Weeks | Theme | Main stories | Milestone |
|---|---|---|---|---|
| S00 | W1 | Foundation and discovery | HRF-001…006 | **M0 Kickoff** |
| S01 | W2–3 | Design system, core platform, auth, catalog schema | HRF-010, 011, 020, 021, 030, 031 | **M1 Design and architecture approved** |
| S02 | W4–5 | Catalog admin, rights, editorial workflow, import v1, pilot batch | HRF-032, 033, 035, 040, 050–053 | M2 Pilot (internal) |
| S03 | W6–7 | Public site, keyword search, SEO, staging | HRF-007, 060–064, 070, 071, 073 | Staging live (client preview) |
| S04 | W8–9 | Reader, access policies, semantic search, AI gateway, bulk import 1 | HRF-054, 072, 074, 080–082, 090, 100, 101, 140 | — |
| S05 | W10–11 | Commerce (transfer), CMS, engagement, reports, bulk import 2 | HRF-022, 034, 036, 055, 075, 083, 110–113, 141, 170 | Feature-complete P1 |
| S06 | W12 | Hardening, UAT, training 1–3, **Phase 1 launch** | HRF-121 (part), 190, 191, 193 | **M3 Phase 1 launch** |
| S07 | W13–14 | Ask Huruf, summaries, Moyasar cards, OCR tooling, P1 feedback | HRF-056, 120, 121, 142, 143, 194 | — |
| S08 | W15–16 | English, portal, revenue ledger, institutional access | HRF-102, 130–132, 144, 150 | — |
| S09 | W17–18 | Map, timeline, people dictionary, research tools, reviews, read-aloud | HRF-076, 084, 091–093, 160–162, 171 | **M4 Phase 2 feature-complete on staging** |
| S10 | W19–20 | PWA and apps, final QA, training 4–6, handover | HRF-180, 181, 192 | **M5 Final delivery** |

## Milestones, client gates and payments (Integrated path)
| Milestone | Definition of reached | Client action | Payment |
|---|---|---|---|
| M0 Kickoff | Agreement signed; sample received or scheduled | Sign; send sample (M-02) and Saudi CR details (M-06) | 1st (15%): required to start |
| M1 Design and architecture approved | Coded prototypes of home, listing, work, reader, checkout approved; data model frozen for P1 | Approve within 3 working days | 2nd (20%), or flexible installments |
| M3 Phase 1 launch | Production live with imported books, transfer payments, and accounts; J1–J8 pass; training 1–3 done | UAT sign-off | 3rd (30%), or flexible installments |
| M5 Final delivery | P2 features live; apps built; J9–J12 pass; training 4–6; handover docs | Final acceptance | 4th (35%), or flexible installments |

After M5: 6-month warranty and 3 months of free maintenance (support plan options follow).

## Content migration track (parallel)
| Week | Activity |
|---|---|
| W1 | b01 sample audit leads to the scenario decision (A/B/C) |
| W4–5 | Tooling tuned; b02 pilot (300) ingested and QA'd |
| W7–W11 | Remaining batches of about 500; QA samples; client rights confirmations |
| W11 | Final reconciliation: delivered vs. received; the exceptions list sent to the client |

## Contract-path variants
- **Launch path:** S00–S06, plus card payments (HRF-120/121) after merchant approval. S07–S10
  stories are deferred.
- **Start path:** S00–S06 with these removed or reduced:
  - semantic search, AI, and coupons are out;
  - access modes are limited to public, registered, purchase, and metadata_only.

  The backlog `Path` column defines it.
- **Deferred features** can be scheduled later as standalone sprints. The architecture keeps them
  additive.

## Estimates
- Story estimates are AI-assisted engineering hours: about 540 hours across all sprints.
- Project management, meetings, and client communication add about 10%, and contingency adds
  about 10%. The total lands near 650–680 hours, which fits 20 weeks of one developer.
- Velocity is tracked per sprint in `tracking/PROGRESS.md` to re-forecast the timeline.
