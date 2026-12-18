# Infrastructure and operations

Covers NFR-AVAIL-01, NFR-COST-01, NFR-OBS-01, and FR-EDT-07 (`NVX-HRF-2026-SOW-03` §3.ك, §7).

## 1. Production topology
- **Single hardened VPS** (4–8 vCPU, 8–16 GB RAM, 160+ GB NVMe) running Docker Compose (`prod`
  profile):
  - `caddy` (Cloudflare origin TLS + reverse proxy)
  - `web` (Next.js standalone)
  - `api` (PHP 8.4 FPM + nginx)
  - `horizon` (queue workers for import, indexing, AI, notifications, Excel exports, backups)
  - `scheduler` (cron: embargo releases, subscription reminders, saved-search digests, backups)
  - `postgres` (PostgreSQL 18)
  - `redis` (Redis 8)
  - `meilisearch` (v1.57)
- **Container runtime packages in `api` / `horizon`:** Python 3.12 + `huruf_tools`, LibreOffice
  headless (`.doc`), and `mdbtools` (Shamela v3 `.bok`), so staff uploads in Filament work without
  external servers.
- **Cloudflare:** DNS, CDN edge cache, WAF rules, Turnstile anti-spam, and origin TLS.
- **Cloudflare R2:** `huruf-public` (covers, QR codes, signed desktop/Android app releases),
  `huruf-private` (volume PDFs, `DOCX`/`TXT`/`EPUB` downloads, facsimiles, transfer receipts,
  rights attachments), and `huruf-backups` (off-site encrypted backups).
- **Client-owned accounts (`SOW-03` §7):** VPS, domain registrar (registered in Dr. Mohammed's name
  and email), Cloudflare/R2, transactional email, optional payment gateway & WhatsApp Business, and
  Apple/Google developer accounts are opened in the client's name; Novixa configures them and sets
  spend caps at no extra fee.

## 2. CI/CD (GitHub Actions)
| Workflow | Trigger | Jobs |
|---|---|---|
| `ci.yml` | Push & PR | `guard` (no client data or `.env` tracked, bash hooks parse) · `tools` (`ruff`, `pytest` with `fonts-dejavu-core` & `mdbtools`) · `docs` (`scripts/check_docs.py`) · `api` (S00-T05) · `web` (S00-T06) |
| `e2e.yml` | `main` & nightly (from S03) | Compose stack, seed 5 sections & governorates, Playwright J1–J8 (+J9–J12 in P2) with `axe` |
| `apps-release.yml` | App release tag (S10) | Builds signed Windows & macOS `Tauri` installers and Android `Capacitor` `.apk`/`.aab` + iOS archive |
| `deploy.yml` | After CI passes on a push to `main`, or by hand (staging, §5) | Image build, streamed to the server over SSH, pre-deploy database dump, `migrate --force`, health checks, automatic rollback on failure |

## 3. Admin-configurable backups (`FR-EDT-07`, `D-006`)
- Powered by `spatie/laravel-backup` and controlled from Filament Settings:
  - **Frequency:** `daily`, `weekly` (default: Friday `03:00 Asia/Aden`), or `monthly`.
  - **Retention:** default 4 weekly + 3 monthly archives in off-site R2 (`huruf-backups`).
  - **Manual & safety triggers:** "نسخ احتياطي الآن" button in Filament, plus automatic snapshot
    before bulk imports and production migrations.
  - **Restore drill:** mandatory timed restore into clean staging + `search:reindex` before launch
    (`RTO <= 8 h`).

## 4. Monitoring, cost controls, and post-launch support
- **Observability:** Sentry / GlitchTip error tracking, Uptime Kuma (`/health`, home, search,
  reader), Horizon queue wait/failure alerts, and backup age/size alerts.
- **Cost circuit breakers:** `AiGateway` and `WhatsAppProvider` enforce daily user quotas and hard
  monthly spend ceilings configured in Filament, shutting off variable-cost calls automatically if a
  ceiling is reached.
- **Warranty & maintenance (`NVX-HRF-2026-AGR-01` Art. 12):** 6 months bug-fix warranty and 3 months
  complimentary hosting/maintenance operations from launch.

## 5. Staging on the shared Novixa VPS
Staging runs at `https://huruf-platform.novixa.dev`, on the server that also hosts mailcow and the
other Novixa sites (`D-027`). The topology in §1 stays the plan for the client's own production VPS.

| File | Role |
|---|---|
| [deploy/docker-compose.yml](../../deploy/docker-compose.yml) | The stack, and how it is isolated from the other projects |
| [deploy/.env.example](../../deploy/.env.example) | Template for the server's `.env`; secrets are generated on the first deploy |
| [deploy/nginx/huruf-platform.mailcow.conf](../../deploy/nginx/huruf-platform.mailcow.conf) | Site block for mailcow's nginx, which owns ports 80 and 443 (no `caddy` here) |
| [deploy/scripts/remote-deploy.sh](../../deploy/scripts/remote-deploy.sh) | Server side of a release: checks, backup, migrations, start, rollback |
| [.github/workflows/deploy.yml](../../.github/workflows/deploy.yml) | Builds the images and runs the script |

- **One host.** `/api/v1`, `/sanctum`, `/admin`, `/portal`, `/horizon`, and the Laravel assets go to
  `api`; everything else goes to `web`. The `*.novixa.dev` certificate does not cover
  `api.huruf-platform.novixa.dev`, so staging does not use the `api.` subdomain.
- **Images.**
  - `apps/api/Dockerfile`: `serversideup/php` (nginx + PHP-FPM on `8080`, user `www-data`). The same
    image runs `horizon`, `scheduler`, and the migrations. Python, `huruf_tools`, LibreOffice, and
    `mdbtools` (§1) join it with the import task (S02); until then they would only add weight.
  - `frontend/Dockerfile`: the public library interface (Next.js standalone on port `3000`, user
    `node`). It is what staging serves at `/`; it runs on demo data and does not call the API yet.
    `apps/web/Dockerfile` (same shape) is still built by CI.
  - CI builds both on every push. Each has a `.dockerignore` that leaves out every `.env` file.
- **Who can sign in.** Nobody yet: `/admin` and `/horizon` stay closed outside `local` until staff
  roles and 2FA ship (S01-T05).
- **First deploy.**
  1. Add the repository secrets `DEPLOY_HOST`, `DEPLOY_USER`, and `DEPLOY_SSH_KEY`.
  2. Merge to `main`: the workflow runs once CI passes (or run it by hand). It stops before changing
     anything if the server has less than 2.5 GB of memory or 10 GB of disk free (Huruf's own unused
     images are removed before measuring). Staging runs lean on the shared server: about 1 GB when
     idle, container limits up to 2.7 GB, one Horizon worker, Meilisearch indexing capped at 256 MB.
     Raise these with the server's RAM before importing the full library.
  3. Fill in storage and mail in `/opt/huruf-platform/.env`, then run the workflow again.
- **Rollback.** A failed release returns to the previous version by itself. To go back later, run the
  workflow with `tag` set to the previous `sha-…`. The server keeps only the running and the previous
  release; to go further back, revert on `main`. Migrations are not reverted, so they must stay
  compatible with the previous version; database dumps are in `/opt/huruf-platform/backups`.
- **Removing staging.** Take `huruf-platform-edge` out of mailcow's `docker-compose.override.yml`
  *before* deleting that network; otherwise mailcow's nginx fails to start the next time it is
  recreated.
