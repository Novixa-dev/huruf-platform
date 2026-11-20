# Data model (PostgreSQL)

## Conventions
- Primary keys are `bigint` identities. Public-facing records also get a `uuid` (orders) or a
  unique `slug`.
- Timestamps are `timestamptz`. Most tables have `created_at`/`updated_at`; core content tables
  also have `deleted_at` (soft delete).
- Enums are `varchar` columns holding PHP backed-enum values. The allowed values are listed below,
  and a DB `CHECK` constraint enforces them for workflow and money fields.
- Money uses `*_minor int` plus `currency char(3)`.
- Every FK has an index. `ON DELETE` is `RESTRICT` unless noted.
- Arabic sorting uses the `ar` ICU collation for name columns (`COLLATE "ar-x-icu"`) where order
  matters in the admin.
- `*_norm` columns hold `search_key()` output; they are only used for exact-match lookups (dedupe,
  admin search). Meilisearch does the real searching.

## ERD (core)
```mermaid
erDiagram
  works ||--o{ contributions : has
  people ||--o{ contributions : makes
  publishers ||--o{ works : publishes
  serials ||--o{ works : "issues"
  works ||--o{ volumes : has
  volumes ||--o{ pages : has
  works ||--o{ sections : "toc"
  sections ||--o{ sections : parent
  works }o--o{ categories : classified
  works }o--o{ collections : curated
  works }o--o{ tags : tagged
  events }o--o{ works : produced
  rights_holders ||--o{ works : holds
  works ||--o{ rights_records : has
  access_policies }o--|| works : "scope work"
  users ||--o{ orders : places
  orders ||--o{ order_items : contains
  orders ||--o{ payments : paid_by
  payments ||--o| transfer_receipts : evidence
  users ||--o{ entitlements : holds
  users ||--o{ subscriptions : has
  plans ||--o{ subscriptions : defines
  order_items ||--o{ ledger_entries : posts
  users ||--o{ annotations : writes
  users ||--o{ bookmarks : saves
  users ||--o{ reading_progress : tracks
  import_batches ||--o{ import_items : contains
  import_items |o--o| works : creates
```

## 1. Catalog
### `works`
| Column | Type | Notes |
|---|---|---|
| id | bigint PK | |
| slug | varchar(200) UNIQUE | Arabic slug; history kept in `slug_redirects` |
| type | varchar(32) | `book, manuscript, document, thesis, research_paper, conference_paper, periodical_issue` |
| section | varchar(32) | Derived from type: `documents, manuscripts_books, theses_research, periodicals` |
| title | text NOT NULL | Display (clean_display) |
| subtitle | text NULL | |
| title_norm | text | search_key(title) (dedupe, admin search) |
| title_en / abstract_en | text NULL | P2 i18n, AI-suggested then reviewed |
| description | text NULL | |
| language | char(2) default 'ar' | |
| year_hijri / year_gregorian | smallint NULL | |
| year_text | varchar(64) NULL | As printed, for example «1350هـ تقريباً» |
| edition | varchar(100) NULL | |
| isbn | varchar(20) NULL | |
| publisher_id | FK publishers NULL | |
| serial_id | FK serials NULL | For `periodical_issue` |
| issue_number / issue_volume | varchar(32) NULL | |
| rights_holder_id | FK rights_holders NULL | |
| status | varchar(16) | `draft, in_review, published, archived`; CHECK |
| approved_at, approved_by | timestamptz, FK users | |
| published_at | timestamptz NULL | |
| has_text | bool default false | Text pages exist |
| text_matches_print | bool default false | Page numbering matches print |
| quality_score | smallint NULL | From import (0–100) |
| page_count / volume_count | int / smallint | Denormalized counters |
| print_order_url | text NULL | FR-ENG-07 |
| meta | jsonb default '{}' | Type-specific fields, validated per type (see below) |
| ai_suggested | jsonb default '{}' | Fields suggested by AI, pending review |
| source | varchar(16) | `manual, import, portal` |
| import_item_id | FK import_items NULL | |
| popularity | int default 0 | Reads in the last 90 days (job) |
| created_by, updated_by | FK users | |
| timestamps, deleted_at | | |

