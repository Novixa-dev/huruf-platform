# Access governance, financial support, and payments

Covers FR-ACC-01..07, FR-COM-01..10, FR-COM-13, FR-RGT-03, ADR-0008, and ADR-0011.

## 1. Free-library access model (`ADR-0011`, `D-016`)
All content in Huruf is **100% free** to browse, read, and search according to editorial rights and
admin policies. There are **no paid book purchases, no book rentals, and no publisher royalty splits**.

- **Policy scopes (most specific wins):**
  1. `work` (`access_policies.scope_type = 'work'`)
  2. `collection` (highest-priority policy if a work belongs to a restricted collection)
  3. `category` (nearest ancestor category with an explicit policy)
  4. `section` (`documents`, `manuscripts`, `books`, `theses_research`, `periodicals`)
  5. `rights_holder`
  6. `platform` default (`mode = 'public'`, `download_tier = 'none'`, `search_visibility = 'full_text'`)
- **Overrides:**
  - If the work has no verified, non-expired `rights_records` row, the effective mode is forced to
    `metadata_only` (`FR-RGT-03`).
  - If `free_after <= today()`, a restricted `registered` or `institutional` mode automatically
    becomes `public` (`FR-ACC-05`).

## 2. `AccessResolver`
```php
final class AccessResolver
{
    public function decide(?User $user, Work $work, Capability $cap): Decision;
}
// Capability:
//   ViewMetadata
//   SearchSnippet
//   ReadPage(int $seq)
//   Download(DownloadFormat $format)   // pdf | docx | txt | epub
//   CacheOffline
//   AiCite
```

### Decision matrix (after effective policy & rights verification)
| Effective mode | `ViewMetadata` | `SearchSnippet` | `ReadPage(seq)` | `Download(fmt)` | `CacheOffline` | `AiCite` |
|---|---|---|---|---|---|---|
| `public` | ✓ | per `search_visibility` | ✓ | if `fmt` in `allowed_formats` & user meets `download_tier` | if `allow_offline` | ✓ |
| `registered` | ✓ | guest: if `search_visibility = full_text`; user: ✓ | user: ✓ / guest: `seq <= preview_pages` + sign-in prompt | signed-in user meeting `download_tier` & `fmt` | user & `allow_offline` | user: ✓ / guest: title only |
| `search_only` | ✓ | ✓ (`<= 160` chars) | ✗ (shows availability note) | ✗ | ✗ | title only |
| `metadata_only` | if `search_visibility != hidden` | ✗ | ✗ | ✗ | ✗ | ✗ |
| `institutional` (P2) | ✓ | ✓ | domain-verified user: ✓ / else `seq <= preview_pages` | domain user & `fmt` permitted | domain user & `allow_offline` | domain user: ✓ |

- **`download_tier` values:**
  - `none` («للعرض دون تنزيل» — platform default): online reading works normally, file downloads
    are disabled.
  - `public`: anyone may download formats listed in `allowed_formats` (where the file exists on the
    work).
  - `registered`: any signed-in reader may download permitted formats.
  - `subscribers`: active Pro subscribers (or staff) may download permitted formats.
- **Staff bypass:** `content.read_any` permits reading and reviewing drafts/restricted works; bulk
  or restricted file downloads still require `allow_download` or `admin`/`librarian`.
- **Anti-scraping:** reader pages are served one page at a time (plus up to 5 pages prefetch); no
  bulk raw-text dump endpoint exists; >300 pages/hour from one IP/session triggers rate throttling
  and alerting.

## 3. Cost-bearing feature gates (`FR-AI-07`, `FR-EDT-07`, `D-017`)
Features with variable external cost (`ask`, `summarize`, `explain`, `person_card`, `cross_lingual`,
`whatsapp_notifications`) are governed by `FeatureGate`:
1. **Master toggle:** instant admin kill-switch (`enabled = true|false`).
2. **Monthly spend ceiling:** hard monthly budget in minor units; exceeding it disables live calls
   automatically (`503`) and alerts admins.
