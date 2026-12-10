# Sprint 05: Text comparison, citations, engagement, donations & donor wall, Pro subscriptions by receipt, AI cataloging, reports, and bulk import 2

| | |
|---|---|
| Weeks | W10–W11 (`2–15 Feb 2027`) |
| Goal | Phase 1 is 100% feature-complete: side-by-side reader comparison, academic citation/MARC21 export, saved searches, moderated comments, print requests, financial support + donor thank-you wall and optional Pro subscriptions via receipt upload, AI cataloging assistant, Excel reports, and all ~3,000 books imported |
| Stories | HRF-022, HRF-034, HRF-036, HRF-055, HRF-075, HRF-083, HRF-085, HRF-092, HRF-093, HRF-110, HRF-111, HRF-112, HRF-113, HRF-141, HRF-170, HRF-171 |
| Estimate | 88 h across the 4-engineer team |
| Milestone | Feature-complete Phase 1 (all 3,000 books in) |

## Entry criteria
- Bank/remittance support accounts (`M-07`), donation/Pro plan defaults (`M-13`), and static page texts (`M-10`) received (or admin placeholders configured).

## Exit criteria
- Journeys J4 (donation + opt-in donor wall by receipt), J5 (optional Pro subscription by receipt), and J6 (finance confirmation with duplicate detection) pass end to end.
- All ~3,000 delivered books reconciled, with the Arabic completion report and exceptions list delivered to Dr. Mohammed.

## Tasks
- [ ] **S05-T01** Admin-managed optional Pro subscription plans, lifecycle jobs, and `/pricing` (HRF-110) · 6 h
  - AC: Pro plans strictly expand cost-bearing/advanced quotas while core reading/search stay free; activate, 7-day reminder, and graceful expiry back to free tier; `/pricing` in Arabic.
  - Plan:
  - Result:
- [ ] **S05-T02** Support & Donations pages (`/support-huruf`), Public Donor Thank-You Wall (`/supporters`), Pro checkout, and promo codes (HRF-111) · 8 h
  - AC: suggested preset or custom free support amounts; donor opt-in (`is_public`, display name, optional moderated message) for `/supporters`; integer minor units; server-side totals.
  - Plan:
  - Result:
- [ ] **S05-T03** Payment by receipt: admin bank/remittance methods, transfer reference & receipt upload, duplicate detection, and `ConfirmTransferPayment` (HRF-112) · 10 h
  - AC: per-method on/off toggle and instructions in admin; private receipt upload (`<= 5 MB`); duplicate `(bank_account_id, transfer_reference)` and file-hash detection; one-transaction confirmation updating donor wall / Pro subscription + audit log + notifications; `security-reviewer` pass.
  - Plan:
  - Result:
- [ ] **S05-T04** Pro quota activation, cancellations/refunds, and support/subscription reconciliation log (HRF-113) · 4 h
  - AC: active Pro subscription raises `AiGateway` / advanced quotas immediately; admin refund/cancel revokes Pro boost and logs audit entry; totals reconcile with Excel exports.
  - Plan:
  - Result:
- [ ] **S05-T05** CMS: static pages, platform news, web/app announcement banners, and audio/video media items (HRF-034) · 6 h
  - AC: Filament resources; allow-listed media embeds; scheduled news and dismissible announcement banners; ISR revalidation.
  - Plan:
  - Result:
- [ ] **S05-T06** Print-copy requests, missing-book requests, newsletter (double opt-in), Turnstile contact/copyright form, and Email + In-App notification center (HRF-170) · 7 h
  - AC: per-work "Request a printed copy" (`FR-ENG-07`) routed to assigned contact/owner when enabled; anti-spam on all public forms; per-user notification preferences.
  - Plan:
  - Result:
- [ ] **S05-T07** In-reader "Report a text error" selection popover and editorial correction queue (HRF-083) · 3 h
  - AC: selection-anchored report (`work`, `volume`, `page`, `quote`); editor queue with fix & resolve workflow.
  - Plan:
  - Result:
- [ ] **S05-T08** Account profile, notification preferences, JSON personal data export, and account deletion (HRF-022) · 5 h
  - AC: export personal library/annotations as JSON; account deletion purges private history/notes and anonymizes financial records (`NFR-PRIV-01`).
  - Plan:
  - Result:
- [ ] **S05-T09** Admin reports and Excel (`.xlsx`) exports: content, reading, zero-result searches, donations & Pro subscriptions (HRF-036) · 6 h
  - AC: date-filtered Filament reports and queued `.xlsx` downloads (`SOW-03` §3.هـ, §3.ك).
  - Plan:
  - Result:
- [ ] **S05-T10** Anonymized search analytics (top & zero-result queries) and synonyms admin (HRF-075) · 4 h
  - AC: zero-result query table without user IDs; synonym saves sync to Meilisearch within 60 s.
  - Plan:
  - Result:
- [ ] **S05-T11** Admin AI cataloging assistant (HRF-141) · 5 h
  - AC: extracts bibliographic metadata, suggests section/category/governorate/keywords, and drafts work description from title/TOC pages; stays `ai_suggested` until editor approval; token cost logged.
  - Plan:
  - Result:
- [ ] **S05-T12** Bulk import part 2 (completion to ~3,000 books), final reconciliation, and exceptions report (HRF-055) · 7 h
  - AC: delivered vs received counts reconciled across all Shamela, PDF, and Word sources; Arabic exceptions list (non-text scans, broken files, duplicates) delivered.
  - Plan:
  - Result:
- [ ] **S05-T13** Sprint review: feature-complete Phase 1 · 1 h
  - Result:
- [ ] **S05-T14** Side-by-side comparison of two texts inside the reader (HRF-085) · 5 h
  - AC: researcher opens a second work/edition/volume beside the current text in a synchronized or independent split-pane reader view (`FR-READ-12`, `SOW-03` §4); Playwright test.
  - Plan:
  - Result:
- [ ] **S05-T15** Saved searches and new-match digest alerts (HRF-092) · 4 h
  - AC: save keyword/compound + facet searches; scheduled digest notifies opted-in users when newly published works match.
  - Plan:
  - Result:
- [ ] **S05-T16** Academic citation formatter and bibliographic catalog export (`APA`, `Chicago`, `MLA`, Arabic, `BibTeX`, `RIS`, `MARC21`, `Dublin Core`) (HRF-093) · 5 h
  - AC: copy formatted or plain-text quote with/without link & reference (`FR-READ-11`); download valid `BibTeX`, `RIS`, `MARC21 XML/JSON`, and `Dublin Core XML` records (`FR-USR-06`, `FR-SEO-04`).
  - Plan:
  - Result:
- [ ] **S05-T17** Moderated comments and reactions on works with global and per-work toggles (HRF-171) · 4 h
  - AC: authenticated comments enter admin moderation queue before public display; global and per-work switches enable/disable commenting immediately (`FR-ENG-03`).
  - Plan:
  - Result:

## Client this sprint
- Final rights confirmations for remaining book batches (`M-05`) and staff accounts list (`M-11`) for launch training.

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
