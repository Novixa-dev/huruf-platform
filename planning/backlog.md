# Product backlog

## Column legend
| Column | Meaning |
|---|---|
| ID | `HRF-NNN` (stable; never renumbered) |
| Path | Which contract paths include the story: S = Start, L = Launch, I = Integrated |
| Est | AI-assisted engineering hours |
| Status | `todo` · `doing` · `done` · `deferred` |

Every story lists the FR/NFR IDs it satisfies (see `docs/01-product/prd.md`). Sprint files break
stories into tasks.

## E01: Foundation and developer experience
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-001 | Repository, docs, and Claude Code operating system (CLAUDE.md, rules, agents, skills, hooks, tracking) | NFR-MAINT-01 | P1 | SLI | S00 | 8 | done |
| HRF-002 | Python `huruf_tools` v0.1: Arabic normalizer with golden fixtures, corpus audit, DOCX/TXT/PDF extraction to HBIF, schema, tests | FR-SRCH-02, FR-IMP-01, FR-IMP-02, FR-IMP-03 | P1 | SLI | S00 | 10 | done |
| HRF-003 | Local services (compose), Makefile, CI for tools and docs integrity | NFR-MAINT-01, NFR-OBS-01 | P1 | SLI | S00 | 3 | done |
| HRF-004 | Scaffold `apps/api`: Laravel 13, Filament 5, Pest, Larastan, Pint, Sanctum, Scout, Horizon, Boost; CI job | NFR-MAINT-01 | P1 | SLI | S00 | 6 | todo |
| HRF-005 | Scaffold `apps/web`: Next.js 16, TS, Tailwind v4, shadcn/ui, next-intl, Vitest, Playwright; CI job | NFR-MAINT-01, FR-I18N-01 | P1 | SLI | S00 | 5 | todo |
| HRF-006 | Requirements validation with the client; sample audit (b01) and import scenario decision | FR-IMP-01, FR-IMP-06 | P1 | SLI | S00 | 4 | todo |
| HRF-007 | Staging environment and deploy pipeline (VPS, Cloudflare, R2, compose prod profile, deploy workflow) | NFR-AVAIL-01, NFR-COST-01 | P1 | SLI | S03 | 8 | todo |

## E02: Design system and UX
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-010 | Tokens, Arabic typography, RTL foundation, core components, layout shells (header with search, footer) | FR-I18N-01, NFR-A11Y-01, NFR-I18N-01 | P1 | SLI | S01 | 14 | todo |
| HRF-011 | Coded prototypes of home, listing, work, reader, and checkout approved by the client (M1) | NFR-I18N-01 | P1 | SLI | S01 | 8 | todo |

## E03: Identity and administration
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-020 | Auth API (register, login, verify, reset) with Sanctum SPA, plus the web auth pages | FR-USR-01 | P1 | SLI | S01 | 8 | todo |
| HRF-021 | Roles and permissions, policies, staff 2FA, Filament admin shell (Arabic RTL), audit log | FR-USR-08, FR-EDT-01, FR-EDT-06 | P1 | SLI | S01 | 8 | todo |
| HRF-022 | Account profile and preferences, data export, account deletion | FR-USR-02, FR-USR-07, NFR-PRIV-01 | P1 | SLI | S05 | 5 | todo |

