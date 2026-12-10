# Roadmap

- **Authoritative baseline:** Final Scope v3.0 (`NVX-HRF-2026-SOW-03` §6) and Project Management
  Plan (`NVX-HRF-2026-PMP-01` §1, §5), under Software Development Agreement `NVX-HRF-2026-AGR-01`.
- **Schedule anchor:** target kickoff Tuesday `2026-12-01` (upon agreement signature and 1st
  milestone payment, M-01). **Phase 1 launch** in ~12 weeks (`~2027-02-22`); **Phase 2 completion**
  in ~20 weeks (`~2027-04-19`). Per Agreement Art. 3, calendar dates extend automatically by any
  delay in client materials or milestone approvals.
- **Sprints:** 2 weeks each, except `S00` and `S06`, which are 1-week boundary sprints.
- **Team capacity:** 4 full-stack Novixa engineers (Abdulrahman Redhwan — PM/Backend/DB/Admin;
  Mohammed Ajrah — Cloud/DevOps/Automation; Saeed Baqnanah — Search/AI/Shamela; Ahmed Al-Kasadi —
  Design/Web/Reader/Apps), plus an optional UI/UX specialist during `S01`.
- **Cadence:** weekly progress report every Thursday (including `X / 3,000` imported books), plus
  biweekly 30-minute video reviews on the live staging environment.

## Phases and sprints
| Sprint | Weeks | Target window | Theme | Main stories | Milestone |
|---|---|---|---|---|---|
| S00 | W1 | `1–7 Dec 2026` | Foundation, requirements sign-off & Week 1 book sample audit | HRF-001…006 | **M0 Kickoff & sample audit** |
| S01 | W2–3 | `8–21 Dec 2026` | Official Huruf visual identity, RTL design system, auth, 5-section + governorate catalog schema | HRF-010, 011, 020, 021, 030, 031 | **M1 Design and architecture approved** |
| S02 | W4–5 | `22 Dec – 4 Jan` | Filament admin, rights registry, editorial workflow, **Shamela/PDF/Word importers**, pilot 300 books | HRF-032, 033, 035, 040, 050–053, 057 | M2 Pilot & admin on staging |
| S03 | W6–7 | `5–18 Jan 2027` | Public site, 5 sections & governorates, Arabic keyword + compound search, Scholar SEO & MARC21/DC export, staging | HRF-007, 060–064, 070, 071, 073, 076 | Staging live (client preview) |
| S04 | W8–9 | `19 Jan – 1 Feb` | Research reader (saved customization, highlights, read-aloud), favorites/lists/history, free-access & multi-format download policies, semantic search, AI cost gateway, bulk import 1 | HRF-054, 072, 074, 080–082, 084, 090, 091, 100, 101, 140 | — |
| S05 | W10–11 | `2–15 Feb 2027` | Side-by-side text comparison, deep-link citations, saved searches, moderated comments, print requests, **donations & donor wall + optional Pro subscriptions by receipt**, AI cataloging assistant, Excel reports, bulk import 2 (`3,000` books) | HRF-022, 034, 036, 055, 075, 083, 085, 092, 093, 110–113, 141, 170, 171 | Feature-complete P1 |
| S06 | W12 | `16–22 Feb 2027` | Security & performance hardening, backup restore drill, UAT, staff training 1–3, **Phase 1 launch** | HRF-121 (policy pages), 190, 191, 193 | **M3 Phase 1 launch** |
| S07 | W13–14 | `23 Feb – 8 Mar` | **Ask Huruf (RAG)**, reader summaries/explanations/person cards, **cross-lingual search**, **Sandbox-tested card gateway**, P1 feedback | HRF-077, 120, 121, 142, 143, 194 | — |
| S08 | W15–16 | `9–22 Mar 2027` | **English UI (`/en`)**, AI-assisted English abstracts, **Partner Institutions Portal (`/portal`)**, institutional domain access | HRF-102, 131, 144, 150 | — |
| S09 | W17–18 | `23 Mar – 5 Apr` | **Interactive Map of Yemen, Historical Timeline, People & Places Dictionary**, and **extended notifications (Browser Push, App Push, optional WhatsApp)** | HRF-160–162, 172 | **M4 Phase 2 feature-complete on staging** |
| S10 | W19–20 | `6–19 Apr 2027` | **Installable PWA + offline sync & storage manager**, **direct-download Windows/macOS (`Tauri`) & Android (`.apk`) apps**, **Apple & Google Store builds**, final QA, training 4–6, handover | HRF-180–182, 192 | **M5 Final delivery** |

