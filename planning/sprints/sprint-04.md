# Sprint 04: Reader, access policies, semantic search, AI gateway and bulk import 1

| | |
|---|---|
| Weeks | W8–W9 |
| Goal | Readers read with the right access, search understands meaning as well as words, and most of the library is imported |
| Stories | HRF-054, HRF-072, HRF-074, HRF-080, HRF-081, HRF-082, HRF-090, HRF-100, HRF-101, HRF-140 |
| Estimate | 67 h of ~70 h capacity |
| Milestone | — |

## Entry criteria
- Default access policy and preview size confirmed (Q-06; working assumption D-005).
- Batches b03… received.

## Exit criteria
- The AccessResolver matrix tests cover every mode × user type × rights state, including unverified rights.
- The reader passes Playwright journeys J2 and J3 on mobile and desktop.
- About 1,800 books imported with QA samples recorded.

## Tasks
- [ ] **S04-T01** AccessResolver, policies schema and the full matrix tests (HRF-100) · 8 h
  - AC: resolution order work → rights holder → platform default; capabilities per mode; 402 with preview and offers, 403 for metadata-only; unverified rights force `metadata_only`; the `access-policy` skill followed; security-reviewer pass.
  - Plan:
  - Result:
- [ ] **S04-T02** Policy admin, bulk apply and the free-after daily job (HRF-101) · 5 h
  - AC: platform, holder and work levels in Filament; bulk apply with audit trail; scheduled job flips `free_after` works.
  - Plan:
  - Result:
- [ ] **S04-T03** Reader core: page API, reader UI, TOC, navigation, preferences, resume (HRF-080) · 14 h
  - AC: page API through AccessResolver; keyboard and swipe navigation; font size, line height and theme preferences; resume position; performance budget met; axe clean.
  - Plan:
  - Result:
- [ ] **S04-T04** In-book search with jump and highlight (HRF-072) · 3 h
  - AC: hits by page with snippets; `?p=seq&hl=` opens and highlights.
  - Plan:
  - Result:
- [ ] **S04-T05** Bookmarks and annotations with re-anchoring (HRF-081) · 6 h
  - AC: highlights and notes anchored by text quote plus offsets; survive content edits; private by default.
  - Plan:
  - Result:
- [ ] **S04-T06** PDF and facsimile viewer, signed URLs, watermark, download and print controls (HRF-082) · 6 h
  - AC: pdf.js viewer; short-lived signed URLs; watermark with the reader's account; download and print follow the policy.
  - Plan:
  - Result:
- [ ] **S04-T07** My library (HRF-090) · 4 h
  - AC: purchases, rentals, subscription, recent, bookmarks and notes in one page.
  - Plan:
  - Result:
- [ ] **S04-T08** AiGateway: providers, quotas, monthly cap, request logging, usage dashboard (HRF-140) · 6 h
  - AC: `AiProvider` interface (ADR-0010); per-user and global quotas; hard monthly cap from settings; logs without book text beyond the request; dashboard in the admin.
  - Plan:
  - Result:
- [ ] **S04-T09** Hybrid semantic search: embedder evaluation, embeddings, related works (HRF-074) · 8 h
  - AC: two or more embedders compared on the evaluation set; chosen one recorded as a decision; hybrid ratio tuned; conceptual queries ≥ 0.6 recall@10; related works on the work page.
  - Plan:
  - Result:
- [ ] **S04-T10** Bulk import part 1, up to about 1,800 books (HRF-054) · 7 h
  - AC: runbook followed per batch; QA samples; counts in PROGRESS; rights confirmations requested per batch.
  - Plan:
  - Result:
- [ ] **S04-T11** Sprint review · 1 h
  - Result:

## Client this sprint
- Rights confirmations per batch (M-05).
- Subscription plans and prices, default access policy and revenue-share defaults (M-13, Q-06, Q-07).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
