# System overview

## Containers
```mermaid
flowchart TB
  user([Reader / Researcher]) -->|HTTPS| cf[Cloudflare DNS · CDN · WAF · TLS]
  staff([Huruf staff]) -->|HTTPS| cf
  cf --> web[apps/web<br/>Next.js 16<br/>public site + reader]
  cf --> api[apps/api<br/>Laravel 13 API<br/>+ Filament /admin, /portal]
  web -->|REST /api/v1<br/>server fetch: public, cached| api
  user -.->|browser fetch with Sanctum cookie:<br/>reader pages, account, checkout| api
  api --> pg[(PostgreSQL)]
  api --> redis[(Redis<br/>cache · queues · sessions)]
  api --> meili[(Meilisearch<br/>works · pages indexes<br/>hybrid embeddings)]
  api --> r2[(Cloudflare R2<br/>public: covers<br/>private: PDFs, facsimiles, receipts)]
  api --> horizon[Horizon workers<br/>import · index · AI · mail · backups]
  horizon --> pg
  horizon --> meili
  horizon --> r2
  horizon --> llm[LLM / embeddings APIs<br/>via AiProvider]
  api --> moyasar[Moyasar<br/>card payments, P2]
  moyasar -->|webhook| api
  api --> mail[Transactional email]
  tools[tools/huruf_tools<br/>Python CLI] -->|HBIF JSON| api
  backup[(Off-site backups<br/>R2 bucket / B2)] 
  horizon --> backup
```

## Main flows

### Search
1. The browser sends `GET /search?q=` to Next.js, which renders the shell.
2. The client calls `GET /api/v1/search`.
3. The API normalizes the query with `ArabicNormalizer`, builds whitelisted filters, and runs a
   multi-search on Meilisearch: `works`, plus `pages` with `distinct=work_id`, plus hybrid if
   enabled.
4. The API checks access per hit (`SearchSnippet`) and re-projects snippets onto the original text.
5. It returns results and facets.

### Read a page
1. The browser calls `GET /api/v1/works/{slug}/pages/{seq}` with its cookie.
2. `AccessResolver::decide(user, work, ReadPage(seq))` runs.
3. If allowed, the API returns the page (cached by `work:seq` for public works only).
4. If denied, it returns 402 or 403 with the preview and offers.

### Buy by transfer
1. `POST /orders` creates the order.
2. `POST /orders/{uuid}/payments/transfer` uploads the receipt; the payment becomes
   `pending_review`.
3. The finance officer confirms in Filament.
4. `ConfirmTransferPayment` runs a single transaction:
   - payment paid, order paid;
   - entitlement or subscription granted;
   - ledger entries written;
   - notifications queued.

### Publish
1. A Filament action runs `PublishWork`.
2. It checks the rights and policy, sets the status, dispatches `IndexWork` and `IndexWorkPages`,
   and calls Next.js `POST /api/revalidate` with the tags `work:<slug>` and `catalog`.

### Import
1. `huruf_tools extract` produces HBIF JSON in `data/hbif/<batch>`.
2. `php artisan huruf:import data/hbif/<batch>`, or an admin upload that runs the extractor inside
   the api container, creates the batch and items.
3. Ingest creates draft works with volumes, sections, and pages.
4. Works go to the review queue, then follow the publish flow.

### Ask Huruf (P2)
1. `POST /api/v1/ai/ask` checks the budget.
2. Retrieval runs as a hybrid search over `pages`, keeping the top 8 passages the user is allowed
   to cite.
3. The LLM is prompted with the passages as data and must cite them.
4. Citations are validated: every claim needs a passage ID.
5. The answer and citations are stored and returned.

## Invariants (never break)
1. Access decisions happen only in `AccessResolver` (backend).
2. The normalizer is identical across Python and PHP: the golden fixtures and `NORMALIZER_VERSION`
   enforce it.
3. Money is integer minor units plus a currency. Ledger entries balance per order item.
4. Client originals are never modified; imports are reproducible from `data/raw` plus the tool
   version.
5. Every published work has a verified rights record, or is `metadata_only`.
6. Protected content is never cached in shared caches, written into static pages, or put into the
   sitemap as text.

## Environments
| Env | Where | Purpose |
|---|---|---|
| local | Docker Compose plus local PHP and Node | Development |
| staging | Same VPS as prod, separate DB and indexes, behind basic auth (or a small second VPS) | Client demos and UAT |
| production | VPS plus R2 plus Cloudflare | Live |

Details: `infrastructure-and-operations.md`.
