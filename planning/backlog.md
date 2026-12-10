# Product backlog

Aligned with Final Scope v3.0 (`NVX-HRF-2026-SOW-03`).

## Column legend
| Column | Meaning |
|---|---|
| ID | `HRF-NNN` (stable; never renumbered; retired Proposal v2.0 stories are `~~struck~~` and marked `deferred`) |
| Path | Approved contract path is `I` (Integrated: P1 + P2); historical `SLI`/`LI` markers preserved |
| Est | AI-assisted engineering hours |
| Status | `todo` · `doing` · `done` · `deferred` |

Every story lists the FR/NFR IDs it satisfies (see `docs/01-product/prd.md`). Active stories map
to a sprint file under `planning/sprints/`.

## E01: Foundation and developer experience
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-001 | Repository, docs, and Claude Code operating system (CLAUDE.md, rules, agents, skills, hooks, tracking) | NFR-MAINT-01 | P1 | SLI | S00 | 8 | done |
| HRF-002 | Python `huruf_tools`: Arabic normalizer with golden fixtures, corpus audit, Shamela/DOCX/TXT/PDF extraction to HBIF, schema, tests | FR-SRCH-02, FR-IMP-01, FR-IMP-02, FR-IMP-03 | P1 | SLI | S00 | 12 | done |
| HRF-003 | Local services (compose), Makefile, `.gitattributes`, CI for tools and docs integrity | NFR-MAINT-01, NFR-OBS-01 | P1 | SLI | S00 | 3 | done |
| HRF-004 | Scaffold `apps/api`: Laravel 13, Filament 5, Pest, Larastan, Pint, Sanctum, Scout, Horizon, Boost; CI job | NFR-MAINT-01 | P1 | SLI | S00 | 6 | todo |
| HRF-005 | Scaffold `apps/web`: Next.js 16, TS, Tailwind v4, shadcn/ui, next-intl, Vitest, Playwright; CI job | NFR-MAINT-01, FR-I18N-01 | P1 | SLI | S00 | 5 | todo |
| HRF-006 | Requirements baseline alignment (`SOW-03`); Week 1 sample audit (`b01-sample` across Shamela, PDF, Word) and client sample review | FR-IMP-01, FR-IMP-06 | P1 | SLI | S00 | 4 | todo |
| HRF-007 | Staging environment and deploy pipeline (VPS, Cloudflare, R2, compose prod profile, deploy workflow) | NFR-AVAIL-01, NFR-COST-01 | P1 | SLI | S03 | 8 | todo |

## E02: Design system and UX
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-010 | Official Huruf green/heritage tokens (D-026), Arabic typography, RTL foundation, core components, layout shells (header with search, footer) | FR-I18N-01, NFR-A11Y-01, NFR-I18N-01 | P1 | SLI | S01 | 14 | todo |
| HRF-011 | Coded prototypes of home (5 sections), listing, work, reader, and support/subscription pages approved by the client (M1) | NFR-I18N-01 | P1 | SLI | S01 | 8 | todo |

## E03: Identity and administration
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-020 | Frictionless reader/researcher Auth API (register, login, verify, reset) with Sanctum SPA, plus web auth pages | FR-USR-01 | P1 | SLI | S01 | 8 | todo |
| HRF-021 | Granular staff roles & permissions, policies, mandatory staff 2FA, Filament RTL admin shell, sensitive-action audit log | FR-USR-08, FR-EDT-01, FR-EDT-06 | P1 | SLI | S01 | 8 | todo |
| HRF-022 | Account profile, saved reader & notification channel preferences, JSON data export, account deletion | FR-USR-02, FR-USR-07, NFR-PRIV-01 | P1 | SLI | S05 | 5 | todo |

