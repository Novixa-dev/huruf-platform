# Sprint 10: PWA, Desktop (Windows & macOS) & Android site downloads, Apple/Google Store apps, final QA, training 4–6, and handover

| | |
|---|---|
| Weeks | W19–W20 (`6–19 Apr 2027`) |
| Goal | Huruf ships across web, installable PWA, direct-download Windows/macOS Desktop (`Tauri`) and Android (`.apk`) apps with offline reading & sync, plus Apple App Store and Google Play submissions, full QA, staff training 4–6, and final handover |
| Stories | HRF-180, HRF-181, HRF-182, HRF-192 |
| Estimate | 38 h across the 4-engineer team |
| Milestone | **M5 Final delivery** |

## Entry criteria
- M4 reached on staging; client-owned Apple and Google developer accounts provisioned for store submission (`M-14`).

## Exit criteria
- `/apps` hosts one-click PWA install, signed Windows (`.msi`/`.exe`) and macOS (`.dmg`) desktop downloads (`Tauri`), and signed Android `.apk` download (`Capacitor`), all supporting policy-aware offline reading, reconnect sync, and local storage management (`ADR-0013`).
- Apple App Store and Google Play Store bundles built, signed, and submitted under the client's store accounts.
- Playwright E2E journeys J1–J12 pass; training sessions 4–6, walkthrough videos, Arabic user guide, final handover protocol, and Warranty Certificate delivered; M5 signed.

## Tasks
- [ ] **S10-T01** Installable PWA, offline reading for permitted works, reconnect sync, and offline storage manager (HRF-180) · 9 h
  - AC: install prompt on mobile and desktop; Service Worker + IndexedDB caches works where `AccessResolver` grants `CacheOffline`; queued annotations/bookmarks/progress sync automatically on reconnect; Storage Manager shows per-work size, evicts items, and wipes cache on sign-out (`FR-APP-01`).
  - Plan:
  - Result:
- [ ] **S10-T02** Direct-download Desktop apps (Windows & macOS via `Tauri`) and direct-download Android `.apk` (`Capacitor`) on `/apps` (HRF-182) · 8 h
  - AC: CI builds Windows, macOS, and Android installers from the single platform UI (`ADR-0013`, `SOW-03` §3.ح, §7); `/apps` download hub live with checksums and install instructions (`FR-APP-03`).
  - Plan:
  - Result:
- [ ] **S10-T03** Apple App Store and Google Play Store packages and bilingual listings (HRF-181) · 7 h
  - AC: signed iOS `.ipa` and Android `.aab` builds + screenshots/descriptions in Arabic and English prepared and submitted under the client's developer accounts (`FR-APP-02`).
  - Plan:
  - Result:
- [ ] **S10-T04** Phase 2 hardening: E2E J9–J12, full regression, performance, and security audit (HRF-192) · 8 h
  - AC: J1–J12 green; `security-reviewer` and OWASP ZAP passes clean; all NFR budgets met.
  - Plan:
  - Result:
- [ ] **S10-T05** Staff training 4–6, walkthrough videos, user manual, final handover, and M5 acceptance (HRF-192) · 6 h
  - AC: sessions 4 (partner portal & English content), 5 (AI suite, WhatsApp/push channels & spend caps), and 6 (backups, apps & operations) delivered and recorded; video library + Arabic user guide + Warranty Letter (6-month bug warranty + 3-month free maintenance) delivered; Final Handover signed (`4th milestone`, code repo transfer upon full payment per Agreement Art. 8).
  - Plan:
  - Result:
- [ ] **S10-T06** Final project retrospective and M5 closeout · 1 h
  - AC: `/sprint-review 10`; M5 recorded in PROGRESS with warranty and maintenance dates.
  - Result:

## Client this sprint
- Provide Apple and Google store account access (`M-14`), attend training sessions 4–6, and sign Final Acceptance & Milestone 4 completion.

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