3. **Audience selector:** `public` (everyone), `registered` (free accounts), or `subscribers` (Pro
   plan holders only).
4. **Per-user daily/monthly quota:** base free quota vs boosted Pro plan quota (`plans.quotas`).

## 4. Donations, Donor Wall & optional Pro subscriptions
### Order kinds & state machine
Orders only contain `donation` or `subscription` items (`D-016`, `D-017`).
```mermaid
stateDiagram-v2
  [*] --> pending
  pending --> awaiting_confirmation: receipt uploaded
  pending --> paid: card paid (Sandbox or Live)
  pending --> expired: expires_at passed
  pending --> cancelled: user or admin cancel
  awaiting_confirmation --> paid: finance confirms
  awaiting_confirmation --> rejected: finance rejects (with reason)
  rejected --> awaiting_confirmation: replacement receipt uploaded
  paid --> refunded: admin refund
```

### Support & Public Donor Thank-You Wall (`FR-COM-07`, `FR-COM-13`)
- `/support-huruf` offers admin-configured suggested tiers (e.g. per `USD` / `SAR` / `YER`) or any
  custom free amount above a minimum. Guests and signed-in users can donate.
- Donors see an explicit opt-in checkbox: «إظهار اسمي في صفحة شكر الداعمين» (`is_public = false` by
  default), with a custom display name (or «فاعل خير» / anonymous) and optional short note.
- Upon payment confirmation (and only for non-sandbox orders), opted-in entries appear on
  `/supporters`; finance/admin can hide or edit abusive text at any time.

### Payment by receipt (`ManualTransferGateway` — live from Day 1, `FR-COM-03/04`)
1. Checkout lists active `bank_accounts` (banks, Yemeni/regional remittance networks, wallets)
   enabled in admin settings, with copyable account details and instructions.
2. Payer uploads the receipt image/PDF (`jpg`, `png`, `webp`, `pdf`; `<= 5 MB`, MIME-sniffed) plus
   `transfer_reference`, `transfer_date`, `amount_minor`, and `sender_name`.
3. **Duplicate detection:**
   - matching `(bank_account_id, transfer_reference)` on any non-rejected receipt returns `409
     Conflict` (`receipt.duplicate_reference`);
   - matching `file_sha256` flags a prominent `duplicate_file` warning banner in the finance queue.
4. **Finance confirmation (`ConfirmTransferPayment`, single DB transaction):**
   - marks `payment` and `order` as `paid`;
   - publishes the opt-in `donor_wall_entries` row (if `donation`) or activates the `subscriptions`
     row (`starts_at = now()`, `ends_at = +interval`) and flushes user quota cache;
   - writes an immutable `activity_log` audit record;
   - dispatches receipt confirmation notifications after commit.

### Electronic card payment (`PaymentGateway` — Sandbox Mode + live adapter, `FR-COM-08`, `ADR-0008`)
- Because the client currently has no Saudi commercial registration or corporate merchant account
  (`Q-01`, `D-018`), card checkout is implemented behind `PaymentGateway` with:
  - **`SandboxCardGateway`:** full simulated 3DS challenge page, callback, signed webhook dispatch,
    failure/decline test cards, and `is_sandbox = true` tagging (sandbox payments never publish to
    the public donor wall and are filterable/excluded from real financial totals);
  - **`MoyasarGateway` (and pluggable driver registry):** complete production driver (server-side
    payment fetch verification of `status == paid`, `amount_minor`, `currency`, and
    `metadata.order_uuid`; webhook secret verification; unique `gateway_reference` idempotency).
- Switching from `sandbox` to `live` (or disabling card checkout) is a zero-code setting in
  Filament (`payments.card_enabled`, `payments.card_mode`, `payments.driver`, encrypted API keys).

## 5. Reporting (`FR-COM-10`, `FR-EDT-08`)
Finance and admin reports filter donations and Pro subscriptions by date range, payment method,
currency, and status (excluding `is_sandbox = true` by default, with a toggle to inspect sandbox
runs) and export directly to Excel (`.xlsx`).
