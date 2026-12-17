# Sprint 03: Public site, 5 sections & governorates, Arabic & compound search, academic SEO, and staging

| | |
|---|---|
| Weeks | W6–W7 (`5–18 Jan 2027`) |
| Goal | Researchers browse the 5 sections and Yemeni governorates, run fast Arabic and compound searches reaching exact pages, export academic metadata, and preview Huruf live on staging |
| Stories | HRF-007, HRF-060, HRF-061, HRF-062, HRF-063, HRF-064, HRF-070, HRF-071, HRF-073, HRF-076 |
| Estimate | 67 h across the 4-engineer team |
| Milestone | Staging live (client preview of admin, public site, and search) |

## Entry criteria
- Pilot 300 works ingested (`S02-T09`); evaluation queries ready (`M-12` or drafted from pilot).
- Preferred domain or `huruf-platform.novixa.dev` subdomain configured (`M-09`, `D-027`).

## Exit criteria
- `search:eval` meets launch targets on the pilot corpus (`recall@10 >= 0.85`, spelling/definite-article variants `>= 0.95`).
- Staging deploys cleanly from CI with health checks and automatic rollback.
- Work pages emit valid Schema.org JSON-LD, Google Scholar `citation_*` tags, Dublin Core meta tags, and MARC21/DC downloads; mobile Lighthouse performance `>= 90` and SEO `100`.

## Tasks
- [ ] **S03-T01** Meilisearch configuration (`works` & `pages`, Arabic `الـ` tokenization, governorate & search-visibility filters), queued indexing, and zero-downtime swap (HRF-070) · 7 h
  - AC: indexes configured per `docs/02-architecture/search-and-arabic.md` §3; `php artisan search:configure`; zero-downtime index swap; RAM projection for 1M pages recorded.
  - Plan:
  - Result:
- [ ] **S03-T02** Arabic search evaluation set and `php artisan search:eval` (HRF-073) · 4 h
  - AC: `tools/search-eval/queries.ar.yaml` covering known-item, hamza/ta-marbuta/alef-maqsura, definite article `الـ`, governorate, and conceptual queries; reports `recall@10`, `MRR`, `nDCG@10`, and `p50`/`p95` latency.
  - Plan:
  - Result:
- [ ] **S03-T03** Home page, 5 section landings, and governorate index pages (HRF-060) · 7 h
  - AC: hero search, the 5 brochure sections with distinct heritage accents, governorate quick-browse, featured collections & curated reading lists, latest works, stats, news/announcements, and support CTA; ISR with tag revalidation; `axe` clean.
  - Plan:
  - Result:
- [ ] **S03-T04** Unified search API and UI: works & page hits, governorate/section/author/year facets, instant suggestions, vocalized snippet re-projection, and search-visibility enforcement (HRF-071) · 10 h
  - AC: multi-search across `works` and `pages`; facets match counts; suggestions `< 100 ms`; `<mark>` highlights re-projected onto original vocalized text; admin search-visibility policies honored; Pest and Playwright tests.
  - Plan:
  - Result:
- [ ] **S03-T05** Library listing with faceted filters (including governorate & format) and sort (HRF-061) · 6 h
  - AC: URL-driven SSR filters, responsive facet drawer on mobile, pagination, helpful Arabic empty states.
  - Plan:
  - Result:
- [ ] **S03-T06** Work detail page (HRF-062) · 8 h
  - AC: bibliographic metadata, contributors, governorates, TOC preview, free read CTA, policy-aware multi-format download menu (`PDF`, `DOCX`, `TXT`, `EPUB`), cite/share modal, printable QR code (`SVG`/`PNG`), print-copy request button/form (when enabled), and related works.
  - Plan:
  - Result:
- [ ] **S03-T07** Person, publisher/institution, category, governorate, collection/curated list, serial, and event pages (HRF-063) · 7 h
  - AC: consistent RTL catalog layouts, counts, filters, and JSON-LD; tests.
  - Plan:
  - Result:
- [ ] **S03-T08** SEO, Google Scholar academic meta tags, and MARC21 / Dublin Core metadata export (HRF-064) · 6 h
  - AC: split XML sitemaps, `robots.txt`, `301` slug redirects, signed ISR revalidation webhook, Highwire Press `citation_*` & Dublin Core `<meta>` tags on work pages, and MARC21 XML/JSON + Dublin Core record endpoints (`FR-SEO-04`).
  - Plan:
  - Result:
- [ ] **S03-T09** Staging environment and CI/CD deploy pipeline (HRF-007) · 8 h
  - AC: hardened VPS, Cloudflare DNS/CDN/WAF, R2 public/private/backup buckets, compose `prod` profile, `deploy.yml` with health check and automatic rollback.
  - Plan:
  - Result:
- [ ] **S03-T10** Sprint review and live staging walkthrough with Dr. Mohammed · 1 h
  - Result:
- [ ] **S03-T11** Advanced compound query builder and scoped search (HRF-076) · 4 h
  - AC: exact phrase, excluded words, and field-restricted rules (`title`, `author`, `category`, `governorate`), plus removable scope chips inside a work, collection, category, or governorate; whitelisted filter compiler with Pest tests.
  - Plan:
  - Result:

## Client this sprint
- Explore the live staging site (admin + public catalog + search) and share feedback.
- Confirm preferred official domain name (`M-09`, `Q-17`) and legal/editorial static texts (`M-10`).

## Review (filled by /sprint-review)
- Demo:
- Done / not done:
- Velocity:
- Retro:
