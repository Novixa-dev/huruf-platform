# Access control and commerce

Covers FR-ACC-01..07, FR-COM-01..12 and FR-RGT-03.

## 1. Concepts
- **Access policy:** how a scope (the platform, a rights holder, or a work) is made available.
  Its fields are listed in `data-model.md` §3.
- **Effective policy:** the work's own policy, or else its rights holder's policy, or else the
  platform default. It is overridden to `metadata_only` when rights are unverified (FR-RGT-03). It
  switches to `public` after `free_after` (FR-ACC-05).
- **Grant:** a reason a user may access a work. Grants come from:
  - the mode itself (public, or registered with a logged-in user);
  - an active subscription covering the work;
  - an entitlement (purchase, rental, or grant);
  - an institutional license (P2);
  - a staff bypass.

## 2. AccessResolver
```php
final class AccessResolver {
    public function decide(?User $user, Work $work, Capability $cap): Decision;
}
// Capability: ViewMetadata | SearchSnippet | ReadPage(int $seq) | Download | Print | AiCite
// Decision: allowed(bool), reason(AccessReason enum), preview(?Preview{allowedSeqs, offers}), watermark(bool), copyLimit(int)
```

### Decision table (after the effective policy is computed)
| Mode | ViewMetadata | SearchSnippet | ReadPage(seq) | Download / Print | AiCite |
|---|---|---|---|---|---|
| public | ✓ | ✓ | ✓ | per `allow_*` | ✓ |
| registered | ✓ | ✓ | user ✓ / guest: preview pages only | user and `allow_*` | user ✓ |
| subscribers | ✓ | ✓ | grant ✓ / else preview | grant and `allow_*` | grant ✓ / else title only |
| purchase / rental | ✓ | ✓ | grant ✓ / else preview | grant and `allow_*` | grant ✓ / else title only |
| preview | ✓ | ✓ | seq ≤ preview_pages | ✗ | title only |
| search_only | ✓ | ✓ (snippet ≤ 160 chars) | ✗ | ✗ | title only |
| metadata_only | ✓ | ✗ | ✗ | ✗ | ✗ |
| institutional (P2) | ✓ | ✓ | license ✓ / else preview | license and `allow_*` | license ✓ |

- **Staff:** `content.read_any` allows everything except Download, which needs `allow_download` or
  an admin.
- **Offers** in a denied decision: the purchase price and/or the plans covering the work.

### Implementation notes
- Load policies for many works in one query (search results, lists).
- Memoize per request only.
- Subscription check: an active subscription with `ends_at > now()` whose plan is in
  `policy.plan_ids` (or `plan_ids` is NULL).
- Entitlement check: `(user_id, work_id)` not revoked, and `ends_at` null or in the future.
- **Tests:** a full matrix, with each mode against guest, user, subscriber, entitled user, staff,
  expired rental, and unverified rights.

## 3. Content protection (FR-READ-09, FR-ACC-04)
- Reader pages are served one at a time (plus at most 5 for prefetch). There is no bulk text
  endpoint.
- The copy event handler allows `copy_limit_chars`. Beyond that it truncates and appends a
  citation (client-side; best effort).
- PDFs and facsimiles go through signed R2 URLs (5 min). When `watermark` is on, PDFs are stamped
  per user on the fly (cached per user and file for 24 h) with the user email and order number.
- Bulk-scraping detection: an unusual per-user page rate (more than 300 pages/hour) throttles and
  alerts.

## 4. Orders
- **Server-side pricing:** item prices come from the work policy or the plan in the order
  currency. A coupon is applied server-side, and the total cannot go below 0.
- **Order states:**
  ```mermaid
  stateDiagram-v2
    [*] --> pending
    pending --> awaiting_confirmation: receipt uploaded
    pending --> paid: card paid
    pending --> expired: expires_at passed
    pending --> cancelled: user/admin cancel
    awaiting_confirmation --> paid: finance confirms
    awaiting_confirmation --> rejected: finance rejects (reason)
    rejected --> awaiting_confirmation: new receipt uploaded
    paid --> refunded: admin refund
  ```
- **Expiry:** orders expire after 72 h by default (setting). Expiry does not apply while
  `awaiting_confirmation`.

