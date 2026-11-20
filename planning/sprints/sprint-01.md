# Sprint 01: Design system, core platform, auth and catalog schema

| | |
|---|---|
| Weeks | W2–W3 |
| Goal | The visual language approved by the client, the catalog and text schema in place, and staff and readers able to sign in |
| Stories | HRF-010, HRF-011, HRF-020, HRF-021, HRF-030, HRF-031 |
| Estimate | 53 h of ~70 h capacity (buffer for client feedback on prototypes) |
| Milestone | **M1 Design and architecture approved** (end of W3) |

## Entry criteria
- S00-T05 and S00-T06 done (both apps run locally and in CI).
- Logo and identity (M-08) received, or approval to proceed with Novixa's proposal.

## Exit criteria
- The client approved the coded prototypes in writing (M1).
- The P1 data model is frozen: later changes need an ADR.
- Login, logout, register, verify email and reset password work end to end; staff 2FA is enforced.

## Tasks
- [ ] **S01-T01** Catalog schema, models and brochure taxonomy seed (HRF-030) · 10 h
  - AC: migrations, models and factories for typed works (meta JSONB), people, contributions, publishers, categories (tree), collections, tags, serials, events and slug redirects, per `docs/02-architecture/data-model.md`; FK indexes and check constraints; Pest tests for relations and constraints; the five brochure sections seeded.
  - Plan:
  - Result:
- [ ] **S01-T02** Design system: tokens, Arabic typography, RTL components and layout shells (HRF-010) · 14 h
  - AC: tokens and type scale from `docs/03-design/design-system.md`; header with search, footer, cards, buttons, inputs, tabs, pagination, empty and error states; RTL-correct with logical properties; axe clean; the Hadramout Center patterns reviewed and reused only where code quality and accessibility pass; Playwright screenshots at 390 px and 1280 px.
  - Plan:
  - Result:
- [ ] **S01-T03** Text schema and media library on R2 (RustFS locally) (HRF-031) · 5 h
  - AC: volumes, pages and sections tables (page `content` stores `clean_display` text; `content_norm` added in S02); public and private disks; signed URLs for private files; Pest tests.
  - Plan:
  - Result:
- [ ] **S01-T04** Auth API with Sanctum SPA cookies, plus the web auth pages (HRF-020) · 8 h
  - AC: register, login, logout, verify email, forgot and reset password; rate limits; problem+json errors; Arabic copy from `docs/03-design/ui-copy-arabic.md`; Pest feature tests and one Playwright journey.
  - Plan:
  - Result:
- [ ] **S01-T05** Roles, permissions, policies, staff 2FA, Filament admin shell in Arabic RTL, audit log (HRF-021) · 8 h
  - AC: roles from `docs/01-product/roles-and-permissions.md` seeded; policies for every model so far; staff cannot reach `/admin` without 2FA; activity log on catalog models; Pest tests for the permission matrix.
  - Plan:
  - Result:
- [ ] **S01-T06** Coded prototypes for home, listing, work, reader and checkout; client approval (HRF-011) · 8 h
  - AC: prototypes built from the design system with realistic synthetic Arabic content; reviewed by the `arabic-ux-reviewer` agent; shared on a preview URL; client feedback recorded; approval recorded in DECISIONS.
  - Plan:
  - Result:
- [ ] **S01-T07** Sprint review and M1 demo · 1 h
  - AC: `/sprint-review 01`; M1 approval recorded; PROGRESS milestones updated.
  - Result:

## Client this sprint
- Logo and identity (M-08), admin users (M-11), milestone approver (Q-11).
- Review the prototypes within 3 working days.

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