**Indexes:** `(status, section)`, `(publisher_id)`, `(serial_id, issue_number)`,
`(year_gregorian)`, and a GIN index on `meta`. `title_norm` uses `btree text_pattern_ops`.

**`meta` per type (validated by `WorkMetaRules`):**
- `thesis`: `degree` (phd|masters|other), `university_id`, `supervisor` (text), `defense_year`
- `manuscript`: `copyist`, `copy_date_text`, `holding_library`, `shelfmark`, `folios`, `script`
- `document`: `issuer`, `document_number`, `document_date_text`, `document_kind`
  (personal|government|educational|administrative|other)
- `conference_paper`: `event_id`, `pages_in_proceedings`
- `periodical_issue`: `issue_date`

### `people`
id, slug UNIQUE, name, name_norm, name_variants jsonb (array), kunya/laqab (text NULL),
birth_year_hijri, death_year_hijri, birth_year_gregorian, death_year_gregorian, bio (text),
place_id (FK places NULL, P2), is_yemeni (bool NULL), photo via media, timestamps, deleted_at.
Indexes: name_norm, a GIN index on name_variants.

### `contributions`
work_id FK (cascade), person_id FK, role (`author, editor, translator, supervisor, compiler,
commentator, illustrator`), position smallint. PK `(work_id, person_id, role)`.

### `publishers`
id, slug, name, name_norm, type (`publisher, university, research_center, government, newspaper,
other`), country, city, website, description, logo via media, timestamps, deleted_at.

### `categories`
id, parent_id (self FK), section (varchar), slug UNIQUE, name_ar, name_en NULL, position,
works_count (int, recomputed). Pivot `category_work (category_id, work_id)` PK.

### `collections`
id, slug, title, description, is_featured, position, cover via media. Pivot
`collection_work (collection_id, work_id, position)`.

### `tags`
id, name, name_norm UNIQUE. Pivot `tag_work`.

### `serials`
id, slug, title, publisher_id, kind (`newspaper, magazine, journal, bulletin`), frequency, issn,
start_year, end_year, description.

### `events`
id, slug, title, kind (`conference, seminar, symposium, workshop`), start_date, end_date,
place_text, organizer_publisher_id, description. Pivot `event_work`.

### `slug_redirects`
id, model_type, from_slug, to_id, created_at. Used for 301 redirects (FR-SEO-03).

## 2. Text
### `volumes`
id, work_id (cascade), number smallint, title NULL, page_count. UNIQUE `(work_id, number)`.

### `pages`
| Column | Type | Notes |
|---|---|---|
| id | bigint PK | |
| work_id | FK (cascade) | |
| volume_id | FK (cascade) | |
| seq | int | Order within the work (1..n), stable across re-imports |
| printed_number | varchar(16) NULL | As printed; NULL for virtual pages |
| content | text | clean_display output; with diacritics |
| footnotes | text NULL | |
| char_count | int | |
| has_facsimile | bool | |
| content_hash | char(64) | sha256 of content; used for annotation re-anchoring |

UNIQUE `(work_id, seq)`, plus an index `(volume_id, seq)`. About 1M rows; TOAST-compressed.

### `sections` (TOC)
id, work_id (cascade), volume_id, parent_id (self, cascade), title, level smallint, position int,
page_seq int (start page). Index `(work_id, position)`.

Files are stored via `media` (spatie): covers (public disk), volume PDFs and facsimiles (private
disk), receipts (private disk).

## 3. Rights and access
### `rights_holders`
id, name, kind (`publisher, person, institution, huruf`), holder_type/holder_id (polymorphic link
to publishers or people, NULL for huruf), contact_email, contact_phone, payout_details (encrypted
text), revenue_share_bp int (0–10000), notes.

### `rights_records`
id, work_id, rights_holder_id, basis (`public_domain, author_permission, publisher_permission,
institutional_agreement, huruf_owned, unknown`), granted_at date, expires_at date NULL,
scope_notes, verified_by FK users NULL, verified_at, document via media (private).
A work is "rights-verified" when a record exists with `verified_at` set and is not expired.