## E04: Catalog and CMS
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-030 | Catalog schema and models: typed works across the **5 brochure sections** (D-019), **Yemeni governorates & regions (`places`)** (D-020), people, contributions, publishers/institutions, 25 brochure categories, collections/curated lists, tags, serials, events, slug redirects | FR-CAT-01, FR-CAT-02, FR-CAT-03, FR-CAT-04, FR-CAT-05, FR-CAT-06, FR-CAT-07, FR-CAT-10, FR-CAT-13, FR-SEO-03 | P1 | SLI | S01 | 11 | todo |
| HRF-031 | Multi-volume text schema (volumes, pages, TOC sections) and multi-format media library (`PDF`, `DOCX`, `TXT`, `EPUB`, facsimiles, covers) on R2/RustFS | FR-CAT-08, FR-CAT-09 | P1 | SLI | S01 | 5 | todo |
| HRF-032 | Filament catalog resources (type-aware work form, 5 sections, governorates, people, publishers, category tree, collections & curated reading lists, serials, events, tags) | FR-CAT-01, FR-CAT-02, FR-CAT-03, FR-CAT-04, FR-CAT-05, FR-CAT-06, FR-CAT-07, FR-CAT-10, FR-CAT-13 | P1 | SLI | S02 | 14 | todo |
| HRF-033 | Editorial workflow and review queue (`draft` → `in_review` → `published` → `archived`) | FR-EDT-02, FR-CAT-12 | P1 | SLI | S02 | 6 | todo |
| HRF-034 | CMS: static pages, platform news & web/app announcements, audio & video media items | FR-EDT-03, FR-EDT-04, FR-EDT-05 | P1 | SLI | S05 | 6 | todo |
| HRF-035 | Typed system settings: site identity, cost-feature switches/quotas/monthly caps, payment method toggles & accounts, notification channels, backups, search | FR-EDT-07 | P1 | SLI | S02 | 5 | todo |
| HRF-036 | Admin analytics & Excel (`.xlsx`) exports: content by section/governorate, reading stats, top & **zero-result searches**, donations & Pro subscriptions | FR-EDT-08, FR-COM-10 | P1 | SLI | S05 | 6 | todo |

## E05: Rights
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-040 | Rights holders and per-work rights registry (source, permission basis, private attachments, availability scope, verification, expiry alerts) | FR-RGT-01, FR-RGT-02 | P1 | SLI | S02 | 5 | todo |

## E06: Import (Al-Maktaba Al-Shamela, PDF, and Word)
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-050 | Document extractor hardening: DOC via LibreOffice, HTML, EPUB, metadata sheet mapping, encodings, reversed-PDF repairs, real-sample fixes | FR-IMP-02 | P1 | SLI | S02 | 8 | todo |
| HRF-051 | `huruf:import` ingest command (`--dry-run`, idempotency, dedupe, authority matching, companion PDF attachment), PHP normalizer port and golden parity tests | FR-IMP-04, FR-SRCH-02 | P1 | SLI | S02 | 10 | todo |
| HRF-052 | Permanent admin import UI in Filament: upload Shamela/Word/PDF batches, inspect quality & companion PDF links, review, approve, re-process | FR-IMP-05 | P1 | SLI | S02 | 8 | todo |
| HRF-053 | Pilot batch `b02-pilot` (300 books) end to end, with QA report and client summary | FR-IMP-06 | P1 | SLI | S02 | 5 | todo |
| HRF-054 | Bulk import, part 1 (batches up to ~1,800 books), QA samples, companion PDF linking, and Thursday client reports | FR-IMP-06 | P1 | SLI | S04 | 7 | todo |
| HRF-055 | Bulk import, part 2 (remainder to 3,000 books), final reconciliation, and client exceptions report | FR-IMP-06 | P1 | SLI | S05 | 7 | todo |
| ~~HRF-056~~ | ~~OCR pipeline tooling for non-text scanned material~~ (Out of contract scope per `SOW-03` §7 / D-022; non-text scans catalogued as PDF/facsimile works unless OCR is separately agreed) | FR-IMP-07 | P2 | I | S07 | 0 | deferred |
| HRF-057 | **Al-Maktaba Al-Shamela importer & companion PDF linker**: native Shamela v4 SQLite (`master.db` + `<id>.db`) and v3 `.bok` extraction preserving cataloging, volumes, printed pages, footnotes, and TOC, plus matching PDFs to text works | FR-IMP-08 | P1 | I | S02 | 10 | todo |

## E07: Public site, SEO, and academic interoperability
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-060 | Home page, the 5 section landings, and governorate browse pages | FR-CAT-05, FR-CAT-13, FR-EXP-04 | P1 | SLI | S03 | 7 | todo |
| HRF-061 | Library listing with faceted filters (section, category, governorate, person, publisher, year, format, availability) and sort | FR-SRCH-03, FR-CAT-13 | P1 | SLI | S03 | 6 | todo |
| HRF-062 | Work page: bibliographic display, TOC preview, free read & multi-format download menu, academic cite/share, printable QR code, print-copy request, related works | FR-CAT-11, FR-READ-11, FR-ENG-06, FR-ENG-07 | P1 | SLI | S03 | 8 | todo |
| HRF-063 | Person, publisher/institution, category, governorate, collection/curated reading list, serial, and event pages | FR-CAT-02, FR-CAT-03, FR-CAT-04, FR-CAT-05, FR-CAT-06, FR-CAT-07, FR-CAT-13 | P1 | SLI | S03 | 7 | todo |
| HRF-064 | SEO & academic metadata: Schema.org JSON-LD, **Google Scholar `citation_*` & Dublin Core meta tags**, MARC21/DC work metadata endpoints, split XML sitemaps, `robots.txt`, `301` slug redirects, ISR revalidation | FR-SEO-01, FR-SEO-02, FR-SEO-03, FR-SEO-04 | P1 | SLI | S03 | 6 | todo |