## E04: Catalog and CMS
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-030 | Catalog schema and models (typed works with meta, people, contributions, publishers, categories, collections, tags, serials, events, slug redirects) plus brochure taxonomy seed | FR-CAT-01, FR-CAT-02, FR-CAT-03, FR-CAT-04, FR-CAT-05, FR-CAT-06, FR-CAT-07, FR-CAT-10, FR-SEO-03 | P1 | SLI | S01 | 10 | todo |
| HRF-031 | Text schema (volumes, pages, sections) and media library on R2 (RustFS locally; public and private disks) | FR-CAT-08, FR-CAT-09 | P1 | SLI | S01 | 5 | todo |
| HRF-032 | Filament catalog resources (type-aware work form, people, publishers, category tree, collections, serials, events, tags) | FR-CAT-01, FR-CAT-02, FR-CAT-03, FR-CAT-04, FR-CAT-05, FR-CAT-06, FR-CAT-07, FR-CAT-10 | P1 | SLI | S02 | 14 | todo |
| HRF-033 | Editorial workflow and review queue (submit, return, approve, publish, archive) | FR-EDT-02, FR-CAT-12 | P1 | SLI | S02 | 6 | todo |
| HRF-034 | CMS: static pages, news, media items | FR-EDT-03, FR-EDT-04, FR-EDT-05 | P1 | SLI | S05 | 6 | todo |
| HRF-035 | Settings pages (site, payments, AI, backups, search) | FR-EDT-07 | P1 | SLI | S02 | 4 | todo |
| HRF-036 | Reports and Excel exports (content, reading, search, finance) | FR-EDT-08, FR-COM-10 | P1 | SLI | S05 | 6 | todo |

## E05: Rights
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-040 | Rights holders and rights records with verification, documents, and expiry alerts | FR-RGT-01, FR-RGT-02 | P1 | SLI | S02 | 5 | todo |

## E06: Import
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-050 | Extractor hardening: DOC via LibreOffice, HTML, EPUB, metadata sheet, encodings, reversed text, real-sample fixes | FR-IMP-02 | P1 | SLI | S02 | 8 | todo |
| HRF-051 | `huruf:import` ingest command (dry-run, idempotency, dedupe, authority matching), PHP normalizer port and parity tests | FR-IMP-04, FR-SRCH-02 | P1 | SLI | S02 | 10 | todo |
| HRF-052 | Admin import UI: batches, upload, results, review, approve, re-process | FR-IMP-05 | P1 | SLI | S02 | 8 | todo |
| HRF-053 | Pilot batch b02 (300 books) end to end, with a QA report | FR-IMP-06 | P1 | SLI | S02 | 5 | todo |
| HRF-054 | Bulk import, part 1 (batches up to ~1,800 books), QA and client reports | FR-IMP-06 | P1 | SLI | S04 | 7 | todo |
| HRF-055 | Bulk import, part 2 (the remainder), final reconciliation, exceptions list | FR-IMP-06 | P1 | SLI | S05 | 7 | todo |
| HRF-056 | OCR pipeline tooling for scanned material (marked unverified) | FR-IMP-07 | P2 | I | S07 | 8 | todo |

## E07: Public site and SEO
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-060 | Home page and section landings | FR-CAT-05, FR-EXP-04 | P1 | SLI | S03 | 6 | todo |
| HRF-061 | Library listing with filters and sort | FR-SRCH-03 | P1 | SLI | S03 | 6 | todo |
| HRF-062 | Work page (metadata, people, TOC preview, access card, related, cite, share, QR, print link) | FR-CAT-11, FR-READ-11, FR-ENG-06, FR-ENG-07 | P1 | SLI | S03 | 8 | todo |
| HRF-063 | Person, publisher, category, collection, serial, and event pages | FR-CAT-02, FR-CAT-03, FR-CAT-04, FR-CAT-05, FR-CAT-06, FR-CAT-07 | P1 | SLI | S03 | 7 | todo |
| HRF-064 | SEO: metadata, JSON-LD, sitemaps, robots, slug redirects, ISR revalidation hook | FR-SEO-01, FR-SEO-02, FR-SEO-03 | P1 | SLI | S03 | 5 | todo |

