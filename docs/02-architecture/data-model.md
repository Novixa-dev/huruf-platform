# Data model (PostgreSQL 18)

Aligned with Final Scope v3.0 (`NVX-HRF-2026-SOW-03`), ADR-0011 (free-access library, donations &
optional Pro subscriptions), and ADR-0012 (Al-Maktaba Al-Shamela + companion PDF linking).

## Conventions
- Primary keys are `bigint` identities. Public-facing transaction records also get a `uuid`
  (`orders`) or a unique Arabic `slug`.
- Timestamps are `timestamptz`. Core catalog tables use soft deletes (`deleted_at`).
- Enums are `varchar` columns backed by PHP string enums, with PostgreSQL `CHECK` constraints on
  workflow, policy, and financial status columns.
- Money uses `*_minor int` plus `currency char(3)` (`USD`, `SAR`, `YER`). Never floats.
- Every foreign key has an index. `ON DELETE` defaults to `RESTRICT` unless noted.
- Arabic alphabetical sorting uses ICU collation (`COLLATE "ar-x-icu"`).
- `*_norm` columns store `ArabicNormalizer::searchKey()` output for deduplication and exact admin
  lookups; Meilisearch handles full-text, faceted, semantic, and cross-lingual search.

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
  works }o--o{ places : "governorates & places"
  works }o--o{ collections : curated
  works }o--o{ tags : tagged
  events }o--o{ works : produced
  rights_holders ||--o{ works : holds
  works ||--o{ rights_records : has
  access_policies }o--o| works : "governs"
  users ||--o{ orders : places
  orders ||--o{ order_items : contains
  orders ||--o{ payments : paid_by
  payments ||--o| transfer_receipts : evidence
  orders ||--o| donor_wall_entries : "opt-in thank you"
  users ||--o{ subscriptions : "optional Pro"
  plans ||--o{ subscriptions : defines
  users ||--o{ favorites : saves
  users ||--o{ reading_lists : curates
  users ||--o{ reading_history : visits
  users ||--o{ reading_progress : resumes
  users ||--o{ bookmarks : marks
  users ||--o{ annotations : writes
  works ||--o{ work_comments : receives
  works ||--o{ print_requests : "print inquiries"
  import_batches ||--o{ import_items : contains
  import_items |o--o| works : creates
```

## 1. Catalog (5 sections & pan-Yemeni governorates)
### `works`
| Column | Type | Notes |
|---|---|---|
| `id` | `bigint PK` | |
| `slug` | `varchar(200) UNIQUE` | Permanent Arabic slug; history tracked in `slug_redirects` |
| `type` | `varchar(32)` | `book, manuscript, document, thesis, research_paper, conference_paper, periodical_issue` |
| `section` | `varchar(32)` | **5 brochure sections (D-019):** `documents, manuscripts, books, theses_research, periodicals`; `CHECK` |
| `title` | `text NOT NULL` | Cleaned display text (`clean_display`) |
| `subtitle` | `text NULL` | |
| `title_norm` | `text` | `search_key(title)` for deduplication and companion-PDF matching |
| `title_en` / `abstract_en` | `text NULL` | Phase 2 bilingual metadata (`ai_suggested` until reviewed) |
| `description` | `text NULL` | Abstract / bibliographic summary |
| `language` | `char(2) default 'ar'` | |
| `year_hijri` / `year_gregorian` | `smallint NULL` | |
| `year_text` | `varchar(64) NULL` | Printed date string (e.g. «1350هـ تقريبًا») |
| `edition` | `varchar(100) NULL` | |
| `isbn` / `issn` | `varchar(24) NULL` | Exposed in Google Scholar `citation_isbn`/`citation_issn` and MARC21 |
| `shamela_book_id` | `int NULL` | Original Al-Maktaba Al-Shamela book ID when imported from Shamela (ADR-0012) |
| `publisher_id` | `FK publishers NULL` | |
| `serial_id` | `FK serials NULL` | For `periodical_issue` |
| `issue_number` / `issue_volume` | `varchar(32) NULL` | |
| `rights_holder_id` | `FK rights_holders NULL` | |
| `status` | `varchar(16)` | `draft, in_review, published, archived`; `CHECK` |
| `approved_at`, `approved_by` | `timestamptz`, `FK users` | |
| `published_at` | `timestamptz NULL` | |
| `has_text` | `bool default false` | Structured `pages` rows exist |
| `has_pdf` | `bool default false` | Companion PDF attached (linked alongside text or standalone scan) |
| `available_formats` | `jsonb default '[]'` | Cached list of attached downloadable formats (`["pdf","docx","txt","epub"]`) |
| `text_matches_print` | `bool default false` | Page numbers match the printed edition |
| `quality_score` | `smallint NULL` | Import score (`0–100`) |
| `page_count` / `volume_count` | `int` / `smallint` | Denormalized counters |
| `print_available` | `bool default false` | Enables "Request a printed copy" (`FR-ENG-07`) |
| `print_order_url` | `text NULL` | Optional external store / WhatsApp link |
| `print_contact_note` | `text NULL` | Fulfillment contact / publisher note for print requests |
| `comments_enabled` | `bool default true` | Per-work comment switch (`FR-ENG-03`) |
| `meta` | `jsonb default '{}'` | Type-specific fields validated by `WorkMetaRules` |
| `ai_suggested` | `jsonb default '{}'` | AI cataloging suggestions awaiting human review |
| `source` | `varchar(16)` | `manual, import, portal` |
| `import_item_id` | `FK import_items NULL` | |
| `popularity` | `int default 0` | Rolling 90-day read count |
| `created_by`, `updated_by` | `FK users` | |
| `timestamps`, `deleted_at` | | |

**Indexes:** `(status, section)`, `(publisher_id)`, `(serial_id, issue_number)`, `(year_gregorian)`,
`(shamela_book_id)` where not null, GIN on `meta`, and `btree text_pattern_ops` on `title_norm`.

**Type-to-section mapping (`D-019`):**
- `document` → `documents` (الوثائق)
- `manuscript` → `manuscripts` (المخطوطات)
- `book` → `books` (الكتب)
- `thesis`, `research_paper`, `conference_paper` → `theses_research` (الرسائل والبحوث العلمية)
- `periodical_issue` → `periodicals` (الصحف والمجلات)

**`meta` per type (validated by `WorkMetaRules`):**
- `thesis`: `degree` (`phd|masters|fellowship|other`), `university_id`, `college`, `supervisor`, `defense_year`
- `manuscript`: `copyist`, `copy_date_text`, `holding_library`, `shelfmark`, `folios`, `script`, `incipit`
- `document`: `issuer`, `document_number`, `document_date_text`, `document_kind` (`personal|government_political|educational|administrative|other`)
- `conference_paper` / `research_paper`: `event_id`, `journal_name`, `peer_reviewed` (`bool`), `pages_in_proceedings`
- `periodical_issue`: `issue_date`, `periodical_kind` (`daily_newspaper|peer_reviewed_journal|cultural_literary|political_intellectual|women_children`)

### `places` (Yemeni governorates, regions, and historical cities — P1 taxonomy, P2 map)
`id`, `slug UNIQUE`, `name_ar`, `name_en NULL`, `name_norm`, `kind` (`governorate, region, city, historical_site`),
`parent_id` (self FK), `iso_code` (`varchar(10) NULL`, e.g. `YE-HD`), `lat`, `lng`, `geojson_key NULL` (P2 map),
`description_ar`, `description_en NULL`, `position smallint`, `works_count int default 0`.
Pivot `place_work (place_id, work_id, relation_kind default 'subject')` PK `(place_id, work_id)`.
Seeded in `S01` with all 22 Yemeni governorates (Hadramout, Sana'a, Aden, Taiz, Marib, Shabwah,
Al-Mahrah, Socotra, Abyan, Lahij, Al-Dhale, Ibb, Dhamar, Al-Hudaydah, Hajjah, Sa'dah, Amran,
Al-Jawf, Al-Bayda, Al-Mahwit, Raymah, Amanat Al-Asimah) so works are classified and filterable by
governorate from Day 1 (`FR-CAT-13`, `D-020`).

### `people`
`id`, `slug UNIQUE`, `name`, `name_norm`, `name_variants jsonb`, `kunya_laqab text NULL`,
`birth_year_hijri`, `death_year_hijri`, `birth_year_gregorian`, `death_year_gregorian`,
`bio_ar`, `bio_en NULL`, `primary_place_id FK places NULL`, `shamela_author_id int NULL`,
`is_yemeni bool NULL`, photo via `media`, `timestamps`, `deleted_at`.

### `contributions`
`work_id FK (cascade)`, `person_id FK`, `role` (`author, editor, translator, supervisor, compiler, commentator, illustrator`), `position smallint`. PK `(work_id, person_id, role)`.

### `publishers`
`id`, `slug UNIQUE`, `name`, `name_norm`, `type` (`publisher, university, research_center, government, newspaper, association, other`), `governorate_id FK places NULL`, `country`, `city`, `website`, `is_partner bool default false`, `description`, logo via `media`, `timestamps`, `deleted_at`.

### `categories`
`id`, `parent_id` (self FK), `section varchar(32)`, `slug UNIQUE`, `name_ar`, `name_en NULL`, `position`, `works_count int`. Pivot `category_work (category_id, work_id)` PK. Seeded with the 25 brochure sub-categories across the 5 sections.

### `collections`
`id`, `slug UNIQUE`, `title_ar`, `title_en NULL`, `description_ar`, `description_en NULL`, `kind` (`collection, curated_reading_list`), `is_featured bool`, `position`, cover via `media`. Pivot `collection_work (collection_id, work_id, position, note text NULL)`.

### `tags`, `serials`, `events`, `slug_redirects`, `periods` (P2 timeline)
- `tags`: `id`, `name`, `name_norm UNIQUE`; pivot `tag_work`.
- `serials`: `id`, `slug UNIQUE`, `title`, `publisher_id`, `kind` (`newspaper, peer_reviewed_journal, cultural_magazine, political_magazine, family_magazine`), `frequency`, `issn`, `start_year`, `end_year`, `description`.
- `events`: `id`, `slug UNIQUE`, `title`, `kind` (`conference, seminar, symposium, workshop`), `start_date`, `end_date`, `place_id FK places NULL`, `place_text`, `organizer_publisher_id`, `description`; pivot `event_work`.
- `periods` (P2): `id`, `slug UNIQUE`, `name_ar`, `name_en NULL`, `start_year_gregorian`, `end_year_gregorian`, `start_year_hijri`, `end_year_hijri`, `description`; pivot `period_work`.
- `slug_redirects`: `id`, `model_type`, `from_slug`, `to_id`, `created_at` (`FR-SEO-03`).

## 2. Multi-volume text and files
- **`volumes`:** `id`, `work_id` (cascade), `number smallint`, `code varchar(16) NULL` (e.g. Shamela part label), `title NULL`, `page_count int`. UNIQUE `(work_id, number)`.
- **`pages`:** `id bigint PK`, `work_id FK (cascade)`, `volume_id FK (cascade)`, `seq int` (1..N across the work, stable across re-imports), `printed_number varchar(20) NULL`, `content text` (`clean_display`, vocalized), `footnotes text NULL`, `char_count int`, `has_facsimile bool default false`, `content_hash char(64)` (`sha256` for annotation & passage re-anchoring). UNIQUE `(work_id, seq)`; index `(volume_id, seq)`.
- **`sections` (TOC):** `id`, `work_id` (cascade), `volume_id`, `parent_id` (self, cascade), `title`, `level smallint`, `position int`, `page_seq int`. Index `(work_id, position)`.
- **Media collections (`spatie/laravel-medialibrary`):** `cover` (public disk); `pdf_volumes`, `download_docx`, `download_txt`, `download_epub`, `facsimiles`, `rights_attachments`, and `transfer_receipts` (all on private disk, served exclusively through signed short-lived URLs after policy checks).

## 3. Rights and granular free-access policies (`ADR-0011`)
- **`rights_holders`:** `id`, `name`, `kind` (`publisher, person, institution, huruf`), `holder_type`/`holder_id` (nullable polymorphic link), `contact_email`, `contact_phone`, `agreement_summary text NULL`, `timestamps`. (No commercial `payout_details` or `revenue_share_bp`; `D-016`.)
- **`rights_records`:** `id`, `work_id`, `rights_holder_id NULL`, `source_description text`, `basis` (`public_domain, author_permission, publisher_permission, institutional_agreement, huruf_owned, unknown`), `granted_at date NULL`, `expires_at date NULL`, `scope_notes text NULL`, `verified_by FK users NULL`, `verified_at timestamptz NULL`, private attachment via `media`.

### `access_policies`
| Column | Type | Notes |
|---|---|---|
| `id` | `bigint PK` | |
| `scope_type` | `varchar(20)` | `platform, section, category, collection, rights_holder, work` |
| `scope_key` | `varchar(64) NULL` | Section slug when `scope_type = 'section'`; NULL otherwise |
| `scope_id` | `bigint NULL` | Target row ID for `category, collection, rights_holder, work`; NULL for `platform`/`section` |
| `mode` | `varchar(20)` | `public` (default), `registered`, `search_only`, `metadata_only`, `institutional` (P2); `CHECK` |
| `preview_pages` | `smallint default 10` | Preview pages shown to guests when `mode = 'registered'` or `'institutional'` |
| `download_tier` | `varchar(16) default 'none'` | `none` («للعرض دون تنزيل», default), `public`, `registered`, `subscribers` |
| `allowed_formats` | `jsonb default '["pdf"]'` | Subset of `["pdf", "docx", "txt", "epub"]` permitted when `download_tier != 'none'` |
| `allow_print` | `bool default true` | Browser print from reader |
| `allow_offline` | `bool default false` | Permits PWA / Desktop / Android offline caching (`FR-APP-01`) |
| `search_visibility` | `varchar(20) default 'full_text'` | `full_text, metadata_only, registered_only, hidden` (`FR-SRCH-11`) |
| `copy_limit_chars` | `int default 2500` | Appends automatic book/page attribution beyond threshold |
| `free_after` | `date NULL` | Scheduled release date switching `mode` to `public` (`FR-ACC-05`) |
| `timestamps` | | |

UNIQUE `(scope_type, scope_id, scope_key)` with partial unique index ensuring a single `platform` row.

## 4. Financial support, Donor Wall & optional Pro subscriptions (`ADR-0008`, `ADR-0011`)
- **`plans` (optional Pro feature plans):** `id`, `slug UNIQUE`, `name_ar`, `name_en NULL`, `description_ar`, `interval` (`month, year`), `prices jsonb` (`{"USD": 500, "SAR": 1900, "YER": ...}` minor units), `quotas jsonb` (e.g. `{"ai_ask_daily": 50, "ai_summarize_daily": 30}`), `features jsonb`, `is_active bool`, `position smallint`.
- **`subscriptions`:** `id`, `user_id`, `plan_id`, `status` (`pending_payment, active, expired, cancelled`), `starts_at`, `ends_at`, `order_id`, `reminder_sent_at`.
- **`orders`:** `id`, `uuid UNIQUE`, `number` (`HRF-2026-000123`) UNIQUE, `user_id NULL` (guests may donate), `donor_email NULL`, `kind` (`donation, subscription`), `status` (`pending, awaiting_confirmation, paid, rejected, cancelled, expired, refunded`), `subtotal_minor`, `discount_minor`, `total_minor`, `currency char(3)`, `coupon_id NULL`, `payment_method` (`manual_transfer, card`), `paid_at`, `expires_at`, `meta jsonb`.
- **`order_items`:** `id`, `order_id`, `kind` (`donation, subscription`), `plan_id NULL`, `unit_price_minor`, `quantity default 1`.
- **`payments`:** `id`, `order_id`, `gateway` (`manual_transfer, sandbox_card, moyasar`), `is_sandbox bool default false`, `status` (`initiated, pending_review, paid, failed, rejected, refunded`), `amount_minor`, `currency`, `gateway_reference UNIQUE NULL`, `payload jsonb` (sanitized), `reviewed_by FK users NULL`, `reviewed_at`, `rejection_reason`.
- **`transfer_receipts`:** `id`, `payment_id UNIQUE`, `bank_account_id`, `sender_name`, `transfer_reference`, `transfer_date`, `amount_minor`, `currency`, `file_sha256 char(64)`, `notes`, private receipt via `media`. Partial UNIQUE `(bank_account_id, transfer_reference)` where payment is not `rejected`, plus index on `file_sha256` to flag duplicate receipt images (`FR-COM-03`).
- **`bank_accounts`:** `id`, `label_ar`, `channel_kind` (`bank, remittance_network, wallet`), `provider_name`, `account_name`, `account_number`, `iban NULL`, `currency`, `instructions_ar`, `is_active bool`, `position`.
- **`donor_wall_entries` (`FR-COM-13`):** `id`, `order_id UNIQUE`, `user_id NULL`, `display_name varchar(120)`, `donor_message varchar(280) NULL`, `show_amount bool default false`, `amount_minor`, `currency`, `is_public bool default false`, `is_approved bool default true`, `published_at timestamptz NULL`. Only rows with `is_public = true`, `is_approved = true`, and a `paid` non-sandbox order appear on `/supporters`.
- **`coupons`:** promo/scholarship codes for Pro subscriptions (`code UNIQUE`, `type`, `value`, `max_uses`, `used_count`, `valid_from`, `valid_to`).

## 5. Users and personal research workspace
- **`users`:** `id`, `name`, `email UNIQUE (citext)`, `phone_whatsapp varchar(24) NULL`, `email_verified_at`, `password`, `locale default 'ar'`, `two_factor_secret`, `two_factor_confirmed_at`, `publisher_id FK publishers NULL` (for `/portal` contributors), `last_login_at`, `preferences jsonb` (`reader: {font, fontSize, lineHeight, pageWidth, theme, textColor, bgColor}`, `history_paused`, `notifications: {email, in_app, web_push, app_push, whatsapp}`), `timestamps`, `deleted_at`.
- **`favorites`:** `user_id`, `work_id`, `created_at`; PK `(user_id, work_id)`.
- **`reading_progress`:** `user_id`, `work_id`, `volume_number smallint`, `page_seq int`, `percent smallint`, `updated_at`; PK `(user_id, work_id)`.
- **`reading_history`:** `id`, `user_id`, `work_id`, `last_page_seq int`, `visits_count int default 1`, `last_read_at timestamptz`; UNIQUE `(user_id, work_id)`.
- **`bookmarks`:** `id`, `user_id`, `work_id`, `page_seq`, `label NULL`, `created_at`; UNIQUE `(user_id, work_id, page_seq)`.
- **`annotations`:** `id`, `user_id`, `work_id`, `page_seq`, `kind` (`highlight, note`), `color varchar(16)`, `anchor jsonb` (`{start, end, quote, prefix, suffix, content_hash}`), `body text NULL`, `client_uuid uuid UNIQUE` (idempotent offline sync), `timestamps`.
- **`reading_lists` (P1):** `id`, `user_id`, `slug UNIQUE`, `title`, `description NULL`, `is_public bool default false`, `timestamps`; `reading_list_items (list_id, work_id, position, note)`.
- **`saved_searches` (P1):** `id`, `user_id`, `label`, `query`, `compound_rules jsonb`, `filters jsonb`, `notify bool default true`, `last_notified_at`, `timestamps`.
- **`push_subscriptions` (P2):** `id`, `user_id`, `kind` (`web_push, app_push`), `endpoint`, `keys jsonb`, `user_agent`, `timestamps`.

## 6. Engagement, comments, print requests, and CMS
- **`work_comments` (`FR-ENG-03`, P1):** `id`, `work_id`, `user_id`, `parent_id NULL`, `body text`, `status` (`pending, approved, rejected`), `likes_count int default 0`, `moderated_by FK users NULL`, `moderated_at`, `timestamps`.
- **`error_reports` (`FR-READ-10`):** `id`, `user_id NULL`, `work_id`, `page_seq`, `selection text`, `description`, `status` (`new, accepted, fixed, rejected`), `handled_by`, `timestamps`.
- **`print_requests` (`FR-ENG-07`):** `id`, `work_id`, `user_id NULL`, `requester_name`, `contact_phone`, `contact_email NULL`, `city_governorate`, `copies smallint default 1`, `notes NULL`, `status` (`new, forwarded, completed, closed`), `handled_by`, `timestamps`.
- **`book_requests`:** `id`, `user_id NULL`, `email`, `title`, `author`, `notes`, `status`, `timestamps`.
- **`newsletter_subscribers`**, **`static_pages`**, **`news_posts`** (includes `is_banner bool`, `banner_expires_at` for web/app announcements `FR-EDT-04`), and **`media_items`**.

## 7. Search, AI, and import tables
- **`search_logs`:** `id`, `query`, `query_norm`, `query_lang char(2) default 'ar'`, `filters jsonb`, `results_count int`, `clicked_work_id NULL`, `session_hash`, `created_at` (180-day retention; zero user IDs).
- **`search_synonyms`:** `id`, `terms jsonb`, `is_active bool`.
- **`ai_requests`**, **`ai_answers`**, **`ai_summaries`** (covers `section`, `work`, `term`, `person`).
- **`import_batches`** and **`import_items`**: adds `shamela_book_id int NULL` and `companion_pdf_path text NULL` on `import_items` for automatic Shamela-to-PDF linking (`ADR-0012`).

## 8. Settings (`spatie/laravel-settings` groups)
- `site`: title, slogan, contact details, social links, global `comments_enabled`, announcement bar.
- `payments`: enabled gateways (`manual_transfer`, `card`), card mode (`sandbox` | `live`), active card driver (`sandbox`, `moyasar`), encrypted gateway keys, suggested donation amounts per currency, order expiry hours.
- `ai`: per-feature switches (`ask`, `summarize`, `explain`, `person_card`, `catalog_assist`, `translate`, `cross_lingual`), per-feature audience (`public`, `registered`, `subscribers`), per-tier daily quotas, hard monthly spend ceiling (minor units), model IDs.
- `notifications`: per-channel toggles (`email`, `in_app`, `web_push`, `app_push`, `whatsapp`), encrypted WhatsApp provider credentials, monthly WhatsApp message cap.
- `backup`: frequency (`daily`, `weekly`, `monthly`), time (`03:00 Asia/Aden`), retention counts, R2 destination, alert email.
- `search`: semantic hybrid ratio, cross-lingual enabled flag, active embedder.

## Seeds
- The **5 brochure sections** and **25 brochure sub-categories** (`FR-CAT-01`, `FR-CAT-04`).
- All **22 Yemeni governorates** and major cultural/historical regions (`FR-CAT-13`).
- Staff and reader roles & permissions (`docs/01-product/roles-and-permissions.md`).
- Platform default access policy: `mode = 'public'`, `download_tier = 'none'` («متاح للجميع للعرض دون تنزيل»; `D-016`).
- Suggested donation tiers and one disabled example Pro subscription plan + one disabled remittance account template.
