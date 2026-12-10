# ADR-0008: PaymentGateway abstraction; manual receipt transfer in P1, Sandbox-tested card gateway in P2

- **Status:** Accepted (amended 2026-11-27 per SOW v3.0 / ADR-0011)
- **Date:** 2026-11-20 (amended 2026-11-27)
- **Related:** FR-COM-03, FR-COM-04, FR-COM-08, ADR-0011

## Context
Yemeni payers mostly use bank transfers, exchange/remittance houses, and local wallets. Card
acquiring in the region requires an approved legal entity and linked merchant bank account (for
example, Moyasar requires a Saudi CR and linked Saudi bank account). During the 2026-11-27 scope
review (`NVX-HRF-2026-MOM-01`, `Q-01`), the client confirmed that **no Saudi commercial
registration or corporate bank account is available yet**, though one may be established later, and
that payments in Huruf cover **library donations/support and optional Pro feature subscriptions**
(all books are free; see ADR-0011).

## Options considered
1. **Transfers only:** works everywhere from Day 1, but requires staff confirmation and leaves card
   checkout unbuilt when a merchant account arrives later.
2. **Receipt transfer from Day 1 plus a gateway-agnostic `PaymentGateway` interface with a full
   `SandboxCardGateway` and pluggable provider adapter (such as `MoyasarGateway`):** builds and
   verifies the entire card flow (checkout, 3DS redirect/callback, signed webhook, idempotency,
   admin toggle, and reconciliation) in **Sandbox/Test Mode**, and switches to live charges via
   admin credentials without rewriting application code once the client provides merchant details.
3. **Hard-code a single foreign processor (Stripe or PayPal):** unavailable to a Yemen-based
   merchant without a foreign entity, and couples checkout to one vendor before the client's final
   legal entity is chosen.

## Decision
Define a provider-agnostic `PaymentGateway` contract with:
- `ManualTransferGateway` (live from Day 1 in P1: admin-managed bank/remittance accounts, receipt
  image and reference upload, duplicate-reference detection, and one-transaction finance
  confirmation);
- `SandboxCardGateway` plus a live provider driver (`MoyasarGateway` as the reference adapter, with
  room for Tap/Stripe drivers) built and tested end-to-end in Sandbox Mode in P2, and controlled
  from admin settings (per-method on/off toggle, sandbox vs live mode, credentials, and payer
  instructions).

All gateways invoke the same post-payment domain action (donation recording and optional donor wall
entry, or Pro subscription activation, plus audit log and notifications).

## Consequences
- **Positive:** launch and donations/subscriptions work from Day 1 via receipt upload; card support
  is delivered, tested, and ready to activate from the dashboard with zero code changes once a
  merchant account exists.
- **Negative:** finance staff confirm receipt uploads manually, mitigated by duplicate-reference
  checks and a fast Filament confirmation queue (J6 in under 2 minutes).
