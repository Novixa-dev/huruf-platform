# Sprint 01: Official Huruf design system, auth, and 5-section + governorate catalog schema

| | |
|---|---|
| Weeks | W2–W3 (`8–21 Dec 2026`) |
| Goal | Key page and reader designs in the official Huruf green identity approved by the client (M1), the 5-section + governorate catalog schema in place, and staff and readers able to sign in |
| Stories | HRF-010, HRF-011, HRF-020, HRF-021, HRF-030, HRF-031 |
| Estimate | 54 h across the 4-engineer team |
| Milestone | **M1 Design and architecture approved** (end of W3) |

## Entry criteria
- S00-T05 and S00-T06 done (both apps run locally and in CI).
- Official Huruf logo and brochure palette available (`M-08`, received `2026-12-01`; D-026).

## Exit criteria
- Client approves the coded prototypes of key pages and the reader on preview URL (M1).
- P1 PostgreSQL data model frozen: subsequent schema changes use additive migrations + ADR where architectural.
- Register, login, logout, verify email, and password reset work end to end; mandatory staff 2FA enforced on `/admin`.

## Tasks
- [ ] **S01-T01** Catalog schema, models, 5-section brochure taxonomy seed, and Yemeni governorates seed (HRF-030) · 11 h
  - AC: migrations, models, and factories for typed works (`meta` JSONB) across the **5 sections** (`documents`, `manuscripts`, `books`, `theses_research`, `periodicals`; D-019), **Yemeni governorates & regions (`places` + `place_work`; D-020)**, people, contributions, publishers/institutions, 25 brochure categories, collections & curated reading lists, tags, serials, events, and slug redirects per `docs/02-architecture/data-model.md`; FK indexes and `CHECK` constraints; Pest tests.
  - Plan:
  - Result:
- [ ] **S01-T02** Design system: official Huruf green/heritage tokens, Arabic typography, RTL components, and layout shells (HRF-010) · 14 h
  - AC: tokens from `docs/03-design/design-system.md` (Huruf sage `#668766` / AA primary `#3D5A3E`, leaf `#B0CE80`, sky `#9CD9EB`, sand `#FACC94`, plus the 5 brochure section colors; D-026); header with sticky search, footer, cards, buttons, inputs, tabs, pagination, empty/error states; logical RTL CSS only; `axe` AA contrast clean; Playwright screenshots at 390 px and 1280 px.
  - Plan:
  - Result:
- [ ] **S01-T03** Multi-volume text schema and multi-format media library on R2 / RustFS (HRF-031) · 5 h
  - AC: `volumes`, `pages`, and `sections` (TOC) tables; Spatie media collections for public covers and private multi-format work files (`PDF`, `DOCX`, `TXT`, `EPUB`, page facsimiles); short-lived signed URLs for private files; Pest tests.
  - Plan:
  - Result:
- [ ] **S01-T04** Frictionless Auth API with Sanctum SPA cookies and web auth pages (HRF-020) · 8 h
  - AC: register, login, logout, verify email, forgot/reset password; rate limits; `application/problem+json` errors; Arabic copy from `docs/03-design/ui-copy-arabic.md`; Pest feature tests and Playwright auth journey.
  - Plan:
  - Result:
- [ ] **S01-T05** Granular staff roles, permissions, policies, mandatory staff 2FA, Filament RTL admin shell, and audit log (HRF-021) · 8 h
  - AC: roles from `docs/01-product/roles-and-permissions.md` seeded; Policies for every model; staff blocked from `/admin` until 2FA is active; `spatie/laravel-activitylog` auditing sensitive operations; Pest permission-matrix tests.
  - Plan:
  - Result:
- [ ] **S01-T06** Coded prototypes for home (5 sections & governorates), listing, work, reader, and support/Pro-plan pages; client M1 approval (HRF-011) · 8 h
  - AC: prototypes built with the Huruf green identity and realistic synthetic Yemeni scholarly metadata; reviewed by `arabic-ux-reviewer`; published on preview URL; client feedback applied and M1 approval recorded in DECISIONS.
  - Plan:
  - Result:
- [ ] **S01-T07** Sprint review and M1 demo · 1 h
  - AC: `/sprint-review 01`; M1 approval form sent; PROGRESS milestones updated.
  - Result:

## Client this sprint
- Review and approve the M1 key page and reader designs (`NVX-HRF-2026-PMP-01` §5, 2nd milestone).
- Share SVG vector logo if available (M-08) and initial batches of the 3,000-book corpus (M-04).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
