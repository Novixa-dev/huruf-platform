# Sprint 06: Security & performance hardening, UAT, staff training 1–3, and Phase 1 launch

| | |
|---|---|
| Weeks | W12 (`16–22 Feb 2027`) |
| Goal | Huruf launches live on its official domain with ~3,000 books, free open reading, receipt support/subscriptions, verified backups, and trained client staff |
| Stories | HRF-190, HRF-191, HRF-193 (and policy pages part of HRF-121) |
| Estimate | 31 h across the 4-engineer team |
| Milestone | **M3 Phase 1 launch** |

## Entry criteria
- Feature-complete Phase 1 (`S05`) with zero open `BLOCKER` or `MAJOR` review findings.
- Official domain registered in Dr. Mohammed's name (`M-09`, `Q-17`) and staff accounts list ready (`M-11`).

## Exit criteria
- Playwright journeys J1–J8 pass against production; mobile 4G Lighthouse, `k6`, and OWASP ZAP baselines recorded.
- Off-site backup restore drill completed and timed (`RTO <= 8 h`).
- Training sessions 1–3 delivered and recorded; Milestone Approval Form for Phase 1 launch (M3) signed.

## Tasks
- [ ] **S06-T01** Phase 1 hardening: E2E J1–J8, weak-network/mobile 4G performance, OWASP security review & ZAP scan, monitoring, runbooks (HRF-190) · 16 h
  - AC: Playwright J1–J8 + `axe`; `k6` meets `NFR-PERF-01..03`; `security-reviewer` + ZAP baseline with zero high findings; Sentry & Uptime Kuma alerts wired; ops runbooks published.
  - Plan:
  - Result:
- [ ] **S06-T02** Admin-configurable scheduled backups and restore drill (HRF-193) · 3 h
  - AC: frequency and retention editable in Filament settings (default weekly Friday 03:00 `Asia/Aden`, keep 4 weekly + 3 monthly); off-site R2 backup restored to clean staging and verified.
  - Plan:
  - Result:
- [ ] **S06-T03** Publish Arabic policy pages required for card-gateway readiness (part of HRF-121) · 1 h
  - AC: Terms of Use, Privacy Policy, Support/Subscription Refund Policy, and Contact pages live in Arabic.
  - Result:
- [ ] **S06-T04** Official domain production launch, UAT, and staff training sessions 1–3 (HRF-191) · 10 h
  - AC: tagged production deploy; Search Console & Scholar sitemaps submitted; training 1 (catalog, 5 sections & governorates), 2 (Shamela/Word/PDF import UI & rights), and 3 (receipt confirmations, donor wall & Excel reports) delivered and recorded; Arabic admin guide delivered.
  - Plan:
  - Result:
- [ ] **S06-T05** Phase 1 launch review and M3 milestone sign-off · 1 h
  - AC: `/sprint-review 06`; M3 recorded in PROGRESS (`3rd milestone`).
  - Result:

## Client this sprint
- Complete UAT on production/staging, attend training sessions 1–3, and sign Phase 1 Milestone Approval Form (M3).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