## E08: Search
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-070 | Meilisearch configuration, indexing jobs (works, pages), zero-downtime reindex | FR-SRCH-01, FR-SRCH-02, NFR-SCALE-01 | P1 | SLI | S03 | 7 | todo |
| HRF-071 | Search API and UI: unified results, facets, suggestions, snippet re-projection, access-aware hits | FR-SRCH-01, FR-SRCH-03, FR-SRCH-05, FR-SRCH-06, FR-SRCH-11 | P1 | SLI | S03 | 10 | todo |
| HRF-072 | In-book search with jump and highlight | FR-SRCH-04, FR-READ-04 | P1 | SLI | S04 | 3 | todo |
| HRF-073 | Search evaluation set and the `search:eval` command | FR-SRCH-02, NFR-PERF-02 | P1 | SLI | S03 | 4 | todo |
| HRF-074 | Hybrid semantic search: embedder evaluation, embeddings, related works | FR-SRCH-07, FR-AI-02, FR-AI-05 | P1 | LI | S04 | 8 | todo |
| HRF-075 | Search analytics report and synonyms admin | FR-SRCH-09, FR-SRCH-10 | P1 | SLI | S05 | 4 | todo |
| HRF-076 | Scoped search (collection, category, person, current work) | FR-SRCH-08 | P2 | I | S09 | 3 | todo |

## E09: Reader
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-080 | Reader core: page API, reader UI, TOC, navigation, preferences, resume | FR-READ-01, FR-READ-02, FR-READ-03, FR-READ-05 | P1 | SLI | S04 | 14 | todo |
| HRF-081 | Bookmarks and annotations (highlights and notes, with re-anchoring) | FR-READ-05, FR-READ-06 | P1 | SLI | S04 | 6 | todo |
| HRF-082 | PDF and facsimile viewer, signed URLs, watermark, download and print controls | FR-READ-07, FR-READ-09, FR-ACC-04 | P1 | SLI | S04 | 6 | todo |
| HRF-083 | Report a text error from a selection, with an admin queue | FR-READ-10, FR-ENG-01 | P1 | SLI | S05 | 3 | todo |
| HRF-084 | Read-aloud | FR-READ-08 | P2 | I | S09 | 3 | todo |

## E10: Researcher tools
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-090 | My library (purchases, rentals, subscription, recent, bookmarks, notes) | FR-USR-03 | P1 | SLI | S04 | 4 | todo |
| HRF-091 | Reading lists (private and public) | FR-USR-04 | P2 | I | S09 | 4 | todo |
| HRF-092 | Saved searches and weekly alerts | FR-USR-05 | P2 | I | S09 | 4 | todo |
| HRF-093 | Citation export (APA, Chicago, BibTeX, RIS) | FR-USR-06 | P2 | I | S09 | 3 | todo |

## E11: Access
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-100 | AccessResolver, the policies schema, and the full matrix tests (including unverified rights) | FR-ACC-01, FR-ACC-03, FR-ACC-07, FR-RGT-03 | P1 | SLI | S04 | 8 | todo |
| HRF-101 | Policy admin (platform, holder, work; bulk apply), plus the free-after daily job | FR-ACC-02, FR-ACC-05 | P1 | SLI | S04 | 5 | todo |
| HRF-102 | Institutional licenses by email domain | FR-ACC-06 | P2 | I | S08 | 4 | todo |

## E12: Commerce (bank transfer)
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-110 | Plans, subscription lifecycle (activate, remind, expire), pricing page | FR-COM-01, FR-COM-05 | P1 | LI | S05 | 6 | todo |
| HRF-111 | Orders and checkout (purchase, rental, subscription, donation) and coupons | FR-COM-02, FR-COM-06, FR-COM-07 | P1 | SLI | S05 | 8 | todo |
| HRF-112 | Bank transfer receipts, finance review queue, `ConfirmTransferPayment`, notifications | FR-COM-03, FR-COM-04, FR-ENG-08 | P1 | SLI | S05 | 10 | todo |
| HRF-113 | Entitlements, refunds, and the minimal ledger | FR-COM-05, FR-COM-09, FR-COM-11 | P1 | SLI | S05 | 5 | todo |

## E13: Card payments (Moyasar)
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-120 | Moyasar integration: create payment, callback, webhook, refund, idempotency | FR-COM-08 | P2 | LI | S07 | 10 | todo |
| HRF-121 | Merchant onboarding support (policy pages, application, go-live checklist) | FR-COM-08, FR-EDT-03 | P2 | LI | S07 | 2 | todo |