## E08: Search
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-070 | Meilisearch configuration (Arabic tokenization incl. `الـ`, `works` & `pages` indexes, governorate & search-visibility filters), queued indexing, zero-downtime swap | FR-SRCH-01, FR-SRCH-02, FR-SRCH-11, NFR-SCALE-01 | P1 | SLI | S03 | 7 | todo |
| HRF-071 | Unified search API and UI: works & direct page hits, facets (section, category, governorate, author, publisher, year), instant suggestions, vocalized snippet re-projection, admin search-visibility enforcement | FR-SRCH-01, FR-SRCH-03, FR-SRCH-05, FR-SRCH-06, FR-SRCH-11 | P1 | SLI | S03 | 10 | todo |
| HRF-072 | In-book search with direct jump-to-page and match highlighting | FR-SRCH-04, FR-READ-04 | P1 | SLI | S04 | 3 | todo |
| HRF-073 | Arabic search evaluation set (including `الـ`, spelling, governorate, and conceptual queries) and `php artisan search:eval` | FR-SRCH-02, NFR-PERF-02 | P1 | SLI | S03 | 4 | todo |
| HRF-074 | Hybrid semantic search ("search by meaning"): embedder evaluation, page embeddings, semantic related works | FR-SRCH-07, FR-AI-02, FR-AI-05 | P1 | LI | S04 | 8 | todo |
| HRF-075 | Anonymized search analytics (top & **zero-result** queries) and synonyms admin | FR-SRCH-09, FR-SRCH-10 | P1 | SLI | S05 | 4 | todo |
| HRF-076 | Advanced compound query builder (exact phrase, exclusion, field restriction) and scoped search (work, collection, category, governorate) | FR-SRCH-08 | P1 | I | S03 | 4 | todo |
| HRF-077 | **Cross-lingual semantic search** («البحث بلغة أخرى»): queries in English/other languages retrieve matching Arabic works and passages | FR-SRCH-12 | P2 | I | S07 | 8 | todo |

## E09: Reader
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-080 | Reader core: page API, TOC tree, RTL keyboard/swipe navigation, **full account-synced customization (font, size, colors/theme, page width, line spacing)**, automatic resume, passage deep-link citations & sharing (WhatsApp/social/email) | FR-READ-01, FR-READ-02, FR-READ-03, FR-READ-05, FR-READ-11 | P1 | SLI | S04 | 15 | todo |
| HRF-081 | Synced bookmarks, stop positions, multi-color highlights, and private notes (with quote+offset re-anchoring) | FR-READ-05, FR-READ-06 | P1 | SLI | S04 | 6 | todo |
| HRF-082 | High-res PDF, manuscript & document viewer (side-by-side text + facsimile), signed URLs, and per-format/per-tier download controls (`PDF`, `DOCX`, `TXT`, `EPUB`) | FR-READ-07, FR-READ-09, FR-ACC-04 | P1 | SLI | S04 | 6 | todo |
| HRF-083 | In-reader "Report a text error" from selection, wired to the editorial correction queue | FR-READ-10, FR-ENG-01 | P1 | SLI | S05 | 3 | todo |
| HRF-084 | In-reader Arabic read-aloud («قراءة صوتية») with play/pause, speed, and continuous page advance | FR-READ-08 | P1 | I | S04 | 3 | todo |
| HRF-085 | **Side-by-side text comparison** («المقارنة بين نصّين جنبًا إلى جنب») inside the reader for researchers | FR-READ-12 | P1 | I | S05 | 5 | todo |

## E10: Researcher workspace & bibliographic export
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-090 | Personal research library: **favorites**, last read position, **personal reading history** (with clear/pause controls), bookmarks, highlights/notes, support & Pro subscription status | FR-USR-03 | P1 | SLI | S04 | 5 | todo |
| HRF-091 | Personal reading lists (private or shareable URL) and editorial curated reading lists | FR-USR-04, FR-CAT-05 | P1 | I | S04 | 4 | todo |
| HRF-092 | Saved searches (including compound rules) and new-match digest alerts | FR-USR-05 | P1 | I | S05 | 4 | todo |
| HRF-093 | Academic citation formatter & bibliographic catalog export (`APA`, `Chicago`, `MLA`, Arabic traditional, `BibTeX`, `RIS`, `MARC21 XML/JSON`, `Dublin Core XML`) | FR-USR-06, FR-READ-11, FR-SEO-04 | P1 | I | S05 | 5 | todo |

