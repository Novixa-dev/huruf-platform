# Security and privacy

Targets NFR-SEC-01 (OWASP ASVS level 2 for the relevant chapters) and NFR-PRIV-01.

## 1. Threat model (STRIDE, top items)
| Asset | Threat | Control |
|---|---|---|
| Paid and protected book text | Scraping or bulk download (Information disclosure) | Per-page API with AccessResolver; no bulk endpoints; rate and anomaly limits; signed short-lived file URLs; watermarking; no protected text in SSR/ISR caches or sitemaps |
| Staff accounts | Credential stuffing, phishing (Spoofing) | Mandatory 2FA for staff; login rate limit; lockout with notification; admin on a separate path with Cloudflare WAF rules |
| Orders and payments | Fake receipts, replayed webhooks, amount tampering (Tampering) | Server-side pricing; duplicate receipt detection; human confirmation; webhook verification plus server re-fetch; idempotency keys; DB transactions; audit log |
| Receipts (images with personal data) | Leakage | Private disk, signed URLs (5 min), finance-only access, retention of 3 years (accounting) and then deletion |
| User data (reading history, notes) | Privacy breach | Owner-only policies; never in logs or analytics; export and deletion; encryption at rest on disk (VPS volume) and in backups |
| Admin actions | Repudiation | `activity_log` on every model change, plus explicit audit entries for confirmations, refunds, policy changes, and impersonation |
| AI | Prompt injection through book text; data exfiltration; cost abuse | Passages framed as data; no tools; output escaping; quotas and monthly cap; full-book extraction prompts blocked |
| Uploads (import, receipts, covers) | Malware, parser exploits | MIME sniffing, size limits, randomized names, private storage, ClamAV scan where configured, extraction in a worker with a timeout and memory limit |
| Infrastructure | Exposed services | Only 80/443 public (through Cloudflare); Postgres, Redis, and Meilisearch on a private network; SSH key-only, no root login, fail2ban; automatic security updates |

## 2. Application controls checklist
- [ ] Sanctum SPA: `SESSION_SECURE_COOKIE=true`, `SameSite=Lax`, `SANCTUM_STATEFUL_DOMAINS`
  exact, and CORS limited to the web origin with `supports_credentials`
- [ ] CSRF on all state-changing requests; no `GET` that changes state
- [ ] Password hashing with argon2id; password rules (min 10 characters, breached-password check)
- [ ] Policies on every model; `Gate::before` only for super_admin and never for content Download
- [ ] Form Requests validate every input; Meilisearch filters built from enums only
- [ ] Output escaping: Blade `{{ }}`, React by default, never `dangerouslySetInnerHTML` except the
  sanitized snippet HTML from the API (which only contains escaped text plus `<mark>`)
- [ ] Security headers at the edge and in the app: HSTS, CSP (script-src self plus Moyasar and
  Turnstile when used), frame-ancestors 'none' (the admin), Referrer-Policy
  strict-origin-when-cross-origin, Permissions-Policy
- [ ] Secrets only in `.env` or the server environment; rotation documented; payment keys and
  payout details encrypted
- [ ] Dependency audit in CI (`composer audit`, `pnpm audit --prod`), plus Dependabot or Renovate
- [ ] Error pages show no stack traces (`APP_DEBUG=false` in production); Sentry scrubs PII

## 3. Privacy (NFR-PRIV-01)
- **Data minimization:** name, email, password hash, preferences, orders, reading progress,
  bookmarks, annotations, and AI questions (anonymized after 90 days).
- **Search logs:** no user ID; a session hash salted daily; 180 days.
- **Analytics:** a privacy-friendly, cookieless tool (for example Umami self-hosted or Cloudflare
  Web Analytics).
- **User rights:** export as JSON (FR-USR-07); deletion anonymizes orders (accounting) and deletes
  everything else within 30 days, backups included as they expire.
- **Privacy policy:** in Arabic, drafted in S05 for the client's legal review. Novixa does not
  give legal advice.

## 4. Copyright workflow
- No work is published without a verified rights record unless it is `metadata_only`
  (FR-RGT-03).
- Owning a digital copy is not permission to publish it. The client confirms rights per batch
  (Q-05).
- A takedown process: a contact form category «بلاغ حقوق» reaches an admin queue. The work is
  switched to `metadata_only` within 48 h pending review.

## 5. Security testing
- A security-reviewer subagent pass on every PR touching auth, access, payments, uploads,
  webhooks, AI, or personal data.
- Before each launch (S06, S10):
  - OWASP ZAP baseline scan against staging;
  - a manual IDOR sweep;
  - a payment tampering test;
  - a webhook replay test;
  - a backup restore drill.
