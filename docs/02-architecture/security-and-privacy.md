# Security and privacy

Targets NFR-SEC-01 (OWASP ASVS Level 2 controls) and NFR-PRIV-01 (`NVX-HRF-2026-SOW-03` §3.د, §3.ك).

## 1. Threat model (STRIDE, top items)
| Asset | Threat | Control |
|---|---|---|
| Download-restricted & registered-only works | Bulk scraping or unauthorized file download | Per-page API behind `AccessResolver`; no bulk raw-text endpoint; >300 pages/h anomaly throttling; private R2 bucket with 5-min signed URLs checking `Download(format)` and user tier; non-public pages marked `Cache-Control: private, no-store` |
| Staff & partner accounts | Credential stuffing, session hijacking | Mandatory 2FA for `/admin` staff (`FR-USR-08`); login rate limits; Argon2id hashing; strict `publisher_id` tenant scoping in `/portal` |
| Donations & Pro subscriptions | Duplicate/forged transfer receipts, replayed webhooks, sandbox spoofing | Server-side totals in integer minor units; duplicate `(bank_account_id, transfer_reference)` (`409`) and `file_sha256` receipt checks; `is_sandbox` isolation (sandbox orders never appear on `/supporters` or live revenue reports); webhook secret check + server-side payment re-fetch + unique `gateway_reference` idempotency |
| Transfer receipts & rights attachments | Personal/legal document leakage | Stored on private R2 disk only; 5-min signed URLs restricted to `finance`/`librarian`/`admin` policies; 3-year accounting retention |
| Reader personal data (history, favorites, notes) | Privacy disclosure | Strict owner-only Policies; reading history pause & clear controls; never written to application logs; JSON export and self-service account deletion |
| Public comments & donor wall notes | Spam, abuse, or XSS | Turnstile/rate limits; mandatory admin moderation on `work_comments`; global and per-work comment kill switches; escaped text rendering |
| AI & optional WhatsApp integrations | Prompt injection via book text; runaway API spend | Book passages framed strictly as data with zero tool execution; escaped markdown-lite output; per-feature and per-channel kill switches, per-user daily quotas, and hard monthly spend ceilings (`FR-AI-07`) |
| Uploaded files (Shamela DBs, Word, PDFs, receipts) | Malicious payloads or parser DoS | Magic-byte MIME sniffing, size limits, randomized storage keys, private buckets, isolated queue worker timeouts and memory caps, read-only SQLite URI mode (`?mode=ro`) when probing uploaded `.db` files |
| Infrastructure | Exposed databases or search ports | Only `80`/`443` public behind Cloudflare WAF; Postgres, Redis, Meilisearch, and local RustFS bound to internal networks / `127.0.0.1`; SSH key-only, `fail2ban`, unattended security updates |

## 2. Application controls checklist
- [ ] Sanctum SPA: `SESSION_SECURE_COOKIE=true`, `HttpOnly`, `SameSite=Lax`, exact `SANCTUM_STATEFUL_DOMAINS`, strict CORS
- [ ] CSRF protection on all state-changing routes; zero state mutations on `GET`
- [ ] Argon2id password hashing; minimum 10 characters + compromised-password check
- [ ] Laravel Policies on every model and Filament Resource; IDOR tests on every `{id}` / `{uuid}` route
- [ ] Meilisearch filter expressions compiled exclusively from validated enums/IDs (never raw user strings)
- [ ] HTML escaping everywhere; snippet HTML contains only escaped text plus `<mark>` tags
- [ ] Security headers: `HSTS`, `CSP`, `frame-ancestors 'none'` on `/admin` and `/portal`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`
- [ ] Encrypted settings for payment gateway keys and WhatsApp API credentials; zero secrets in git
- [ ] CI dependency audits (`composer audit`, `pnpm audit --prod`) and pre-launch OWASP ZAP baseline scan

## 3. Privacy & copyright governance
- **Data minimization:** search analytics store zero user IDs (daily-salted session hash, 180-day
  retention); donor thank-you wall is strictly opt-in (`is_public = false` by default).
- **Copyright workflow (`SOW-03` §3.ك, §7):** no work publishes with full text unless a verified
  `rights_records` entry exists (`FR-RGT-03`). A dedicated «بلاغ حقوق نشر» contact category alerts
  admins and switches disputed items to `metadata_only` pending review.
