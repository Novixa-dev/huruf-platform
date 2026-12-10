# Sprint 07: Ask Huruf (RAG), reader AI helpers, cross-lingual search, Sandbox card gateway, and P1 feedback

| | |
|---|---|
| Weeks | W13–W14 (`23 Feb – 8 Mar 2027`) |
| Goal | Researchers ask Huruf questions grounded in cited pages, summarize/explain chapters and historical figures inside the reader, search Arabic works using English/foreign-language queries, and test card payments end to end in Sandbox Mode |
| Stories | HRF-077, HRF-120, HRF-121, HRF-142, HRF-143, HRF-194 |
| Estimate | 50 h across the 4-engineer team |
| Milestone | — |

## Entry criteria
- Phase 1 live (M3); AI model and conservative default monthly spend cap configured in settings (`FR-AI-07`).

## Exit criteria
- «اسأل حروف» meets evaluation targets (`>= 90%` citation precision and explicit refusal when no library source answers the query).
- Cross-lingual queries in English retrieve expected Arabic works (`recall@10 >= 0.65`).
- Card checkout (`SandboxCardGateway` + `MoyasarGateway` live adapter) passes full 3DS, signed webhook, server re-fetch, and idempotency verification in Sandbox Mode (`ADR-0008`).

## Tasks
- [ ] **S07-T01** Post-Phase-1 refinements and client feedback (HRF-194) · 10 h
  - AC: all post-launch feedback items triaged within 2 working days and shipped with regression tests.
  - Plan:
  - Result:
- [ ] **S07-T02** Provider-agnostic card payments (`PaymentGateway`): `SandboxCardGateway` end-to-end + `MoyasarGateway` live adapter (HRF-120) · 10 h
  - AC: admin toggles card method on/off and switches `sandbox` vs `live` without code changes (`D-018`); server-side re-fetch verifies `paid` status, `amount_minor`, and `currency`; signed idempotent webhooks; `security-reviewer` pass.
  - Plan:
  - Result:
- [ ] **S07-T03** Card gateway live-activation runbook and admin credentials self-test (HRF-121) · 2 h
  - AC: documented 5-minute checklist for entering merchant keys in Filament settings whenever the client opens a merchant account (`M-06`).
  - Result:
- [ ] **S07-T04** «اسأل حروف» (Ask Huruf): citation-grounded RAG with explicit no-source refusal and evaluation suite (HRF-142) · 14 h
  - AC: retrieves only `AiCite`-permitted passages via `AccessResolver`; every claim links to work, volume, and printed page; declares explicitly when no source is found (`SOW-03` §3.و); 40-pair evaluation recorded; honors audience gate and monthly spend cap.
  - Plan:
  - Result:
- [ ] **S07-T05** In-reader AI helpers: summarize chapter/paper, explain term, and introduce historical figure («التعريف بعلَم»), cached (HRF-143) · 6 h
  - AC: cached by `(target_type, target_id, source_hash)`; clear AI disclosure badge; respects per-feature admin toggles and quotas.
  - Plan:
  - Result:
- [ ] **S07-T06** Cross-lingual semantic search («البحث بلغة أخرى») (HRF-077) · 8 h
  - AC: English (or other non-Arabic) researcher queries retrieve semantically matching Arabic works and page snippets via multilingual embeddings / query-bridge pipeline (`FR-SRCH-12`, `SOW-03` §3.أ); evaluated on bilingual query set (`M-12`).
  - Plan:
  - Result:
- [ ] **S07-T07** Sprint review · 1 h
  - Result:

## Client this sprint
- Share Phase 1 launch feedback and review «اسأل حروف» + cross-lingual search on staging.
- Provide merchant gateway credentials (`M-06`) only if/when a corporate merchant account becomes available (optional; Sandbox Mode ships complete).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