## E11: Access and availability governance
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-100 | `AccessResolver` for the free-library model (`public`, `registered`, `search_only`, `metadata_only`, `institutional`), multi-format/per-tier download & offline gates, search-visibility rules, and full matrix tests (incl. unverified rights) | FR-ACC-01, FR-ACC-03, FR-ACC-04, FR-ACC-07, FR-RGT-03 | P1 | SLI | S04 | 8 | todo |
| HRF-101 | Granular policy admin (platform, section, category, collection, rights holder, single work; bulk apply) plus `free_after` daily job | FR-ACC-02, FR-ACC-05 | P1 | SLI | S04 | 5 | todo |
| HRF-102 | Institutional access by verified academic/partner email domain | FR-ACC-06 | P2 | I | S08 | 4 | todo |

## E12: Financial support, donor wall & optional Pro subscriptions (receipt payment)
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-110 | Admin-managed optional **Pro subscription plans** (for cost-bearing AI/pro quotas only; core library stays free), lifecycle jobs (activate, 7-day reminder, expire), and `/pricing` | FR-COM-01, FR-COM-05 | P1 | LI | S05 | 6 | todo |
| HRF-111 | Dedicated **Support & Donations** flow (`/support-huruf`, preset or custom amounts), **Public Donor Thank-You Wall** (`/supporters` opt-in), Pro subscription checkout, and promo codes | FR-COM-02, FR-COM-06, FR-COM-07, FR-COM-13 | P1 | SLI | S05 | 8 | todo |
| HRF-112 | **Payment by receipt**: bank/remittance method management, transfer reference & private receipt upload, **duplicate-receipt detection**, finance confirmation queue (`ConfirmTransferPayment`), and notifications | FR-COM-03, FR-COM-04, FR-ENG-08 | P1 | SLI | S05 | 10 | todo |
| HRF-113 | Pro quota activation, donor wall publishing on confirmation, cancellations/refunds, and support/subscription reconciliation log | FR-COM-05, FR-COM-09, FR-COM-10 | P1 | SLI | S05 | 4 | todo |

## E13: Electronic card payments (Sandbox Mode + live gateway adapter)
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-120 | Provider-agnostic card checkout (`PaymentGateway`): **`SandboxCardGateway` tested end-to-end** plus live `MoyasarGateway` adapter (3DS callback, verified webhook, server re-fetch, idempotency, admin on/off & sandbox/live switch) | FR-COM-08 | P2 | LI | S07 | 10 | todo |
| HRF-121 | Gateway readiness pack (Arabic terms, privacy, support/refund pages, and zero-code admin credentials activation guide for when the client opens a merchant account) | FR-COM-08, FR-EDT-03 | P2 | LI | S07 | 2 | todo |

## E14: Partner institutions portal (royalty stories retired per SOW v3.0)
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| ~~HRF-130~~ | ~~Publisher revenue shares, royalty split ledger, and payouts~~ (Retired in `SOW-03` §5 / D-016: all books are free) | FR-COM-11, FR-COM-12 | P2 | I | S08 | 0 | deferred |
| HRF-131 | **Partner & Contributing Institutions Portal** (Filament `/portal`: institutional submission of works/files for editorial review + read/impact statistics) | FR-PRT-01 | P2 | I | S08 | 9 | todo |
| ~~HRF-132~~ | ~~Publisher commercial sales and earnings dashboard~~ (Retired in `SOW-03` §5 / D-016; non-commercial read stats included in HRF-131) | FR-PRT-02 | P2 | I | S08 | 0 | deferred |

## E15: Artificial Intelligence
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-140 | `AiGateway` & cost governance: per-feature kill switches, audience gates (`public`/`registered`/`subscribers`), per-user quotas, hard monthly spend ceiling, and usage dashboard | FR-AI-07 | P1 | LI | S04 | 6 | todo |
| HRF-141 | Admin AI cataloging assistant (metadata extraction, category/governorate & keyword suggestions, abstract drafting) | FR-AI-01 | P1 | LI | S05 | 5 | todo |
| HRF-142 | **«اسأل حروف» (Ask Huruf)**: citation-grounded RAG answering from library pages with work/volume/page links and explicit refusal when no source exists, plus evaluation suite | FR-AI-03 | P2 | I | S07 | 14 | todo |
| HRF-143 | In-reader AI helpers: summarize chapter/paper, explain term, introduce historical figure («التعريف بعلَم»), cached per target | FR-AI-04 | P2 | I | S07 | 6 | todo |
| HRF-144 | AI-assisted English title/abstract translation with editorial review | FR-AI-06 | P2 | I | S08 | 3 | todo |

