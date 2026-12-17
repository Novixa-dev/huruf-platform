# API contract (`/api/v1`)

Aligned with Final Scope v3.0 (`NVX-HRF-2026-SOW-03`).

## Conventions
- **Format:** JSON over HTTPS; `snake_case` keys.
- **Pagination:** `?page=&per_page=` (max 50) returning `{ data, meta: { current_page, per_page, total, last_page }, links }`.
- **Errors:** `application/problem+json`:
  `{ "type": "https://huruf.app/problems/<code>", "title": "...", "status": 403, "detail": "...", "code": "access.login_required", "preview": {...}, "errors": {...} }`, in Arabic by default.
  Errors that belong to no domain use `http.<name>` codes: `bad_request`, `unauthenticated`, `forbidden`, `not_found`, `method_not_allowed`, `session_expired`, `validation_failed`, `too_many_requests`, `unavailable`, `server_error`.
- **Auth:** Sanctum SPA cookies (`GET /sanctum/csrf-cookie`, then mutations with `X-XSRF-TOKEN`) across `huruf.<tld>` and `api.huruf.<tld>`. Staff use Filament sessions with mandatory 2FA.
- **Caching:** public `GET` endpoints emit `Cache-Control: public, s-maxage=300, stale-while-revalidate=600` + `ETag`. User-scoped or restricted responses emit `private, no-store`.
- **Rate limits:** `search` 60/min/IP · `auth` 10/min · `ai` per `FeatureGate` quota · `uploads` 10/hour · `reader_pages` 300/hour anomaly guard.

## Catalog and academic metadata (public)
| Method and path | Purpose | Notes |
|---|---|---|
| `GET /home` | 5 section summaries, governorate counts, featured collections & curated reading lists, latest works, counters, active announcements, news | Cached 10 min |
| `GET /works` | Filterable catalog: `section` (`documents\|manuscripts\|books\|theses_research\|periodicals`), `type`, `category`, `governorate`, `person`, `publisher`, `serial`, `format` (`pdf\|docx\|txt\|epub`), `year_from`, `year_to`, `calendar=hijri\|gregorian`, `language`, `access`, `sort=latest\|title\|year\|popular` | |
| `GET /works/{slug}` | Work detail, Scholar/bibliographic metadata, contributors, governorates, `access` summary, `toc_preview`, `related`, `print_availability`, `comments_enabled` | |
| `GET /works/{slug}/toc` | Full hierarchical TOC tree across volumes | |
| `GET /works/{slug}/pages/{seq}` | Single page (`ReadPage` checked): `{seq, printed_number, volume, content, footnotes, content_hash, prev, next}` | `401`/`403` problem+json with `preview` if sign-in or institutional access is required |
| `GET /works/{slug}/pages?from=&to=` | Up to 5 pages prefetch (each page checked by `AccessResolver`) | |
| `GET /works/{slug}/search?q=` | In-book page hits `[{seq, volume, printed_number, snippet_html}]` | |
| `GET /works/{slug}/files` | Attached files metadata (`PDF` per volume, `DOCX`, `TXT`, `EPUB`, page facsimiles) and which formats the current user may download | |
| `GET /works/{slug}/files/{media}/url` | Short-lived signed R2 URL (5 min), gated by `Download(format)` or `ReadPage` (for inline viewer) | |
| `GET /works/{slug}/cite?style=apa\|chicago\|mla\|arabic\|bibtex\|ris&seq=&quote=&with_link=1&formatted=1` | Formatted or plain-text academic citation / passage quote (`FR-READ-11`, `FR-USR-06`) | |
| `GET /works/{slug}/metadata-export?format=marc21-xml\|marc21-json\|dublin-core` | Standard library cataloging record (`FR-SEO-04`) | |
| `GET /governorates`, `GET /governorates/{slug}` | Yemeni governorates & regions with published work counts (`FR-CAT-13`) | |
| `GET /people`, `GET /people/{slug}` | People directory and profile (works grouped by role; P2 dictionary fields) | |
| `GET /publishers`, `GET /publishers/{slug}` | Publishers, universities, research centers, partner bodies | |
| `GET /categories`, `GET /categories/{slug}` | 5-section category tree and category detail | |
| `GET /collections`, `GET /collections/{slug}` | Curated collections and editorial reading lists | |
| `GET /lists/{slug}` | Public shared reading list | |
| `GET /serials`, `GET /serials/{slug}` | Newspapers and magazines with issues | |
| `GET /events`, `GET /events/{slug}` | Conferences and seminars with papers | |
| `GET /news`, `GET /news/{slug}`, `GET /announcements`, `GET /media` | News, web/app announcement banners, audio/video items | |
| `GET /pages/{key}` | CMS static pages | |
| `GET /supporters` | Confirmed opt-in Public Donor Thank-You Wall (`FR-COM-13`) | |
| `GET /plans`, `GET /payment-methods` | Optional Pro plans, suggested donation tiers, active bank/remittance accounts, and card availability (`off\|sandbox\|live`) | |
| `GET /apps` | Direct-download release manifest (`Tauri` Windows/macOS installers, Android `.apk`, versions, SHA-256 checksums, store links; P2 `FR-APP-03`) | |
| `GET /places`, `GET /places/{slug}`, `GET /periods` | Interactive Yemen Map & Historical Timeline endpoints (P2) | |