### `access_policies`
| Column | Type | Notes |
|---|---|---|
| id | bigint | |
| scope_type | varchar(16) | `platform, rights_holder, work` |
| scope_id | bigint NULL | NULL only for `platform` |
| mode | varchar(16) | `public, registered, subscribers, purchase, rental, preview, search_only, metadata_only, institutional` |
| preview_pages | smallint default 10 | For `preview`, and the page preview for paid modes |
| allow_download / allow_print | bool | |
| copy_limit_chars | int default 1000 | 0 means no copying |
| watermark | bool | |
| price_minor / currency | int / char(3) NULL | For purchase and rental |
| rental_days | smallint NULL | |
| plan_ids | jsonb NULL | Plans that cover this scope (`subscribers`); NULL means all active plans |
| free_after | date NULL | FR-ACC-05 |
| timestamps | | |

UNIQUE `(scope_type, scope_id)`. A partial unique index enforces a single `platform` row.

## 4. Commerce
- **`plans`:** id, slug, name_ar, name_en, audience (`individual, student, institution`), interval
  (`month, year`), price_minor, currency, features jsonb, is_active, position.
- **`subscriptions`:** id, user_id, plan_id, status (`pending_payment, active, expired,
  cancelled`), starts_at, ends_at, order_id, reminder_sent_at.
- **`orders`:** id, uuid UNIQUE, number (`HRF-2026-000123`) UNIQUE, user_id, status (`pending,
  awaiting_confirmation, paid, rejected, cancelled, expired, refunded`), subtotal_minor,
  discount_minor, total_minor, currency, coupon_id, payment_method (`bank_transfer, card`),
  paid_at, expires_at, meta jsonb.
- **`order_items`:** id, order_id, kind (`work_purchase, work_rental, subscription, donation`),
  work_id NULL, plan_id NULL, unit_price_minor, quantity, rights_holder_id NULL (snapshot),
  revenue_share_bp (snapshot).
- **`payments`:** id, order_id, gateway (`manual_transfer, moyasar`), status (`initiated,
  pending_review, paid, failed, rejected, refunded`), amount_minor, currency, gateway_reference
  UNIQUE NULL, payload jsonb (sanitized), reviewed_by, reviewed_at, rejection_reason.
- **`transfer_receipts`:** id, payment_id UNIQUE, bank_account_id, sender_name, transfer_reference,
  transfer_date, amount_minor, currency, notes, receipt via media (private). UNIQUE
  `(bank_account_id, transfer_reference)` WHERE status is not rejected; duplicates are flagged in
  the app.
- **`bank_accounts`:** id, label, bank_name, account_name, account_number, iban NULL, currency,
  instructions, is_active, position.
- **`entitlements`:** id, user_id, work_id, kind (`purchase, rental, grant`), source_type and
  source_id (order_item or manual), starts_at, ends_at NULL, revoked_at NULL. Index
  `(user_id, work_id)`.
- **`coupons`:** id, code UNIQUE (case-insensitive), type (`percent, fixed`), value, currency
  NULL, max_uses, used_count, per_user_limit, valid_from, valid_to, applies_to jsonb.
- **`ledger_entries`:** id, order_item_id NULL, payout_id NULL, account (`gross_sales,
  gateway_fees, rights_holder_payable, partner_share, platform_revenue, refunds, payout`),
  rights_holder_id NULL, amount_minor (signed), currency, occurred_at, meta. Invariant: the
  entries per order_item sum to 0. The `PostLedger` action enforces it inside its transaction,
  tests cover it, and a nightly `ledger:verify` job reports any imbalance.
- **`payouts`:** id, rights_holder_id, amount_minor, currency, period_start, period_end, status
  (`draft, paid`), reference, paid_at.
- **`institutional_licenses` (P2):** id, publisher_id (institution), email_domain, seats,
  plan_id NULL, starts_at, ends_at.

## 5. Users and personal data
- **`users`:** id, name, email UNIQUE (citext), email_verified_at, password, locale,
  two_factor_secret, two_factor_confirmed_at, last_login_at, preferences jsonb (reader, notify),
  timestamps, deleted_at.
