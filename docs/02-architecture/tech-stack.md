# Tech stack

Pinned in S00-T02 on 2026-11-20 (updated 2026-12-10 for SOW v3.0 Shamela, Tauri, and notification
additions). Composer and pnpm constraints use caret ranges on these versions; lockfiles are the
source of truth once the apps are scaffolded.

| Layer | Choice | Pinned baseline | Why (ADR) |
|---|---|---|---|
| Monorepo | Single git repo: `apps/api`, `apps/web`, `tools/`; root `Makefile` and `.gitattributes` (LF) | — | ADR-0001 |
| Runtime (`api`) | **PHP 8.4 required**: Pest 5, activitylog 5, and laravel-backup 10 require `^8.4` | PHP 8.4.x, Composer 2.8+ | ADR-0002, D-010 |
| Backend | Laravel 13 (`laravel/laravel` 13.11) | `laravel/framework` 13.43 | ADR-0002 |
| Admin & portal | Filament 5 (Livewire 4), two RTL panels: `/admin` and `/portal` (P2) | `filament/filament` 5.11, `livewire` 4.4 | ADR-0002 |
| Auth | Laravel Sanctum (SPA cookie auth), Fortify-style actions, mandatory 2FA for staff | `laravel/sanctum` 4.5 | ADR-0007 |
| Roles | `spatie/laravel-permission` | 8.5 | |
| Audit | `spatie/laravel-activitylog` | 5.1 | |
| Settings | `spatie/laravel-settings` + Filament settings pages (feature switches, spend caps, gateways, channels) | 3.10 | ADR-0011 |
| Files | `spatie/laravel-medialibrary` on S3 disks (Cloudflare R2 in prod, RustFS locally) | 11.23 | ADR-0009 |
| Excel exports | Filament native exports / `openspout` (`.xlsx` reports for content, search, donations & subscriptions) | bundled with Filament 5 | |
| Backups | `spatie/laravel-backup` (admin-configurable schedule & retention) | 10.5 | D-006 |
| Queues | Redis + Laravel Horizon | `laravel/horizon` 5.52; `redis:8.8.4-alpine` | |
| Search | Meilisearch (`works` & `pages`, Arabic Charabia + `ArabicNormalizer`, hybrid & P2 cross-lingual embeddings) | `getmeili/meilisearch:v1.57.0`; `laravel/scout` 11.11; `meilisearch-php` 1.17 | ADR-0005 |
| Database | PostgreSQL 18 | `postgres:18.7-alpine` | ADR-0004 |
| Tests (`api`) | Pest 5, Larastan (PHPStan), Laravel Pint | `pestphp/pest` 5.3, `larastan` 3.15, `pint` 1.32 | |
| AI dev tooling | Laravel Boost (guidelines, schema inspection, MCP) | `laravel/boost` 2.10 | |
| Frontend | Next.js App Router, React, TypeScript strict | `next` 16.4, `react` 19.3, `typescript` 5.9 | ADR-0003 |
| Styling | Tailwind CSS v4 (`@theme` Huruf green tokens), shadcn/ui (Radix) with RTL `DirectionProvider` | `tailwindcss` 4.3, `shadcn` 4.23 | D-026 |
| i18n | `next-intl` (`ar` default without prefix; `en` under `/en` in P2) | `next-intl` 4.15 | |
| Fonts | `IBM Plex Sans Arabic` (UI), `Amiri` (default reader), `Noto Naskh Arabic` (reader option) | `next/font` | |
| Tests (`web`) | Vitest + Testing Library; Playwright + `@axe-core/playwright` | `vitest` 5.1, `@playwright/test` 1.65 | |
| PDF & facsimile | `pdf.js` (lazy-loaded) + high-res image pan/zoom | `pdfjs-dist` 6.5 | |
| Map (P2) | MapLibre GL or Leaflet with open tiles + Yemen governorates GeoJSON | pinned in S09 | |
| Client apps (P2) | Installable PWA (Service Worker + IndexedDB offline sync) + **Tauri v2** (Windows & macOS desktop) + **Capacitor** (direct Android `.apk` & Apple/Google store builds) | pinned in S10 | ADR-0013 |
| Notifications | Email (SMTP/API), Database In-App, Web Push (`laravel-notification-channels/webpush` VAPID, P2), App Push (P2), optional `WhatsAppProvider` (HTTP Cloud API / provider webhook, P2) | Web Push & WhatsApp pinned in S09 | D-025 |
| Local services | Mailpit (SMTP UI), RustFS (S3) + `aws-cli` bucket init | `axllent/mailpit:v1.34.0`, `rustfs/rustfs:1.0.6`, `amazon/aws-cli:2.41.2` | D-008 |
| MCP servers | Playwright MCP, Next.js DevTools MCP, Laravel Boost MCP | `@playwright/mcp` 0.0.86, `next-devtools-mcp` 0.4.0 | |
| Import tools | Python 3.12+: stdlib `sqlite3` (**Shamela v4 `.db`**), `mdbtools` CLI (**Shamela v3 `.bok`**), `python-docx`, `charset-normalizer`, `jsonschema`, `PyMuPDF` (PDF), LibreOffice headless (`.doc`) | `python-docx` 1.2, `charset-normalizer` 3.5, `jsonschema` 4.26, `pymupdf` 2.x | ADR-0006, ADR-0012 |
| Payments | `PaymentGateway`: `ManualTransferGateway` (receipt upload, Day 1) + `SandboxCardGateway` & `MoyasarGateway` live adapter (P2) | — | ADR-0008, ADR-0011 |
| AI | `AiGateway` (`LlmProvider` + `EmbeddingProvider`): Anthropic Claude default LLM; multilingual embedder chosen in S04 evaluation for Arabic + cross-lingual search | — | ADR-0010 |
| Infra | 1× VPS (Docker Compose `prod` profile), Cloudflare (DNS, CDN, WAF, Turnstile), Cloudflare R2 + off-site R2 backup bucket | — | ADR-0009 |
| CI | GitHub Actions: `guard`, `tools` (ruff, pytest, `mdbtools`), `docs` (`check_docs.py`); `api` & `web` added in S00-T05/T06; `e2e` in S03; desktop/Android release builders in S10 | `actions/checkout@v5`, `actions/setup-python@v6` | |
| Monitoring | Sentry (or self-hosted GlitchTip), Uptime Kuma, Horizon metrics, backup & budget alerts | pinned in S06 | |

## Notes from pinning
- **MinIO** community images are retired from Docker Hub; local S3 uses RustFS while production uses
  Cloudflare R2 (D-008).
- **PyMuPDF & presentation forms:** some PDF producers and font tables emit Arabic Presentation
  Forms (`U+FE70–U+FEFC`) and NBSP (`U+00A0`). `huruf_tools` normalizes presentation forms before
  line-direction and lam-alef repair so extraction stays deterministic across MuPDF releases and OS
  fonts.
- **Al-Maktaba Al-Shamela:** Shamela v4 uses SQLite 3 (`.db`, zero external binaries needed via
  Python's `sqlite3`); Shamela v3 `.bok` uses Jet/Access and invokes `mdb-tables`/`mdb-export` from
  `mdbtools` (`apt install mdbtools` on Ubuntu/Debian/Docker; ADR-0012).
- **TypeScript 7** is available upstream; stay on `5.9` until Next.js marks 7.x stable.