### Work resource (abridged)
```json
{
  "id": 123,
  "slug": "تاريخ-حضرموت-السياسي",
  "type": "book",
  "section": "books",
  "title": "تاريخ حضرموت السياسي",
  "subtitle": null,
  "people": [{"slug": "صلاح-البكري", "name": "صلاح البكري", "role": "author"}],
  "publisher": {"slug": "دار-الوفاق", "name": "دار الوفاق الحديثة للنشر والتوزيع"},
  "governorates": [{"slug": "حضرموت", "name": "حضرموت", "iso_code": "YE-HD"}],
  "year": {"hijri": 1375, "gregorian": 1956, "text": null},
  "categories": [{"slug": "العلوم-الإنسانية-الكتب", "name": "العلوم الإنسانية"}],
  "page_count": 412,
  "volume_count": 2,
  "has_text": true,
  "has_pdf": true,
  "text_matches_print": true,
  "cover_url": "https://cdn.../covers/123.webp",
  "access": {
    "mode": "public",
    "allowed": true,
    "download_tier": "registered",
    "downloadable_formats": ["pdf", "epub"],
    "user_can_download": false,
    "allow_offline": true
  },
  "print_availability": {"available": true, "order_url": null, "accepts_request": true},
  "comments_enabled": true
}
```

## Search (Arabic, compound, semantic, and P2 cross-lingual)
| Method and path | Purpose |
|---|---|
| `GET /search?q=&scope=all\|works\|pages&mode=keyword\|hybrid\|cross_lingual&phrase=&exclude=&in_work=&in_collection=&{facets}&page=` | Unified search returning `{works: {hits, total, facets}, pages: {hits: [{work, volume, seq, printed_number, snippet_html}], total}, query_norm}` |
| `GET /search/suggest?q=` | Instant suggestions (`<= 8` items across works, people, categories, governorates; `< 100 ms`) |
| `POST /search/click` | Anonymous search CTR telemetry (no user ID) |

