# Infrastructure and operations

## 1. Production topology (launch)
- **One VPS** (4–8 vCPU, 8–16 GB RAM, 160+ GB NVMe) running Docker Compose with the `prod`
  profile:
  - `caddy` (TLS from Cloudflare origin cert, reverse proxy)
  - `web` (Next.js standalone)
  - `api` (PHP-FPM plus nginx, or FrankenPHP/Octane once tested)
  - `horizon` (queue workers)
  - `scheduler`
  - `postgres`
  - `redis`
  - `meilisearch`
  - `clamav` (optional)
- **Start size:** 8 GB RAM. Upgrade to 16 GB when Meilisearch holds the full `pages` index with
  embeddings (watch memory in S04 and S05).
- **Cloudflare:** DNS, proxy, CDN cache for static assets and public pages, WAF managed rules,
  Turnstile for forms, and an origin certificate.
- **Cloudflare R2:** buckets `huruf-public` (covers and public assets, behind the CDN) and
  `huruf-private` (PDFs, facsimiles, receipts, rights documents; signed URLs only), plus a separate
  `huruf-backups` bucket or account.
- **Email:** a transactional provider on a free or low tier (for example Resend, Brevo, or
  Mailgun), with DKIM and SPF on the domain.
- **Accounts** for hosting, domain, R2, email, Moyasar, and the app stores are opened in the
  client's name. Novixa gets delegated access.

| Item | Est. monthly (start) |
|---|---|
| VPS | US$8–20 |
| R2 (≤10 GB free, then $0.015/GB-month, free egress) | $0–3 |
| Backups | $1–3 |
| Email | $0 (free tier) |
| Cloudflare | $0 (free plan) |
| **Total** | **≈ $10–25** (NFR-COST-01) |

## 2. Environments and config
- `.env.example` in each app documents every variable. Real secrets live only on the server, in
  root-owned `.env` files with mode 600.
- **Staging:** the same compose stack with its own DB and index prefix (`stg_`), basic auth, and
  `noindex`.
- **Feature flags:** settings toggles for AI features, card payments, the English locale, and
  the portal.

## 3. CI/CD (GitHub Actions)
| Workflow | Trigger | Jobs |
|---|---|---|
| `ci.yml` | PR and push | `tools` (ruff, pytest) · `docs` (check_docs) · `api` (pint --test, phpstan, pest with Postgres and Meilisearch services) · `web` (lint, typecheck, vitest, build) |
| `e2e.yml` | push to main, nightly | Compose stack, seed, Playwright journeys J1–J8 with axe |
| `deploy.yml` | tag `v*` (manual approval) | build images, push to GHCR, SSH deploy: `docker compose pull && up -d`, migrate `--force`, `search:configure`, health check, automatic rollback to the previous tag on failure |

The `api` and `web` jobs are added when the apps are scaffolded (S00-T05/T06). E2E is added in S03.

## 4. Backups (FR-EDT-07, NFR-AVAIL-01)
- spatie/laravel-backup, scheduled from settings:
  - **frequency:** `daily`, `weekly` (default), or `monthly`;
  - **time:** default Friday 03:00 Asia/Aden;
  - **retention:** default keep 4 weekly plus 3 monthly;
  - **destination:** the R2 backups bucket.
- Contents: the Postgres dump and the private media manifest. The R2 buckets themselves get
  versioning or lifecycle rules. Meilisearch is **not** backed up; it is rebuilt from Postgres
  with `search:reindex`. An optional Meilisearch snapshot speeds up recovery.
- **Manual triggers:** a "Back up now" button in the admin (super_admin), and an automatic backup
  before each bulk import and each deploy migration.
- **Monitoring:** backup health check (age and size) with an email alert on failure.
- **Restore drill:** before each launch, restore into staging, run `search:reindex`, and check
  smoke tests. RTO target ≤ 8 h.

## 5. Monitoring and logging (NFR-OBS-01)
- Errors: Sentry (SaaS free tier) or GlitchTip (self-hosted), for both api and web.
- Uptime: Uptime Kuma or a free uptime service checking `/health`, the home page, a search query,
  and a reader page.
- Queues: the Horizon dashboard (admin only), plus alerts on failed jobs and wait time over 5 min.
- Logs: structured JSON (Laravel daily channel), 14-day retention, no PII.
- Metrics to watch weekly:
  - search p95;
  - reader API p95;
  - Meilisearch memory;
  - disk usage;
  - AI spend;
  - pending receipts older than 24 h.

## 6. Runbooks (written in S06 into this section's appendix)
- Deploy and rollback.
- Restore from backup.
- Rebuild search indexes.
- Rotate keys (app key, DB password, R2 keys, Moyasar keys).
- Meilisearch out of memory.
- Disk full.
- Moyasar webhook failures.
- Suspected scraping.
