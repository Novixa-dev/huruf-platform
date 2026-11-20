# ADR-0008: PaymentGateway abstraction; manual bank transfer in P1, Moyasar in P2

- **Status:** Accepted
- **Date:** 2026-11-20
- **Related:** FR-COM-03, FR-COM-04, FR-COM-08

## Context
Yemeni payers mostly use bank transfers and local wallets. Card acquiring requires a Saudi
merchant (Moyasar requires a Saudi CR and a linked Saudi bank account, and reviews the site before
go-live). The client reportedly has a Saudi CR; this must be verified (Q-01).

## Options considered
1. **Transfers only:** works everywhere, but staff confirmation is needed and there is no instant
   access.
2. **Transfers plus Moyasar behind an interface:** both flows; card goes live when the merchant
   account is approved, without code changes elsewhere.
3. **Stripe or PayPal:** not available for a Yemen-based merchant; a Saudi entity would favor
   local gateways anyway.

## Decision
`PaymentGateway` interface with two implementations: `ManualTransferGateway` (P1) and
`MoyasarGateway` (P2). Both feed the same post-payment action (entitlements, subscription, ledger,
notifications).

## Consequences
- **Positive:** launch is not blocked by gateway approval.
- **Negative:** finance staff workload for transfer confirmations, mitigated by a fast review UI
  (J6 in under 2 minutes).
