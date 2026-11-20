# Sprint 05: Commerce by bank transfer, CMS, engagement, reports and bulk import 2

| | |
|---|---|
| Weeks | W10–W11 |
| Goal | Phase 1 is feature-complete: readers can subscribe, buy and donate by bank transfer, and the whole library is in |
| Stories | HRF-022, HRF-034, HRF-036, HRF-055, HRF-075, HRF-083, HRF-110, HRF-111, HRF-112, HRF-113, HRF-141, HRF-170 |
| Estimate | 71 h of ~70 h capacity (tight: HRF-075 and HRF-141 move to S07 if needed) |
| Milestone | Feature-complete P1 |

## Entry criteria
- Bank accounts for transfers (M-07) and plans and prices (M-13) received.
- Static page texts (M-10) received.

## Exit criteria
- Journeys J4 (buy by transfer) and J5 (subscribe) pass end to end, including finance confirmation.
- The ledger balances (`ledger:verify` clean) after the test scenarios.
- Final import reconciliation sent to the client with the exceptions list.

## Tasks
- [ ] **S05-T01** Plans, subscription lifecycle and the pricing page (HRF-110) · 6 h
  - AC: activate, remind, expire; grace period; pricing page in Arabic with SAR and USD.
  - Plan:
  - Result:
- [ ] **S05-T02** Orders, checkout and coupons for purchase, rental, subscription and donation (HRF-111) · 8 h
  - AC: order state machine per `docs/02-architecture/access-and-commerce.md`; money in integer minor units; coupon rules; idempotent order creation.
  - Plan:
  - Result:
- [ ] **S05-T03** Bank transfer receipts, finance review queue and confirmation (HRF-112) · 10 h
  - AC: receipt number and image upload to the private disk; duplicate receipt detection; `ConfirmTransferPayment` in one transaction; notifications to reader and finance; security-reviewer pass.
  - Plan:
  - Result:
- [ ] **S05-T04** Entitlements, refunds and the minimal ledger (HRF-113) · 5 h
  - AC: entitlements grant access through AccessResolver; refunds reverse entitlements and post balanced entries; nightly `ledger:verify`.
  - Plan:
  - Result:
- [ ] **S05-T05** CMS: static pages, news and media items (HRF-034) · 6 h
  - AC: Filament resources; public pages with SEO; preview before publish.
  - Plan:
  - Result:
- [ ] **S05-T06** Book requests, newsletter (double opt-in), contact (Turnstile), notifications center (HRF-170) · 6 h
  - AC: anti-abuse on every public form; Mailpit tests locally; notification preferences.
  - Plan:
  - Result:
- [ ] **S05-T07** Report a text error from a selection, with an admin queue (HRF-083) · 3 h
  - AC: selection anchored like annotations; queue with resolve and reject.
  - Plan:
  - Result:
- [ ] **S05-T08** Account profile, preferences, data export and deletion (HRF-022) · 5 h
  - AC: export as JSON plus annotations; deletion with a grace period; privacy notice linked (NFR-PRIV-01).
  - Plan:
  - Result:
- [ ] **S05-T09** Reports and Excel exports: content, reading, search, finance (HRF-036) · 6 h
  - AC: queued exports; finance reports reconcile with the ledger.
  - Plan:
  - Result:
- [ ] **S05-T10** Search analytics report and synonyms admin (HRF-075) · 4 h
  - AC: anonymized zero-result and top queries; synonyms pushed to Meilisearch; eval re-run after changes.
  - Plan:
  - Result:
- [ ] **S05-T11** Cataloging assistant in the admin (HRF-141) · 5 h
  - AC: suggests title, contributors, categories, keywords and abstract from the first pages; suggestions flagged in `ai_suggested` until a librarian accepts them; costs logged.
  - Plan:
  - Result:
- [ ] **S05-T12** Bulk import part 2, final reconciliation and exceptions list (HRF-055) · 7 h
  - AC: delivered vs received counts; exceptions list (scanned, broken, duplicates, rights missing) sent in Arabic.
  - Plan:
  - Result:
- [ ] **S05-T13** Sprint review: feature-complete P1 · 1 h
  - Result:

## Client this sprint
- Bank accounts and currencies (M-07); confirm plans and prices (M-13).
- Rights confirmations for the remaining batches (M-05).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
