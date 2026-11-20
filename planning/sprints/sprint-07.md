# Sprint 07: Ask Huruf, summaries, card payments, OCR tooling and Phase 1 feedback

| | |
|---|---|
| Weeks | W13–W14 |
| Goal | Researchers ask questions with cited answers, cards work after merchant approval, and Phase 1 feedback is closed |
| Stories | HRF-056, HRF-120, HRF-121, HRF-142, HRF-143, HRF-194 |
| Estimate | 51 h of ~70 h capacity (buffer for post-launch support) |
| Milestone | — |

## Entry criteria
- Phase 1 live (M3). Merchant account approved, or the Moyasar task runs in test mode.
- AI monthly cap and model choice confirmed in settings.

## Exit criteria
- Ask Huruf meets its evaluation targets (answer cites real pages; refuses when access denies the source).
- Card payments verified server-side (status, amount, currency) with idempotent webhooks.

## Tasks
- [ ] **S07-T01** Post-launch fixes and Phase 1 feedback (HRF-194) · 12 h
  - AC: every client-reported issue triaged within 2 working days; fixes shipped with tests.
  - Plan:
  - Result:
- [ ] **S07-T02** Moyasar integration: payment, callback, webhook, refund, idempotency (HRF-120) · 10 h
  - AC: behind `PaymentGateway` (ADR-0008); server-side re-fetch to verify status, amount and currency; webhook signature check; refunds post ledger entries; security-reviewer pass.
  - Plan:
  - Result:
- [ ] **S07-T03** Merchant go-live checklist (HRF-121) · 1 h
  - AC: live keys only in the server env; small real payment and refund verified.
  - Result:
- [ ] **S07-T04** Ask Huruf: RAG with citations, access-aware, with its evaluation (HRF-142) · 14 h
  - AC: retrieval from allowed pages only; every answer links to the pages it used; refusal when nothing allowed supports an answer; evaluation set and results recorded; costs within the cap.
  - Plan:
  - Result:
- [ ] **S07-T05** Summaries and explanations in the reader, cached (HRF-143) · 5 h
  - AC: only for readers with read access; cached per page and model; clearly labeled as AI output.
  - Plan:
  - Result:
- [ ] **S07-T06** OCR pipeline tooling for scanned material, marked unverified (HRF-056) · 8 h
  - AC: OCR output enters HBIF with `ocr: true`; indexed separately and down-weighted; QA sampling rules in the runbook.
  - Plan:
  - Result:
- [ ] **S07-T07** Sprint review · 1 h
  - Result:

## Client this sprint
- Merchant application follow-up (Q-01, M-06); feedback on Phase 1.

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