## E14: Rights revenue and portal
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-130 | Revenue shares, full ledger, payouts | FR-COM-11, FR-COM-12 | P2 | I | S08 | 8 | todo |
| HRF-131 | Contributor portal (Filament `/portal`) | FR-PRT-01 | P2 | I | S08 | 8 | todo |
| HRF-132 | Publisher dashboard (reads, sales, earnings) | FR-PRT-02 | P2 | I | S08 | 4 | todo |

## E15: AI
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-140 | AiGateway (providers, quotas, monthly cap, request logging, usage dashboard) | FR-AI-07 | P1 | LI | S04 | 6 | todo |
| HRF-141 | Cataloging assistant in the admin | FR-AI-01 | P1 | LI | S05 | 5 | todo |
| HRF-142 | Ask Huruf (RAG with citations, access-aware) plus its evaluation | FR-AI-03 | P2 | I | S07 | 14 | todo |
| HRF-143 | Summaries and explanations in the reader (cached) | FR-AI-04 | P2 | I | S07 | 5 | todo |
| HRF-144 | AI-assisted English abstracts with review | FR-AI-06 | P2 | I | S08 | 2 | todo |

## E16: Internationalization
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-150 | English UI, translatable content fields, `/en` routes, hreflang | FR-I18N-02 | P2 | I | S08 | 14 | todo |

## E17: Exploration
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-160 | Places gazetteer and map browse | FR-EXP-01 | P2 | I | S09 | 8 | todo |
| HRF-161 | Periods and timeline | FR-EXP-02 | P2 | I | S09 | 5 | todo |
| HRF-162 | People dictionary enrichment (معجم الأعلام) | FR-EXP-03 | P2 | I | S09 | 4 | todo |

## E18: Engagement
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-170 | Book requests, newsletter (double opt-in), contact (Turnstile), notifications center | FR-ENG-02, FR-ENG-04, FR-ENG-05, FR-ENG-08 | P1 | SLI | S05 | 6 | todo |
| HRF-171 | Reviews and ratings with moderation | FR-ENG-03 | P2 | I | S09 | 4 | todo |

## E19: Apps
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-180 | PWA plus offline reading for subscribers | FR-APP-01 | P2 | I | S10 | 8 | todo |
| HRF-181 | Capacitor store apps (builds, signing, store listings) | FR-APP-02 | P2 | I | S10 | 8 | todo |

## E20: Quality, launch and handover
| ID | Story | FRs | Ph | Path | Sprint | Est | Status |
|---|---|---|---|---|---|---|---|
| HRF-190 | Phase 1 hardening: e2e J1–J8, performance, security review, ZAP, monitoring, runbooks | NFR-PERF-01, NFR-PERF-02, NFR-PERF-03, NFR-SEC-01, NFR-A11Y-01, NFR-OBS-01 | P1 | SLI | S06 | 16 | todo |
| HRF-191 | Phase 1 launch: production deploy, data freeze, UAT, training 1–3, handover docs | NFR-AVAIL-01 | P1 | SLI | S06 | 10 | todo |
| HRF-192 | Phase 2 hardening and final delivery: e2e J9–J12, regression, performance, security, training 4–6, videos, handover | NFR-PERF-01, NFR-SEC-01, NFR-A11Y-01 | P2 | I | S10 | 14 | todo |
| HRF-193 | Configurable scheduled backups, plus the restore drill | FR-EDT-07, NFR-AVAIL-01 | P1 | SLI | S06 | 3 | todo |
| HRF-194 | Post-launch fixes and client feedback from Phase 1 | NFR-MAINT-01 | P2 | LI | S07 | 12 | todo |

---

## Inbox (ideas not yet scheduled; triage at sprint review)
- Light Arabic stem field for `pages` if search evaluation shows morphology gaps (ADR needed).
- A multi-tenant library engine to also power the Hadramout Center's "Al-Khizana al-Hadramiya"
  (Q-13). This would be a future contract.
- Side-by-side comparison of editions.
- Automatic footnote detection in DOCX imports.
- Tokenized recurring card billing for subscriptions (Moyasar).
