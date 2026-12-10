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
| `deploy.yml` | Tag `v*` | Pre-deploy backup, image build & push to GHCR, SSH deploy, `migrate --force`, `search:configure`, `/health` check, automatic rollback on failure |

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
