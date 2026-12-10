# Sprint 09: Interactive Map of Yemen, Historical Timeline, People & Places Dictionary, and extended notifications

| | |
|---|---|
| Weeks | W17–W18 (`23 Mar – 5 Apr 2027`) |
| Goal | Researchers explore Yemeni heritage visually through the interactive Map of Yemen, Historical Timeline, and People & Places Dictionary, and users opt into Browser Push, App Push, and optional WhatsApp notifications |
| Stories | HRF-160, HRF-161, HRF-162, HRF-172 |
| Estimate | 25 h across the 4-engineer team (with buffer before final app packaging) |
| Milestone | **M4 Phase 2 feature-complete on staging** |

## Entry criteria
- Governorate classifications populated during P1 (`FR-CAT-13`); historical periods list reviewed with editorial staff.

## Exit criteria
- Map of Yemen (`/map`), Historical Timeline (`/timeline`), and People & Places Dictionary live on staging.
- Browser Web Push, App Push, and optional WhatsApp Business provider (`WhatsAppProvider`, off by default with admin toggle and spend cap) tested and configurable per user (`SOW-03` §3.ز).

## Tasks
- [ ] **S09-T01** Interactive Map of Yemen and its governorates + historical places gazetteer (HRF-160) · 8 h
  - AC: interactive SVG/GeoJSON map of all Yemeni governorates and key historical cities with Arabic labels; clicking any governorate or place displays its works, manuscripts, documents, and scholars (`FR-EXP-01`).
  - Plan:
  - Result:
- [ ] **S09-T02** Yemeni historical periods and interactive Historical Timeline (HRF-161) · 5 h
  - AC: Hijri and Gregorian eras; visual timeline filtering works, documents, and scholars by historical period (`FR-EXP-02`).
  - Plan:
  - Result:
- [ ] **S09-T03** Biographical and Geographical Dictionary («معجم الأعلام والأماكن») (HRF-162) · 5 h
  - AC: enriched scholar biographies, birth/death dates, linked governorates/cities, teachers/works relations, and alphabetical/faceted directory (`FR-EXP-03`).
  - Plan:
  - Result:
- [ ] **S09-T04** Extended notification channels: Browser Web Push, App Push, and optional WhatsApp Business provider (HRF-172) · 7 h
  - AC: Web Push VAPID subscriptions + App Push bridge; pluggable `WhatsAppProvider` (off by default, with admin credentials, toggle, and monthly budget cap); per-user channel matrix in `/account/preferences` (`FR-ENG-09`).
  - Plan:
  - Result:
- [ ] **S09-T05** Sprint review and M4 staging sign-off · 1 h
  - Result:

## Client this sprint
- Review Phase 2 exploration features on staging (M4); provide client-owned Apple Developer and Google Play Console access (`M-14`, `Q-15`) and optional WhatsApp Business credentials if desired (`M-15`).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
