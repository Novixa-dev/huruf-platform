---
name: payments
description: Rules for Huruf orders, bank-transfer receipts, Moyasar card payments, webhooks, entitlements, subscriptions and the revenue ledger. Use whenever code creates or changes orders, payments, subscriptions, entitlements, coupons, ledger entries or payouts.
paths:
  - "apps/api/app/Domain/Commerce/**"
  - "apps/api/app/Http/Controllers/Api/V1/*Order*"
  - "apps/api/app/Http/Controllers/Api/V1/*Payment*"
  - "apps/api/app/Http/Controllers/Webhooks/**"
  - "apps/web/src/app/**/checkout/**"
---

# Payments and commerce

Full spec: `docs/02-architecture/access-and-commerce.md` §4–§8.

## Money
- Store `amount_minor` (int) plus `currency` (char 3: `USD`, `SAR`, `YER`).
- Never use float math. Never convert currencies silently.
- Prices are set per currency by the admin.

## State machines
Transitions happen only through Actions, and each is audited.
- **Order:**
  - `pending` → `awaiting_confirmation` (transfer receipt uploaded) → `paid` | `rejected`
  - `pending` → `paid` (card) | `expired`
  - `paid` → `refunded`
- **Payment:**
  - `initiated` → `pending_review` (transfer) | `paid` | `failed`
  - `pending_review` → `paid` | `rejected`
  - `paid` → `refunded`

## Scope (SOW v3.0 / ADR-0011)
- Orders cover **library donations** (including optional `donor_wall_entries` opt-in) and **optional
  Pro subscriptions** for cost-bearing features (such as expanded AI quotas).
- There are **no** book purchases, rentals, or publisher royalty/payout ledgers.

## Bank transfer / receipt upload (Day 1)
1. The user uploads a receipt image/PDF (private disk) with the reference, date, amount, and bank
   or remittance account.
2. Both `(bank_account_id, transfer_reference)` and `file_sha256` are checked for duplicates.
3. Finance staff confirm or reject with a reason. Confirming runs `ConfirmTransferPayment`, which
   in **one transaction**:
   - sets the payment to paid and the order to paid;
   - publishes the opt-in donor wall entry or activates the Pro subscription;
   - writes an audit log entry;
   - queues notifications.

## Card (Sandbox Mode + Moyasar adapter, P2)
1. Behind `PaymentGateway`, `SandboxCardGateway` runs end-to-end in Sandbox Mode (`is_sandbox = true`
   never publishes to the public donor wall) and `MoyasarGateway` activates via admin settings once
   a merchant account exists (ADR-0008).
2. On the callback or webhook, **re-fetch the payment from the gateway API**. Verify `status == paid`,
   `amount_minor`, and `currency`.
3. Process idempotently using `gateway_reference` (unique).

## Ledger
On each paid order item, write balanced entries: `gross_sales`, `gateway_fees` (if known),
`rights_holder_payable` (`revenue_share_bp`), `partner_share` (if a partner revenue-share setting
is active), and `platform_revenue`. They must sum to zero per item. Payouts debit
`rights_holder_payable`.

## Tests
- Every state transition has a test, including both double-submit and double-webhook.
- Amount mismatch, expired order, duplicate receipt, and rejected receipt each have a test.
- Webhook replays have a test.