## E16: Internationalization
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-150 | English UI (`/en`), translatable catalog/taxonomy fields, language switcher, and `hreflang` SEO | FR-I18N-02 | P2 | I | S08 | 14 | todo |

## E17: Yemeni exploration
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-160 | Interactive **Map of Yemen and its governorates** + historical places gazetteer | FR-EXP-01 | P2 | I | S09 | 8 | todo |
| HRF-161 | Yemeni historical periods and interactive **Historical Timeline** | FR-EXP-02 | P2 | I | S09 | 5 | todo |
| HRF-162 | **People and Places Dictionary** («معجم الأعلام والأماكن») cross-linking scholars, locations, and works | FR-EXP-03 | P2 | I | S09 | 5 | todo |

## E18: Community engagement and notifications
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-170 | Print-copy request flow, missing-book requests, newsletter (double opt-in), Turnstile contact/copyright form, Email + In-App notifications & announcements | FR-ENG-02, FR-ENG-04, FR-ENG-05, FR-ENG-07, FR-ENG-08 | P1 | SLI | S05 | 7 | todo |
| HRF-171 | **Moderated comments and reactions on works** with admin approval queue and global/per-work enable/disable switches | FR-ENG-03 | P1 | I | S05 | 4 | todo |
| HRF-172 | **Extended notification channels**: Browser Web Push, App Push, and optional **WhatsApp Business** provider with per-channel admin toggles, budget caps, and user preferences | FR-ENG-09 | P2 | I | S09 | 7 | todo |

## E19: Applications and offline access
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-180 | **Installable PWA** (mobile & desktop) with **offline reading for permitted works**, reconnect sync of annotations/progress, and **offline storage manager** | FR-APP-01 | P2 | I | S10 | 9 | todo |
| HRF-181 | **Apple App Store and Google Play Store** builds (`Capacitor` wrapper), signing, and bilingual store listings under client accounts | FR-APP-02 | P2 | I | S10 | 7 | todo |
| HRF-182 | **Direct-download Desktop app (Windows & macOS via `Tauri`) and direct-download Android `.apk`** hosted on `/apps` with offline sync | FR-APP-03 | P2 | I | S10 | 8 | todo |

## E20: Quality, launch, training, and handover
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-190 | Phase 1 hardening: E2E J1–J8, mobile 4G & weak-network performance, OWASP security review & ZAP scan, monitoring, runbooks | NFR-PERF-01, NFR-PERF-02, NFR-PERF-03, NFR-SEC-01, NFR-A11Y-01, NFR-OBS-01 | P1 | SLI | S06 | 16 | todo |
| HRF-191 | Phase 1 launch: official domain deploy, UAT sign-off, staff training sessions 1–3, launch docs | NFR-AVAIL-01 | P1 | SLI | S06 | 10 | todo |
| HRF-192 | Phase 2 hardening & final delivery: E2E J9–J12, full regression, security & performance verification, training sessions 4–6, walkthrough videos, user guide, handover | NFR-PERF-01, NFR-SEC-01, NFR-A11Y-01 | P2 | I | S10 | 14 | todo |
| HRF-193 | Admin-configurable scheduled backups and pre-launch restore drill | FR-EDT-07, NFR-AVAIL-01 | P1 | SLI | S06 | 3 | todo |
| HRF-194 | Post-Phase-1 launch refinements and client feedback | NFR-MAINT-01 | P2 | LI | S07 | 10 | todo |

---

## Inbox (future ideas outside SOW v3.0; triage only by separate agreement)
- Optional OCR / digitization pass for non-text scanned manuscripts and historical documents
  (explicitly outside `SOW-03` §7 unless separately agreed after corpus inspection).
- Light Arabic stem field (`text_stem`) for `pages` if `search:eval` reveals broken-plural gaps
  that hybrid embeddings and synonyms do not cover (requires an ADR).
- OAI-PMH 2.0 harvesting endpoint exposing the MARC21 / Dublin Core exports (`FR-SEO-04`) directly
  to university harvesters.
- Automatic footnote separation heuristic for unstyled legacy Word/TXT imports (Shamela footnotes
  are already structured).
- Reusable white-label heritage library packaging for future standalone institutional contracts.