## Milestones, client gates, and payment schedule (`NVX-HRF-2026-AGR-01` Annex B)
| Milestone | Target | Definition of reached | Client action | Linked installment |
|---|---|---|---|---|
| M0 Kickoff & discovery | W1 (`1–7 Dec 2026`) | Agreement signed; Week 1 sample (`30–50` books across Shamela, PDF, Word) audited and requirements baseline confirmed | Sign agreement; send 1st payment and `b01-sample` (M-01, M-02) | **1st (15%)** — required before kickoff |
| M1 Design & architecture approved | End of W3 (`~21 Dec 2026`) | Key page and reader prototypes in the official Huruf green palette approved; P1 schema frozen | Review on preview link and sign Milestone Approval Form | **2nd (20%)** (flexible installments allowed) |
| Staging preview | Late Jan 2027 (`S03–S04`) | Live staging link for admin panel, public catalog, search, and pilot books | Ongoing review and feedback | — |
| M3 Phase 1 launch | End of W12 (`~22 Feb 2027`) | Production live on official domain with ~3,000 imported books, free reading, receipt donations/donor wall & Pro subscriptions, J1–J8 green, training 1–3 complete | UAT sign-off | **3rd (30%)** (flexible installments allowed) |
| M4 Phase 2 staging complete | End of W18 (`~5 Apr 2027`) | AI research suite, cross-lingual search, Sandbox card gateway, English UI, partner portal, map/timeline/dictionary, and multi-channel notifications live on staging | Staging UAT review | — |
| M5 Final delivery | End of W20 (`~19 Apr 2027`) | PWA + Windows/macOS/Android apps and store submissions ready, J9–J12 green, training 4–6 + videos + user guide delivered, handover complete | Final acceptance sign-off | **4th (35%)** (source-code transfer upon full payment per Art. 8) |

- **Milestone review rule (Agreement Art. 6):** open in-scope revisions until client satisfaction;
  if **10 working days** pass after a milestone presentation without substantive objections or
  formal sign-off, Novixa may proceed to the next phase while preserving the client's right to
  subsequent notes.
- **Post-delivery:** 6-month bug-fix warranty and 3 months of free hosting/maintenance management.

## Parallel 3,000-book import track (`NVX-HRF-2026-SOW-03` §3.ي, §6)
| Window | Activity |
|---|---|
| W1 | Audit `b01-sample` (30–50 books: Shamela DB, PDF, Word), confirm Shamela schema (Q-16), and demonstrate sample output to Dr. Mohammed |
| W2–W5 | Harden Shamela (`.db` / `.bok`), Word, and PDF extractors + companion PDF linker; ingest and QA `b02-pilot` (300 books) |
| W6–W10 | Batch-import remaining books (~500 per batch) in parallel with feature sprints; report cumulative `X / 3,000` count every Thursday; attach verified rights per batch |
| W11 | Final reconciliation of all 3,000 books; deliver Arabic completion report and exceptions list (e.g. non-text scans without OCR) |

## Contract-path note
Proposal v2.0 offered lighter Start (`S`) and Launch (`L`) options. Because the client signed off on
the full **Integrated (`I`)** scope in `NVX-HRF-2026-MOM-01` and `NVX-HRF-2026-SOW-03`, every active
story in `planning/backlog.md` is scheduled in `S00–S10` under path `I` (historical `SLI`/`LI` tags
are retained for traceability, and items retired by SOW v3.0 are marked `deferred`).
