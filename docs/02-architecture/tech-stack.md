# Tech stack

Pinned in S00-T02 on 2026-11-20 from Packagist, npm and Docker Hub (latest stable on that day).
Composer and pnpm constraints use the caret on these versions (for example `^13.43`); the lock
files are the source of truth once the apps exist. Upgrades are deliberate and follow the
frameworks' upgrade guides.

| Layer | Choice | Pinned (S00-T02) | Why (ADR) |
|---|---|---|---|
| Monorepo | Single git repo: `apps/api`, `apps/web`, `tools/`; root Makefile; no JS monorepo tool | — | ADR-0001 |
| Runtime (api) | **PHP 8.4 required**: Pest 5, activitylog 5 and laravel-backup 10 need ^8.4 | PHP 8.4.x, Composer 2.8+ | ADR-0002 |
| Backend | Laravel 13 (skeleton `laravel/laravel` 13.11) | laravel/framework 13.43 | ADR-0002 |
| Admin | Filament 5 (Livewire 4), two panels: `/admin`, `/portal` | filament/filament 5.11, livewire 4.4 | ADR-0002 |
| Auth | Laravel Sanctum (SPA cookie auth), Fortify-style actions, 2FA for staff | laravel/sanctum 4.5 | ADR-0007 |
| Roles | spatie/laravel-permission | 8.5 | |
| Audit | spatie/laravel-activitylog | 5.1 | |
| Settings | spatie/laravel-settings plus Filament settings pages | 3.10 | |
| Files | spatie/laravel-medialibrary on S3-compatible disks (R2 in production, RustFS locally) | 11.23 | ADR-0009 |
| Backups | spatie/laravel-backup (frequency and retention from settings) | 10.5 | |
| Queues | Redis plus Laravel Horizon | laravel/horizon 5.52; image `redis:8.8.4-alpine` | |
| Search | Meilisearch, via Laravel Scout plus the meilisearch-php client for multi-search and settings | image `getmeili/meilisearch:v1.57.0`; laravel/scout 11.11; meilisearch-php 1.17 | ADR-0005 |
| Database | PostgreSQL 18 | image `postgres:18.7-alpine` | ADR-0004 |
| Tests (api) | Pest, Larastan (PHPStan), Pint | pestphp/pest 5.3, larastan 3.15, pint 1.32 | |
| AI tooling (dev) | Laravel Boost (guidelines, agent skills, MCP) | laravel/boost 2.10 | |
| Frontend | Next.js App Router, React, TypeScript strict | next 16.4, react 19.3, typescript 5.9 (7.0 is out: adopt after Next.js confirms support) | ADR-0003 |
| Styling | Tailwind CSS v4, shadcn/ui (Radix) with DirectionProvider | tailwindcss 4.3, shadcn CLI 4.23 | |
| i18n | next-intl (`ar` default, no prefix; `en` under `/en` in P2) | next-intl 4.15 | |
| Fonts | IBM Plex Sans Arabic (UI), Amiri (reading); Noto Naskh Arabic as an alternative | — | |
| Tests (web) | Vitest plus Testing Library; Playwright plus @axe-core/playwright | vitest 5.1, @playwright/test 1.65 | |
| PDF viewer | pdf.js | pdfjs-dist 6.5 | |
| Map (P2) | MapLibre GL or Leaflet with open tiles | pinned in S09 | |
| Apps (P2) | PWA (service worker) plus Capacitor | pinned in S10 | |
| Local services | Mailpit (mail), RustFS (S3) plus an aws-cli bucket job | `axllent/mailpit:v1.34.0`, `rustfs/rustfs:1.0.6`, `amazon/aws-cli:2.41.2` | D-008 |
| MCP servers | Playwright MCP, Next.js DevTools MCP, Laravel Boost MCP | @playwright/mcp 0.0.86, next-devtools-mcp 0.4.0 | |
| Import tools | Python 3.12+: python-docx, charset-normalizer, jsonschema, PyMuPDF (optional); LibreOffice headless for .doc | python-docx 1.2, charset-normalizer 3.5, jsonschema 4.26, PyMuPDF 2.1 (MuPDF 1.28) | ADR-0006 |
| Payments | Bank transfer (built in); Moyasar (P2) behind `PaymentGateway` | — | ADR-0008 |
| AI | `AiProvider` interface: an LLM (Anthropic Claude by default) and an embeddings provider chosen by evaluation | — | ADR-0010 |
| Infra | 1× VPS (Docker Compose prod profile), Cloudflare (DNS, CDN, WAF, Turnstile), R2, off-site backup bucket | — | ADR-0009 |
| CI | GitHub Actions: guards, tools, docs now; api and web from S00-T05/T06; e2e on main from S03 | actions/checkout v5, actions/setup-python v6 | |
| Monitoring | Sentry (or GlitchTip self-hosted), Uptime Kuma, Horizon metrics, backup notifications | pinned in S06 | |

## Notes from pinning
- **MinIO** community images are no longer published on Docker Hub, so local S3 uses RustFS
  (S3-compatible, Apache-2.0). Production storage is Cloudflare R2 either way (D-008).
- **PyMuPDF 2.1 / MuPDF 1.28** reorders right-to-left text by position. The PDF repairs in
  `huruf_tools` depend on that behavior and are covered by real-PDF tests.
- **TypeScript 7** (native compiler) was released; stay on 5.9 until Next.js documents support.

## Version-check commands
```bash
php -v && composer -V && (cd apps/api && composer show laravel/framework filament/filament)
node -v && pnpm -v && (cd apps/web && pnpm list next react typescript)
docker compose exec meilisearch meilisearch --version
python3 -m huruf_tools --version
npm view next version && curl -s https://repo.packagist.org/p2/laravel/framework.json | head -c 300
```
