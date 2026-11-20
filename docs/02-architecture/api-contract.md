# API contract (`/api/v1`)

## Conventions
- **Format.** JSON over HTTPS. Request and response field names are snake_case.
- **Pagination.** `?page=&per_page=` (max 50). Responses carry `{ data, meta: { current_page,
  per_page, total, last_page }, links }`.
- **Errors** use `application/problem+json`:
  `{ "type": "https://huruf.app/problems/<code>", "title": "...", "status": 402, "detail": "...",
  "code": "access.purchase_required", "preview": {...}, "offers": [...], "errors": {field:
  [msg]} }`. The `title`/`detail` text is Arabic when `Accept-Language: ar`.
- **Auth.** Sanctum SPA cookies. The flow is `GET /sanctum/csrf-cookie`, then `POST` with
  `X-XSRF-TOKEN`. The web app runs on `huruf.<tld>` and the API on `api.huruf.<tld>` (same
  registrable domain). Staff use the Filament session; there is no public admin API.
- **Caching.** Public GETs send `Cache-Control: public, s-maxage=300, stale-while-revalidate=600`
  and an `ETag`. Personalized or protected responses send `private, no-store`.
- **Rate limits.** `search` 60/min per IP · `auth` 10/min · `ai` per settings quota ·
  `uploads` 10/hour.
- **Types.** Shapes are defined here. `apps/web/src/lib/api/types.ts` mirrors them, and a contract
  test compares API Resource output with these examples.