## 5. Bank transfer (P1)
1. The checkout shows the active `bank_accounts` for the order currency (bank, account name and
   number, IBAN, instructions) plus the order number to write as the transfer note.
2. The user submits the receipt file (jpg, png, webp, pdf; ≤5 MB; sniffed), the reference, date,
   amount, and sender name.
3. Validation:
   - the amount equals the order total (or a mismatch flag is set for finance);
   - a duplicate `(bank_account_id, transfer_reference)` across non-rejected receipts gives 409,
     with a message asking the user to contact support.
4. Finance review screen: the receipt viewer (signed URL), the order, the user's history, and the
   Confirm and Reject (with reason) buttons.
5. Confirming runs `ConfirmTransferPayment` in one DB transaction:
   - payment `paid`, order `paid`;
   - entitlements created or the subscription activated (`starts_at = now`, `ends_at = +interval`);
   - ledger posted;
   - audit entry;
   - after commit: notifications (email plus in-app) and a cache bust for that user.
6. Rejecting moves the payment to `rejected` and the order to `rejected`, and notifies the user
   with the reason and a "re-upload" link.

## 6. Card payments with Moyasar (P2; needs a Saudi CR and bank account)
- Moyasar requires a valid Saudi commercial registration (or a freelance licence) and a Saudi bank
  account linked to it. It reviews the site and its policies before going live. The terms, refund,
  and privacy pages must exist (FR-EDT-03).
- **Flow:**
  1. `POST /orders/{uuid}/payments/card` creates a `payments` row (`initiated`) and returns the
     Moyasar form configuration (publishable key, amount in halalas, currency SAR,
     `callback_url`, metadata `{order_uuid, payment_id}`).
  2. The browser completes 3DS.
  3. The callback, and separately the webhook, call `FetchMoyasarPayment`. It re-fetches the
     payment by ID with the secret key and checks:
     - `status == paid`;
     - the amount equals `payments.amount_minor`;
     - the currency matches;
     - `metadata.order_uuid` matches.

     It then runs `MarkCardPaymentPaid`, which shares its post-payment steps with the transfer
     confirmation.
  4. **Idempotency:** `gateway_reference` is unique, and the second call is a no-op.
- **Webhooks:** verified by the secret token configured in the Moyasar dashboard. The handler
  returns 2xx fast and processes on the queue. Replays are logged.
- **Refunds:** an admin action calls the Moyasar refund API and then reverses the ledger.
- **Currency:** card payments in SAR. Transfer prices may be set in USD, SAR, or YER per plan or
  work; no automatic FX.

## 7. Subscriptions (FR-COM-05)
- Activation happens when payment is confirmed. Renewal is a new order; there is no auto-charge in
  P1. Tokenized recurring billing may be considered with Moyasar in a later phase.
- Daily jobs:
  - `subscriptions:remind` sends a reminder 7 days before `ends_at`;
  - `subscriptions:expire` marks expired ones;
  - `rentals:expire` handles rentals.

## 8. Ledger and revenue shares (FR-COM-11/12)
For each paid order item of kind work_purchase or work_rental (amounts are minor units, in the item
currency):
```
gross_sales            -total
gateway_fees           +fee                (card only, when known)
rights_holder_payable  +round((total-fee) × revenue_share_bp / 10000)
partner_share          +round((total-fee-holder) × partner_bp / 10000)   (only if the partner setting is active)
platform_revenue       +remainder          (balances the item to zero)
```
- **Subscriptions and donations:** `gross_sales` against `platform_revenue` (P1). Distributing
  subscription revenue by reads is a P2 option (decision pending: Q-12).
- **Payouts:** a `payout` entry debits `rights_holder_payable`. Payable equals the sum of credits
  minus payouts.
- **Reconciliation:** finance report totals must equal ledger sums. A test covers this.

## 9. Notifications
| Event | Channels |
|---|---|
| Receipt received | user email and in-app; finance in-app plus a daily digest email |
| Confirmed or rejected | user email and in-app |
| Subscription expiring | user email (−7 days) |
| Expired | user in-app |
| Rights expiring | librarian, 30 days before |
