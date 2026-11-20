# Sprint 03: Public site, Arabic keyword search, SEO and staging

| | |
|---|---|
| Weeks | W6–W7 |
| Goal | Readers browse and search the pilot library on a staging site the client can open |
| Stories | HRF-007, HRF-060, HRF-061, HRF-062, HRF-063, HRF-064, HRF-070, HRF-071, HRF-073 |
| Estimate | 61 h of ~70 h capacity |
| Milestone | Staging live (client preview) |

## Entry criteria
- Pilot works ingested (S02-T09); evaluation queries received (M-12) or drafted from samples.
- Domain or a staging subdomain available (M-09).

## Exit criteria
- `search:eval` meets the launch targets on the pilot set (recall@10 ≥ 0.85, spelling-variant ≥ 0.95), or the gap is recorded with a plan.
- Staging deploys from CI with one command and rolls back automatically on a failed health check.
- Lighthouse on staging: performance ≥ 90 mobile on the home and work pages.

## Tasks
- [ ] **S03-T01** Meilisearch configuration, indexing jobs and zero-downtime reindex (HRF-070) · 7 h
  - AC: `works` and `pages` indexes per `docs/02-architecture/search-and-arabic.md` §3; `php artisan search:configure`; queued indexing on publish; reindex into a new index plus swap; memory measured on the pilot (NFR-SCALE-01 projection recorded).
  - Plan:
  - Result:
- [ ] **S03-T02** Search evaluation set and `php artisan search:eval` (HRF-073) · 4 h
  - AC: `tools/search-eval/queries.ar.yaml` with typed queries; recall@10, MRR, nDCG@10 per type, p50 and p95 latency; results committed as a baseline.
  - Plan:
  - Result:
- [ ] **S03-T03** Home page and section landings (HRF-060) · 6 h
  - AC: sections, featured collections, latest works, counters; ISR with tags; Arabic copy; axe clean.
  - Plan:
  - Result:
- [ ] **S03-T04** Search API and UI: Arabic keyword search with facets, suggestions and snippets (HRF-071) · 10 h
  - AC: multi-search over works and pages; facets (section, category, type, century, language, access); suggestions under 100 ms; snippets re-projected onto the original text with `<mark>`; denied hits keep metadata and show the access card; Pest and Playwright tests.
  - Plan:
  - Result:
- [ ] **S03-T05** Library listing with filters and sort (HRF-061) · 6 h
  - AC: URL-driven filters; server-rendered; pagination; empty states.
  - Plan:
  - Result:
- [ ] **S03-T06** Work page (HRF-062) · 8 h
  - AC: metadata, contributors, TOC preview, access card, related works, cite, share, QR, print link; JSON-LD Book; Playwright screenshot review.
  - Plan:
  - Result:
- [ ] **S03-T07** Person, publisher, category, collection, serial and event pages (HRF-063) · 7 h
  - AC: shared list and detail patterns; JSON-LD where it applies; tests.
  - Plan:
  - Result:
- [ ] **S03-T08** SEO: metadata, JSON-LD, sitemaps, robots, slug redirects, ISR revalidation hook (HRF-064) · 5 h
  - AC: sitemap index split by type; 301 on slug change; revalidation webhook signed; Lighthouse SEO 100.
  - Plan:
  - Result:
- [ ] **S03-T09** Staging environment and deploy pipeline (HRF-007) · 8 h
  - AC: VPS hardened (SSH keys, firewall, unattended upgrades); Cloudflare DNS, CDN and WAF; R2 buckets; compose prod profile; `deploy.yml` with health check and automatic rollback; secrets only in the server env and GitHub secrets.
  - Plan:
  - Result:
- [ ] **S03-T10** Sprint review and staging preview for the client · 1 h
  - Result:

## Client this sprint
- Open the staging site and send feedback; confirm the domain (M-09).
- Texts for static pages (M-10) by W8.

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
