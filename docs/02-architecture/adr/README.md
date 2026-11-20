# Architecture Decision Records

Use `/new-adr "<title>"` to add one. Never rewrite an accepted ADR; supersede it instead.

| ADR | Title | Status |
|---|---|---|
| [0001](0001-monorepo-layout.md) | Single repository with apps/api, apps/web and tools | Accepted |
| [0002](0002-laravel-filament-backend.md) | Laravel 13 + Filament 5 for API, admin and portal | Accepted |
| [0003](0003-nextjs-frontend.md) | Next.js 16 App Router for the public site and reader | Accepted |
| [0004](0004-postgresql.md) | PostgreSQL as the system of record | Accepted |
| [0005](0005-meilisearch-hybrid-search.md) | Meilisearch for keyword and hybrid search, plus our own Arabic normalization | Accepted |
| [0006](0006-python-tools-and-hbif.md) | Python extraction tools emitting HBIF JSON; Laravel only ingests | Accepted |
| [0007](0007-sanctum-spa-auth.md) | Sanctum SPA cookie auth across subdomains | Accepted |
| [0008](0008-payment-gateway-abstraction.md) | PaymentGateway abstraction: transfer (P1), Moyasar (P2) | Accepted |
| [0009](0009-storage-and-hosting.md) | Single VPS + Cloudflare + R2 | Accepted |
| [0010](0010-ai-provider-abstraction.md) | AI provider interfaces with budgets | Accepted (embedding choice in S04) |

Template: [0000-template.md](0000-template.md)
