# System overview

## Containers
```mermaid
flowchart TB
  user([Reader / Researcher]) -->|HTTPS| cf[Cloudflare DNS · CDN · WAF · TLS]
  apps_client([PWA · Tauri Desktop · Android/iOS App]) -->|HTTPS + Offline Sync| cf
  staff([Huruf Staff & Partner Institutions]) -->|HTTPS + 2FA| cf
  cf --> web[apps/web<br/>Next.js 16<br/>public site · reader · comparison]
  cf --> api[apps/api<br/>Laravel 13 API<br/>+ Filament /admin, /portal]
  web -->|REST /api/v1<br/>server fetch: public, cached| api
  user -.->|browser fetch with Sanctum cookie:<br/>reader, personal workspace, support| api
  api --> pg[(PostgreSQL 18)]
  api --> redis[(Redis 8<br/>cache · queues · sessions)]
  api --> meili[(Meilisearch<br/>works · pages indexes<br/>hybrid & cross-lingual embeddings)]
  api --> r2[(Cloudflare R2<br/>public: covers, app installers<br/>private: PDFs, DOCX/EPUB, facsimiles, receipts)]
  api --> horizon[Horizon workers<br/>import · index · AI · notifications · backups]
  horizon --> pg
  horizon --> meili
  horizon --> r2
  horizon --> llm[LLM / embeddings APIs<br/>via AiGateway + spend cap]
  horizon --> push[Email · Web/App Push · optional WhatsApp]
  api --> gateway[PaymentGateway<br/>ManualTransfer P1 · Sandbox + Live Card P2]
  gateway -->|webhook| api
  tools[tools/huruf_tools<br/>Python CLI: Shamela .db/.bok · PDF · Word] -->|HBIF JSON + PDF links| api
  backup[(Off-site backups<br/>R2 bucket)]
  horizon --> backup
```

## Main flows

### Unified, compound, and cross-lingual search
1. The browser opens `GET /search?q=` on Next.js, rendering the RTL search shell.
2. The client calls `GET /api/v1/search` with query, compound clauses, and facets (including
   section and Yemeni governorate).
3. The API normalizes Arabic tokens via `ArabicNormalizer` (and in Phase 2 bridges non-Arabic
   queries for cross-lingual semantic retrieval), compiles whitelisted filters, and runs a
   Meilisearch multi-search across `works` and `pages`.
4. `AccessResolver` enforces per-work search-visibility and `SearchSnippet` policies, and snippets
   are re-projected onto the original vocalized Arabic text.

### Read, compare, or download a work
1. All works are free to browse and read according to their availability policy (`public` by
   default, `registered`, `search_only`, `metadata_only`, or `institutional`).
2. `GET /api/v1/works/{slug}/pages/{seq}` runs `AccessResolver::decide(user, work, ReadPage(seq))`.
   Side-by-side comparison fetches a second work through the same access-checked endpoint.
3. File downloads (`PDF`, `DOCX`, `TXT`, `EPUB`) go through `GET /api/v1/works/{slug}/files/{media}/url`,
   which checks `AccessResolver::decide(user, work, Download(format))` and issues a 5-minute signed
   R2 URL only when both the format and the user's tier are permitted ("للعرض دون تنزيل" denies
   downloads while keeping online reading open).

### Support Huruf (donations) or subscribe to optional Pro AI quotas
1. `POST /api/v1/orders` creates a `donation` (with optional `donor_wall` opt-in) or `subscription`
   (Pro AI/advanced quota plan) order. There are no book purchase or rental orders (ADR-0011).
2. **Receipt flow (Day 1):** `POST /orders/{uuid}/payments/transfer` stores the private receipt
   file, checks for duplicate `(bank_account_id, transfer_reference)` and duplicate `file_sha256`,
   and moves the payment to `pending_review`. Finance confirms in Filament via
   `ConfirmTransferPayment` in one DB transaction (publishing the opt-in donor wall entry or
   activating the Pro subscription, writing an audit entry, and queuing notifications).
3. **Card flow (Phase 2):** `POST /orders/{uuid}/payments/card` runs against `SandboxCardGateway`
   in Sandbox Mode (or the live gateway adapter such as `MoyasarGateway` once merchant credentials
   are configured in admin), verifying callbacks and webhooks via server-side re-fetch and
   idempotent `gateway_reference` checks (ADR-0008).

### Import 3,000 books (Al-Maktaba Al-Shamela, PDF, and Word)
1. `huruf_tools audit` classifies Shamela v4 SQLite (`master.db` + `<id>.db`), Shamela v3 `.bok`,
   text vs scanned PDFs, and Word (`DOCX`/`DOC`) files.
2. `huruf_tools extract` emits multi-volume HBIF JSON preserving Shamela's existing cataloging,
   volumes, printed page numbers, footnotes, and hierarchical TOC (ADR-0012).
3. `php artisan huruf:import` (or the permanent Filament import UI) ingests valid HBIF into draft
   works and links matching companion PDFs so readers get both structured text and original PDFs.

### Ask Huruf and in-reader AI helpers (Phase 2)
1. `AiGateway` checks the feature kill-switch, audience gate (`public`, `registered`,
   `subscribers`), per-user quota, and monthly budget ceiling (`FR-AI-07`).
2. «اسأل حروف» retrieves top `AiCite`-allowed passages via hybrid search, prompts the LLM strictly
   with those passages as data, validates every `[n]` citation against real work/volume/page rows,
   and explicitly refuses when no library source answers the question.

## Invariants (never break)
1. Content and download access decisions happen exclusively in `AccessResolver` on the backend.
2. All library reading and basic search are free; Pro subscriptions only expand cost-bearing or
   advanced quotas (ADR-0011).
3. The Arabic normalizer is identical across Python and PHP, enforced by shared golden fixtures and
   `NORMALIZER_VERSION`.
4. Money uses integer minor units plus an ISO 4217 currency (`USD`, `SAR`, `YER`).
5. Client originals in `data/raw/` are never modified or committed to git; prices and commercial
   documents stay outside git (`D-014`).
6. Every published work has a verified rights record, or is forced to `metadata_only` (`FR-RGT-03`).
7. Non-public content (`registered`, `institutional`, `metadata_only`) is never stored in shared
   public SSR/ISR caches.

## Environments
| Env | Where | Purpose |
|---|---|---|
| `local` | Docker Compose + local PHP, Node, and Python `.venv` | Daily development and tests |
| `staging` | Hardened VPS (isolated DB, Redis DB, and `stg_` Meilisearch indexes, `noindex`) | Weekly client demos and milestone UAT |
| `production` | Hardened VPS + Cloudflare R2 + Cloudflare CDN/WAF | Live official domain |
