# Sprint 06: Hardening, UAT, training and the Phase 1 launch

| | |
|---|---|
| Weeks | W12 |
| Goal | Phase 1 is live in production, tested, monitored, backed up and handed over to the client's team |
| Stories | HRF-190, HRF-191, HRF-193 (and the policy-page part of HRF-121) |
| Estimate | 31 h of ~35 h capacity |
| Milestone | **M3 Phase 1 launch** |

## Entry criteria
- Feature-complete P1 (S05) with no open BLOCKER or MAJOR review findings.
- Production domain and DNS access (M-09); admin users list (M-11).

## Exit criteria
- E2E journeys J1–J8 pass on production after the deploy; Lighthouse, k6 and ZAP results recorded.
- A restore drill succeeded from the off-site backup.
- Training sessions 1–3 delivered and recorded; UAT signed by the client.

## Tasks
- [ ] **S06-T01** Phase 1 hardening: e2e J1–J8, performance, security review, ZAP, monitoring, runbooks (HRF-190) · 16 h
  - AC: Playwright J1–J8 with axe; k6 at the NFR-PERF targets; full security-reviewer pass plus ZAP baseline with no high findings; Sentry and Uptime Kuma alerting; incident and deploy runbooks.
  - Plan:
  - Result:
- [ ] **S06-T02** Configurable scheduled backups and the restore drill (HRF-193) · 3 h
  - AC: frequency and retention from settings (default weekly, Friday 03:00 Asia/Aden; 4 weekly and 3 monthly kept); off-site copy; restore to a fresh server measured and documented.
  - Plan:
  - Result:
- [ ] **S06-T03** Policy pages live for the card-payment application (part of HRF-121) · 1 h
  - AC: terms, privacy, refund and contact pages published in Arabic, as the payment gateway requires.
  - Result:
- [ ] **S06-T04** Production launch: deploy, data freeze, UAT, training 1–3, handover docs (HRF-191) · 10 h
  - AC: production deploy from a tag; content frozen during the final import check; UAT checklist signed; training 1 (admin and catalog), 2 (import review and rights), 3 (finance and reports) recorded; Arabic admin guide.
  - Plan:
  - Result:
- [ ] **S06-T05** Launch review and M3 sign-off · 1 h
  - AC: `/sprint-review 06`; M3 recorded in PROGRESS; warranty start date noted for P1 features.
  - Result:

## Client this sprint
- UAT within the review window; training attendance; production DNS changes.

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