- Tables from spatie/permission and activity_log.
- **`bookmarks`:** id, user_id, work_id, page_seq, label, created_at. UNIQUE
  `(user_id, work_id, page_seq)`.
- **`reading_progress`:** user_id, work_id, page_seq, percent, updated_at. PK
  `(user_id, work_id)`.
- **`annotations`:** id, user_id, work_id, page_seq, kind (`highlight, note`), color, anchor jsonb
  (`{start, end, quote, prefix, suffix, content_hash}`), body text NULL, timestamps.
- **`reading_lists`** (P2): id, user_id, title, description, is_public, slug.
  **`reading_list_items`:** list_id, work_id, position, note.
- **`saved_searches`** (P2): id, user_id, query, filters jsonb, notify bool, last_notified_at.
- **`notifications`**: the Laravel database notifications table.

## 6. Engagement and CMS
- **`error_reports`:** id, user_id NULL, work_id, page_seq, selection text(≤500), description,
  status (`new, accepted, fixed, rejected`), handled_by.
- **`book_requests`:** id, user_id NULL, email, title, author, notes, status.
- **`reviews`** (P2): id, user_id, work_id, rating smallint, body, status (`pending, approved,
  rejected`).
- **`newsletter_subscribers`:** id, email UNIQUE, confirmed_at, token, unsubscribed_at.
- **`static_pages`:** id, key UNIQUE, title_ar, body_ar, title_en, body_en, seo jsonb.
- **`news_posts`:** id, slug, title, excerpt, body, status, published_at, cover via media.
- **`media_items`:** id, kind (`audio, video`), title, provider (`upload, youtube, vimeo,
  soundcloud`), url, duration_s, work_id NULL, person_id NULL.

## 7. Search, AI and analytics
- **`search_logs`:** id, query, query_norm, filters jsonb, results_count, clicked_work_id NULL,
  session_hash (salted daily), created_at. Retention 180 days (FR-SRCH-09). No user_id.
- **`search_synonyms`:** id, terms jsonb (array), is_active. Synced to Meilisearch.
- **`ai_requests`:** id, user_id NULL, feature (`ask, summarize, explain, catalog_assist,
  translate`), model, input_tokens, output_tokens, cost_micros, cached bool, status, created_at.
- **`ai_answers`:** id, ai_request_id, question, answer, citations jsonb
  (`[{work_id, page_seq, quote}]`), feedback smallint NULL.
- **`ai_summaries`:** id, target_type (`section, work`), target_id, content, model,
  source_hash, created_at. UNIQUE `(target_type, target_id, source_hash)`.

## 8. Import
- **`import_batches`:** id, name, source (`cli, admin_upload`), status (`uploaded, extracting,
  review, ingesting, completed, failed`), stats jsonb, tool_version, normalizer_version,
  created_by, timestamps.
- **`import_items`:** id, batch_id, source_filename, sha256, fingerprint (search_key of the first
  5k characters, hashed), format, status (`pending, extracted, needs_review, approved, imported,
  failed, duplicate`), quality_score, hbif_path, work_id NULL, errors jsonb, warnings jsonb,
  reviewed_by, reviewed_at. UNIQUE `(batch_id, sha256)`; index on `fingerprint`.

## 9. Exploration (P2)
- **`places`:** id, slug, name, name_norm, kind (`governorate, city, region, site`), parent_id,
  lat, lng, geojson_key, description. Pivot `place_work`.
- **`periods`:** id, slug, name, start_year, end_year (Gregorian; Hijri derived), description.
  Pivot `period_work`.

## 10. Settings (spatie/laravel-settings groups)
- `site`: name, contact info, social links, footer
- `payments`: currencies, default currency, Moyasar keys (encrypted), order expiry hours
- `ai`: feature toggles, daily per-user quotas, monthly cap (minor units), models
- `backup`: frequency (`daily, weekly, monthly`), time, retention count, destination disk,
  notify email
- `search`: semantic ratio, enabled embedder

## Seeds
- Brochure category taxonomy (FR-CAT-04).
- Roles and permissions.
- Platform access policy: mode `registered`, preview 10 (decision D-005, to confirm with the client).
- One bank-account example, disabled.
- Demo works for local development only (factories).