## Catalog (public)
| Method and path | Purpose | Notes |
|---|---|---|
| GET `/home` | Featured collections, latest works, stats, news | Cached 10 min |
| GET `/works` | List and filter: `section, type, category, person, publisher, serial, year_from, year_to, calendar=hijri\|gregorian, language, access, sort=latest\|title\|year\|popular` | Without `q`; with `q`, use `/search` |
| GET `/works/{slug}` | Work detail | Includes `access` (the current user's decision summary), `toc_preview`, `related` |
| GET `/works/{slug}/toc` | Full TOC tree | |
| GET `/works/{slug}/pages/{seq}` | One page | Access-checked (`ReadPage`). 200 `{seq, printed_number, volume, content, footnotes, prev, next}` · 402/403 problem with `preview`, `offers` |
| GET `/works/{slug}/pages?from=&to=` | Up to 5 pages (prefetch) | Each page is checked |
| GET `/works/{slug}/search?q=` | In-book hits `[{seq, printed_number, snippet_html}]` | `SearchSnippet` |
| GET `/works/{slug}/files` | PDFs and facsimiles list | Metadata only |
| GET `/works/{slug}/files/{media}/url` | Signed URL (5 min) | `Download` or `ReadPage` |
| GET `/works/{slug}/cite?style=apa\|chicago\|bibtex\|ris&seq=` | Citation | P1 for a basic Arabic citation; P2 for all styles |
| GET `/people`, `/people/{slug}` | People list and detail (works grouped by role) | |
| GET `/publishers`, `/publishers/{slug}` | | |
| GET `/categories` (tree), `/categories/{slug}` | | |
| GET `/collections`, `/collections/{slug}` | | |
| GET `/serials/{slug}` | Serial plus issues | |
| GET `/events`, `/events/{slug}` | | |
| GET `/news`, `/news/{slug}`, `/media` | | |
| GET `/pages/{key}` | Static page | |
| GET `/plans`, `/bank-accounts` | Pricing and transfer info | |
| GET `/places`, `/places/{slug}`, `/periods` | P2 | |

### Work resource (abridged)
```json
{
  "id": 123, "slug": "تاريخ-حضرموت-السياسي", "type": "book", "section": "manuscripts_books",
  "title": "تاريخ حضرموت السياسي", "subtitle": null,
  "people": [{"slug": "...", "name": "...", "role": "author"}],
  "publisher": {"slug": "...", "name": "..."},
  "year": {"hijri": 1375, "gregorian": 1956, "text": null},
  "categories": [{"slug": "...", "name": "..."}],
  "page_count": 412, "volume_count": 2, "has_text": true, "text_matches_print": true,
  "cover_url": "https://cdn.../covers/123.webp",
  "access": {"mode": "purchase", "allowed": false, "preview_pages": [1,2,3,4,5,6,7,8,9,10],
             "offers": [{"type": "purchase", "price_minor": 500, "currency": "USD"},
                        {"type": "subscription", "plans": ["yearly-individual"]}]},
  "print_order_url": null
}
```

## Search
| Method and path | Purpose |
|---|---|
| GET `/search?q=&scope=all\|works\|pages&mode=keyword\|hybrid&{filters}&page=` | Unified search. Response: `{works: {hits, total, facets}, pages: {hits: [{work, seq, printed_number, snippet_html}], total}, query_norm}` |
| GET `/search/suggest?q=` | Max 8 suggestions `[{kind: work\|person\|category, label, slug}]` |
| POST `/search/click` | `{query_id, work_id}` for analytics (anonymous) |

## Auth and account
| Method and path | Purpose |
|---|---|
| POST `/auth/register` `{name, email, password, password_confirmation}` | Creates a user and sends verification |
| POST `/auth/login`, `/auth/logout`, `/auth/forgot-password`, `/auth/reset-password` | |
| POST `/auth/email/verification-notification` | |
| GET `/me` | Profile, roles (staff flag only), subscription summary, preferences |
| PATCH `/me` | Name, locale, preferences |
| GET `/me/library` | `{purchases, rentals, subscription, recent}` |
| GET/POST/DELETE `/me/bookmarks` | |
| GET `/me/progress`, PUT `/me/progress/{work}` `{page_seq, percent}` | |
| GET/POST/PATCH/DELETE `/me/annotations?work=` | |
| GET/POST/PATCH/DELETE `/me/lists` (P2) | |
| GET/POST/DELETE `/me/saved-searches` (P2) | |
| GET `/me/orders`, GET `/me/orders/{uuid}` | |
| GET `/me/export` | JSON export (queued; email link) |
| DELETE `/me` | Account deletion (with password confirmation) |

## Commerce
| Method and path | Purpose |
|---|---|
| POST `/orders` `{items: [{kind, work_slug?, plan_slug?, amount_minor? (donation)}], currency, coupon?}` | Creates an order. Prices are computed server-side. 201 returns the order |
| POST `/orders/{uuid}/coupon` `{code}` | Applies a coupon |
| POST `/orders/{uuid}/payments/transfer` (multipart) `{bank_account_id, transfer_reference, transfer_date, amount_minor, currency, sender_name, receipt (file)}` | 202: payment `pending_review` and order `awaiting_confirmation` |
| POST `/orders/{uuid}/payments/card` (P2) | Returns Moyasar form config or the payment URL |
| GET `/orders/{uuid}/payments/card/callback` (P2) | Return URL. Re-fetches the payment and redirects to the web result page |
| POST `/webhooks/moyasar` (P2) | Verified by secret token. Idempotent. 200 quickly; processed on the queue |
| POST `/donations` `{amount_minor, currency}` | Shortcut that creates a donation order |

## AI (P1 assist is admin-only; public in P2)
| Method and path | Purpose |
|---|---|
| POST `/ai/ask` `{question, scope?: {work_slug?, collection_slug?}}` | `{answer_html, citations: [{work, seq, printed_number, quote}], usage: {remaining_today}}`. 429 when over quota |
| POST `/ai/summarize` `{work_slug, section_id}` | Cached summary |
| POST `/ai/explain` `{work_slug, seq, term}` | Short explanation with citations |
| POST `/ai/feedback` `{answer_id, rating}` | |

## Engagement
POST `/error-reports` · POST `/book-requests` · POST `/newsletter` (double opt-in) ·
GET `/newsletter/confirm/{token}` · POST `/contact` (Turnstile token required) ·
POST `/works/{slug}/reviews` (P2).

## Internal and web-integration
- POST `{web}/api/revalidate` `{tags: [...], secret}`: called by the API after publish or update.
- GET `/health`: liveness (DB, Redis, Meilisearch). Used by uptime monitoring.

## Status codes used
200, 201, 202 (accepted for review/queue), 204, 301 (slug redirect, with `Location`), 401, 402
(payment or subscription required), 403 (forbidden or `metadata_only`), 404, 409 (state conflict,
for example a duplicate receipt), 410 (expired order), 422, 429, 503 (AI disabled or budget
exhausted).