## Auth and personal researcher workspace
| Method and path | Purpose |
|---|---|
| `POST /auth/register`, `POST /auth/login`, `POST /auth/logout`, `POST /auth/forgot-password`, `POST /auth/reset-password`, `POST /auth/email/verification-notification` | Authentication |
| `GET /me`, `PATCH /me` | Profile, active Pro quota summary, saved reader customization (`font, size, colors, theme, page_width, line_height`), and per-channel notification preferences |
| `GET /me/library` | Summary of `{favorites, recent_history, bookmarks_count, annotations_count, reading_lists_count, subscription}` |
| `GET/POST/DELETE /me/favorites/{work}` | Favorites (`FR-USR-03`) |
| `GET/DELETE /me/history`, `POST /me/history/pause` | Personal reading history with clear & pause controls (`FR-USR-03`) |
| `GET /me/progress`, `PUT /me/progress/{work}` `{volume_number, page_seq, percent}` | Synced stop/resume position |
| `GET/POST/DELETE /me/bookmarks` | Synced bookmarks |
| `GET/POST/PATCH/DELETE /me/annotations?work=` | Multi-color highlights and notes (supports batch `POST /me/sync` for offline app reconnect; `FR-APP-01`) |
| `GET/POST/PATCH/DELETE /me/lists` | Personal reading lists (`FR-USR-04`, P1) |
| `GET/POST/DELETE /me/saved-searches` | Saved searches and alert toggle (`FR-USR-05`, P1) |
| `POST/DELETE /me/push-subscriptions` | Browser Web Push / App Push registration (P2 `FR-ENG-09`) |
| `GET /me/orders`, `GET /me/orders/{uuid}` | User's donations and Pro subscription orders |
| `GET /me/export`, `DELETE /me` | Personal data JSON export and account deletion |

## Financial support & optional Pro subscriptions
| Method and path | Purpose |
|---|---|
| `POST /orders` `{kind: "donation"\|"subscription", plan_slug?, amount_minor?, currency, coupon?, donor_wall?: {is_public, display_name, message?}}` | Creates a donation or Pro subscription order (`201`) |
| `POST /orders/{uuid}/coupon` `{code}` | Applies promo/scholarship code to a Pro subscription order |
| `POST /orders/{uuid}/payments/transfer` (multipart) `{bank_account_id, transfer_reference, transfer_date, amount_minor, currency, sender_name, receipt}` | `202`: stores private receipt, checks duplicate reference (`409`) and duplicate file hash, sets `awaiting_confirmation` |
| `POST /orders/{uuid}/payments/card` (P2) | Initiates `SandboxCardGateway` or live card gateway session (`FR-COM-08`) |
| `GET /orders/{uuid}/payments/card/callback` (P2) | Re-fetches gateway status and redirects to confirmation view |
| `POST /webhooks/payments/{driver}` (P2) | Signed idempotent webhook (`sandbox` or `moyasar` / active driver) |

## AI research tools (governed by `FeatureGate` toggles, audience, quotas & monthly cap)
| Method and path | Purpose |
|---|---|
| `POST /ai/ask` `{question, scope?: {work_slug?, collection_slug?, governorate_slug?}}` (P2) | «اسأل حروف»: `{answer_html, refused: bool, citations: [{work, volume, seq, printed_number, quote}], usage}` (`FR-AI-03`) |
| `POST /ai/summarize` `{work_slug, section_id}` (P2) | Cached chapter/paper summary (`FR-AI-04`) |
| `POST /ai/explain` `{work_slug, seq, kind: "term"\|"person", target}` (P2) | Term explanation or historical-figure introduction («التعريف بعلَم») (`FR-AI-04`) |
| `POST /ai/feedback` `{answer_id, rating}` (P2) | Helpful / unhelpful rating |

## Engagement
- `GET /works/{slug}/comments`, `POST /works/{slug}/comments` (moderated; `403` when disabled globally or on the work; `FR-ENG-03`)
- `POST /works/{slug}/print-requests` (`FR-ENG-07`)
- `POST /error-reports` (`FR-READ-10`)
- `POST /book-requests` (`FR-ENG-02`)
- `POST /newsletter` & `GET /newsletter/confirm/{token}` (`FR-ENG-04`)
- `POST /contact` (Turnstile-protected; `FR-ENG-05`)

## Internal & health
- `POST {web}/api/revalidate` `{tags: [...], secret}` — signed ISR cache invalidation
- `GET /health` — DB, Redis, and Meilisearch readiness: `{status: ok|unavailable, checks: {database, redis, meilisearch: ok|failed}}`, `200` or `503`, never cached
