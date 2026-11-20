# Product Requirements Document (PRD)

**Version** 1.0 · 2026-11-20 · Status: baseline for the Integrated path (P1 and P2).

## Conventions
- **FR IDs** are stable (`FR-<AREA>-NN`). Stories in `planning/backlog.md` reference them.
- **Phase:** P1 = launch (weeks 1–12); P2 = completion (weeks 13–20).
- **Label:** `C` = confirmed by the client brochure or messages · `R` = Novixa recommendation,
  accepted in the proposal · `A` = assumption to validate (see `docs/06-client/open-questions.md`).
- **AC** = acceptance criteria. Each must be testable.

---

## 1. Catalog (CAT)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-CAT-01 | Works are typed: `book`, `manuscript`, `document`, `thesis`, `research_paper`, `conference_paper`, `periodical_issue`. Each type maps to one of the 5 sections. Shared metadata covers title, subtitle, language, Hijri and Gregorian years, edition, description, and keywords. Type-specific fields are validated per type | P1 | C | Creating each type in the admin enforces its required fields; the section is derived from the type |
| FR-CAT-02 | People (authors, editors/muhaqqiq, translators, supervisors, compilers, commentators) are linked to works with a role and an order. Person pages show the name, name variants, birth and death years (Hijri and Gregorian), bio, and works | P1 | C | A person page lists works grouped by role; name variants are searchable |
| FR-CAT-03 | Publishers and institutions (type: publisher, university, research center, government, newspaper, other) have pages listing their works | P1 | C | Publisher page with paginated works and count |
| FR-CAT-04 | Hierarchical subject categories per section, seeded from the brochure. Browsing shows counts | P1 | C | The category tree seeds exactly the brochure taxonomy; counts exclude unpublished works |
| FR-CAT-05 | Curated collections (ordered works, cover, description, featured flag) | P1 | R | Featured collections appear on the home page in admin-defined order |
| FR-CAT-06 | Serials (newspapers and magazines) with issues; an issue is a work of type `periodical_issue` | P1 | C | A serial page lists its issues by date or number |
| FR-CAT-07 | Events (seminars and conferences) linked to the papers they produced | P1 | C | An event page lists its papers; a paper shows its event |
| FR-CAT-08 | Multi-volume works: volumes, a table-of-contents tree, and pages that keep their printed page numbers | P1 | C | The reader shows volume and printed page; the TOC jumps to the right page |
| FR-CAT-09 | Files per work: cover, a PDF per volume, and facsimile images per page (manuscripts, documents, periodicals) | P1 | C | Uploaded files are stored on R2 and served only via the access-checked endpoint |
| FR-CAT-10 | Keywords (tags) are managed in the admin and searchable | P1 | R | Tags autocomplete in the admin |
| FR-CAT-11 | "Related works" on the work page (same people, categories, or collection, then semantic similarity) | P1 | R | At least 4 related works are shown when available |
| FR-CAT-12 | Work lifecycle `draft` → `in_review` → `published` → `archived`, with soft delete and restore | P1 | R | Only `published` works are public; transitions are audited |

## 2. Rights (RGT)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-RGT-01 | A registry of rights holders (publisher, person, Huruf itself) with contact and payout details (payout details encrypted) | P1 | C | CRUD in the admin, restricted to librarian and admin |
| FR-RGT-02 | A rights record per work: basis (`public_domain`, `author_permission`, `publisher_permission`, `institutional_agreement`, `huruf_owned`, `unknown`), supporting document, granted and expiry dates, verifier | P1 | C | A record can be attached and verified; expiry raises an admin alert 30 days ahead |
| FR-RGT-03 | A work with no verified rights record is forced to `metadata_only`, whatever its policy says | P1 | R | Resolver test: unverified rights mean no page text, snippet, download, or AI citation |

## 3. Editorial and admin (EDT)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-EDT-01 | Filament admin in Arabic RTL with a dashboard (counts by status and section, imports, pending receipts, top searches) | P1 | R | Dashboard widgets load in under 1 s with 3,000 works |
| FR-EDT-02 | Editorial workflow: editors submit, reviewers approve or return with comments, the librarian publishes. Review queue | P1 | C | Each role sees only its allowed transitions; comments are kept |
| FR-EDT-03 | Static pages CMS: about, objectives, publishing rules, copyright, privacy, terms, refund policy, FAQ | P1 | C | Editing a page updates the site through revalidation in under 60 s |
| FR-EDT-04 | News and announcements with cover, publish date, and status | P1 | R | Scheduled publishing works |
| FR-EDT-05 | Media items (audio and video by upload or embed) linked to works and people | P1 | R | Embeds are restricted to allow-listed hosts |
| FR-EDT-06 | Audit log viewer: who did what, when, and old vs new values | P1 | R | Every change to a work, policy, order, or payment is logged |
| FR-EDT-07 | System settings: site identity, contact, payments (bank accounts, gateway keys), AI (toggles, budgets), backups (frequency and retention), search (synonyms) | P1 | R | Settings are typed and validated; secrets are masked |
| FR-EDT-08 | Reports: content by status and section, reads per work, top searches and no-result searches, sales and subscriptions, with Excel export | P1 | R | Each report filters by date range and exports to xlsx |

## 4. Import (IMP)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-IMP-01 | Corpus audit tool: formats, encodings, text vs scanned, Arabic ratio, page-marker style, duplicates, and a recommended scenario A/B/C | P1 | R | Produces `audit.json` and `audit-report.md` for a folder; covered by tests |
| FR-IMP-02 | Extraction of DOCX, DOC (via LibreOffice), TXT (any encoding), HTML, EPUB, and text PDF to HBIF, with headings and page detection | P1 | R | Golden tests per format; output validates against the HBIF schema |
| FR-IMP-03 | HBIF validation and a quality score (0–100) with warnings | P1 | R | Score below 70 means `needs_review` |
| FR-IMP-04 | Ingest command `huruf:import` with `--dry-run`, deduplication (hash and fingerprint), and people and publisher matching with a review list | P1 | R | Re-running is idempotent; duplicates are not re-created |
| FR-IMP-05 | Admin import UI: upload a small batch (≤50 files), see extraction results, review, approve, or re-process | P1 | R | Staff can import a DOCX book without the CLI |
| FR-IMP-06 | Bulk import of the client's ~3,000 text books by Novixa, with per-batch reports | P1 | C | Reports list counts and failure reasons; at least 95% delivered or explained |
| FR-IMP-07 | OCR pipeline for scanned material (Tesseract `ara` or a cloud OCR), marked unverified until proofread | P2 | R | A scanned PDF yields HBIF with `ocr: true` and a confidence score |

## 5. Search (SRCH)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-SRCH-01 | One search box across work metadata (title, people, keywords, description) and full text, returning works and page hits | P1 | C | Both result types are shown with counts; hits are grouped by work |
| FR-SRCH-02 | Arabic normalization per spec (hamza and alef forms, ya and alef maqsura, ta marbuta, diacritics, tatweel, digits) on both indexing and querying | P1 | C | All golden fixtures pass in Python and PHP |
| FR-SRCH-03 | Facets: section and type, category, person, publisher, year range (Hijri or Gregorian), language, access mode | P1 | C | Facet counts match filtered results |
| FR-SRCH-04 | In-book search with jump-to-page and highlights | P1 | C | Hits are ordered by page; clicking opens the reader on that page with the term highlighted |
| FR-SRCH-05 | Suggestions while typing (titles, people, categories) | P1 | R | Under 100 ms p95; keyboard accessible |
| FR-SRCH-06 | Snippets highlight matches on the original text (with diacritics), re-projected from normalized matches | P1 | R | A snippet shows the original spelling with the match highlighted |
| FR-SRCH-07 | Semantic (hybrid) search, blended with keyword results | P1 | R | The evaluation set improves on conceptual queries; the toggle is on by default |
| FR-SRCH-08 | Scoped search: within a collection, category, person, or the reader's current work | P2 | R | Scope chips are shown and removable |
| FR-SRCH-09 | Search analytics: top queries, no-result queries, click-through (anonymized, 180-day retention) | P1 | R | Admin report exists; no user IDs are stored with queries |
| FR-SRCH-10 | Synonyms managed in the admin (place-name variants, transliterations) | P1 | R | A saved synonym affects results within 1 min |
| FR-SRCH-11 | Access-aware results: protected works show metadata and, depending on policy, a limited snippet | P1 | R | Resolver-checked; `metadata_only` works never expose text |

## 6. Reader (READ)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-READ-01 | Text reader, page by page, with print-matching numbering and volumes | P1 | C | URL `/works/{slug}/read?p={seq}` deep-links to a page |
| FR-READ-02 | TOC sidebar (tree), go-to-page, next and previous with keyboard and swipe | P1 | C | Arrow keys follow RTL logic |
| FR-READ-03 | Preferences: font size (5 steps), theme (light, sepia, dark), line spacing, font (Amiri or Naskh). Stored per device, and per account when logged in | P1 | C | Preferences survive reload |
| FR-READ-04 | In-reader search (FR-SRCH-04) | P1 | C | — |
| FR-READ-05 | Bookmarks and automatic resume position (guest: localStorage; user: server) | P1 | C | Opening a work resumes at the last page |
| FR-READ-06 | Private annotations: highlights in 4 colors, and notes | P1 | R | Annotations survive text re-imports when the anchor still matches (fuzzy re-anchoring) |
| FR-READ-07 | PDF and facsimile viewer with zoom; text and image side by side where both exist | P1 | C | Works on mobile; side by side at ≥1024px |
| FR-READ-08 | Read-aloud (browser speech synthesis, Arabic voice when available) | P2 | R | Play, pause, and speed; continues page to page |
| FR-READ-09 | Protection for paid works: copy limit, watermark (user email or ID on PDF and image), download per policy | P1 | R | Copying beyond the limit appends a citation and truncates |
| FR-READ-10 | "Report an error" from a text selection | P1 | R | Creates an admin ticket with work, page, and selection |
| FR-READ-11 | Share link and "cite this page" | P1 | R | The citation includes work, volume, and printed page |

## 7. Accounts (USR)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-USR-01 | Register and login with email and password, email verification, and password reset | P1 | R | Rate-limited; verified email required for purchases |
| FR-USR-02 | Profile and preferences (name, locale, reader preferences, notification preferences) | P1 | R | — |
| FR-USR-03 | My library: purchases, rentals (with expiry), subscription status, recently read, bookmarks, annotations | P1 | R | Each list paginated |
| FR-USR-04 | Reading lists, private or public | P2 | R | A public list has a shareable URL |
| FR-USR-05 | Saved searches with email alerts for new matches | P2 | R | Digest at most once a week |
| FR-USR-06 | Citation export (APA, Chicago, BibTeX, RIS) for works and pages | P2 | R | The export validates in Zotero |
| FR-USR-07 | Account deletion and personal data export (JSON) | P1 | R | Deletion anonymizes orders (kept for accounting) and deletes annotations |
| FR-USR-08 | Two-factor authentication required for staff roles | P1 | R | Staff cannot open the admin without 2FA |

## 8. Access (ACC)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-ACC-01 | Access modes per work: public, registered, subscribers, purchase, rental, preview, search_only, metadata_only, institutional. Resolution order: work, then rights holder, then platform default | P1 | R | The resolver test matrix covers every mode with every user state |
| FR-ACC-02 | Policies are edited at platform, rights-holder, and work level, including bulk apply to a selection | P1 | R | A bulk change runs as a job and is audited |
| FR-ACC-03 | A denied request returns a preview (allowed pages) and offers (price, plans) | P1 | R | The reader shows an Arabic paywall card with the options |
| FR-ACC-04 | Download, print, copy, and watermark controls per policy | P1 | R | Download is denied unless `allow_download` is set |
| FR-ACC-05 | A "free after" date switches the effective mode to public | P1 | R | A daily job, plus the resolver checks the date |
| FR-ACC-06 | Institutional licenses by email domain, with seat count and dates | P2 | R | A user with a matching verified email gets access |
| FR-ACC-07 | Staff with the `content.read_any` permission bypass for review | P1 | R | — |

## 9. Commerce (COM)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-COM-01 | Subscription plans (monthly, yearly; individual, student, institution) with a public pricing page | P1 | R | Plans are editable; prices per currency |
| FR-COM-02 | Orders for purchase, rental, subscription, and donation, with a checkout page | P1 | R | Totals are computed server-side; the order number is human-readable |
| FR-COM-03 | Bank transfer: list of bank accounts and wallets; upload a receipt (image or PDF ≤5 MB) with reference, date, amount, and source account; duplicate-reference detection | P1 | C | A duplicate `(account, reference)` is flagged; receipts go to the private disk |
| FR-COM-04 | Finance review queue: confirm or reject with a reason; on confirmation the user is notified and access is granted at once | P1 | C | One-transaction confirmation; audited; email and in-app notice |
| FR-COM-05 | Entitlements and the subscription lifecycle: activation, an expiry reminder 7 days before, expiry, renewal by a new order | P1 | R | A scheduled job; tests at the time boundaries |
| FR-COM-06 | Coupons: percent or fixed, usage limits, validity window, scope | P1 | R | Cannot reduce a total below 0; usage counted atomically |
| FR-COM-07 | Donations: "support the library" (دعم المكتبة / وقف معرفي), any amount above a minimum | P1 | R | A donation receipt email is sent |
| FR-COM-08 | Card payments through Moyasar (mada, Visa, MasterCard, Apple Pay) with webhooks, using the client's Saudi merchant account | P2 | C | The paid state is set only after a server-side re-fetch matches amount and currency; idempotent |
| FR-COM-09 | Refunds and cancellations by admin, revoking access | P1 | R | A refund writes reversing ledger entries |
| FR-COM-10 | Finance reports and Excel export (orders, payments, receipts, donations, subscriptions) | P1 | R | Totals reconcile with the ledger |
| FR-COM-11 | Revenue shares per rights holder (basis points) and a double-entry ledger, including an optional partner-share account | P2 | R | Entries balance per item; a minimal ledger already records sales in P1 |
| FR-COM-12 | Payout records and a publisher earnings view | P2 | R | Payable per holder = credits − payouts |

## 10. AI (AI)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-AI-01 | Cataloging assistant in the admin: suggests metadata, categories, keywords, and a description from the title pages and TOC. Suggestions are marked `ai_suggested` until accepted | P1 | R | Never auto-publishes; per-item cost logged |
| FR-AI-02 | Embeddings for hybrid search (FR-SRCH-07), with an embedder chosen by evaluation | P1 | R | A re-embed job resumes after failure; cost estimate shown before running |
| FR-AI-03 | "Ask Huruf": a question in Arabic, answered from retrieved passages with citations (work, volume, page). Refuses when no source is found. Access-aware | P2 | R | 100% of answers carry citations or an explicit refusal; protected text is cited by title only for users without access |
| FR-AI-04 | Reader tools: summarize a section, explain a term or person. Cached per section | P2 | R | A cached summary is reused; labelled "generated by AI" |
| FR-AI-05 | Related works by semantic similarity (feeds FR-CAT-11) | P1 | R | — |
| FR-AI-06 | English abstract translation for works, with human review | P2 | R | Stored in `abstract_en`, status `ai_suggested` until reviewed |
| FR-AI-07 | Budgets and limits: per-user daily quota, monthly spend cap with automatic shutoff, per-feature toggles, usage dashboard | P1 | R | Exceeding the cap disables features and alerts admins |

## 11. Internationalization (I18N)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-I18N-01 | Arabic is the default, RTL, with all strings in message files from day one | P1 | R | No hard-coded UI strings (lint rule) |
| FR-I18N-02 | English UI, translatable content fields (title, description, category names), `/en` routes, hreflang | P2 | R | Switching language keeps the page; SEO tags are correct |

## 12. Exploration (EXP)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-EXP-01 | Places gazetteer (governorates, cities, historic sites) and a map browse | P2 | R | Clicking a governorate lists its works |
| FR-EXP-02 | Historical periods and a timeline browse | P2 | R | Works appear in their period |
| FR-EXP-03 | A people dictionary (معجم الأعلام) with biographies and relations to works and places | P2 | R | — |
| FR-EXP-04 | Thematic collections (for example, Hadrami migration, Aden press) | P1 | R | Uses FR-CAT-05 |

## 13. Engagement (ENG)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-ENG-01 | Admin queue for text-error reports (see FR-READ-10) | P1 | R | Status: new, accepted, fixed, rejected |
| FR-ENG-02 | Book requests from readers | P1 | R | Admin queue; requester notified on resolution |
| FR-ENG-03 | Reviews and ratings with moderation | P2 | R | Only verified users; moderated before display |
| FR-ENG-04 | Newsletter subscription with double opt-in and CSV export | P1 | R | — |
| FR-ENG-05 | Contact form with anti-spam | P1 | R | Turnstile or honeypot; rate-limited |
| FR-ENG-06 | QR codes for printed books linking to the work page | P1 | R | QR SVG and PNG downloadable from the admin |
| FR-ENG-07 | "Order the print edition" link per work (Dar Al-Wifaq store or WhatsApp) | P1 | R | A per-work URL field |
| FR-ENG-08 | Notifications by email and in-app: order status, subscription expiry, saved-search alerts | P1 | R | User preferences respected |

## 14. Portal (PRT)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-PRT-01 | Contributor portal (second Filament panel `/portal`): institutions submit works and files for review | P2 | R | Contributors see only their own submissions |
| FR-PRT-02 | Publisher dashboard: reads, sales, and earnings per work and period | P2 | R | Numbers reconcile with the ledger |

## 15. Apps (APP)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-APP-01 | Installable PWA; offline reading of recently opened works for subscribers (encrypted cache, 30-day limit) | P2 | R | Airplane-mode test passes for cached pages |
| FR-APP-02 | Store apps for iOS and Android via a Capacitor wrapper | P2 | R | Builds signed; the store listing is prepared (the client owns the store accounts) |

## 16. SEO (SEO)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-SEO-01 | SSR and ISR public pages with metadata, canonical, OG, and JSON-LD (Book, Person, Organization, BreadcrumbList) | P1 | R | Rich Results test passes for a work page |
| FR-SEO-02 | Split XML sitemaps, robots.txt, Search Console setup | P1 | R | The sitemap includes all published works |
| FR-SEO-03 | Stable Arabic slugs; a 301 redirect when a slug changes | P1 | R | Slug history table |

---

## Non-functional requirements
| ID | Requirement |
|---|---|
| NFR-PERF-01 | Mobile 4G: LCP < 2.5 s, CLS < 0.1, INP < 200 ms on home, work, search, and reader pages |
| NFR-PERF-02 | Keyword search p95 < 300 ms; hybrid p95 < 800 ms; suggestions p95 < 100 ms (full corpus) |
| NFR-PERF-03 | Reader page API p95 < 150 ms (cached) / < 400 ms (uncached) |
| NFR-SCALE-01 | Launch corpus about 3,000 works / ~1M pages; design target 10,000 works / 5M pages without re-architecture |
| NFR-AVAIL-01 | 99.5% monthly availability; RPO ≤ 7 days by default (configurable down to 24 h); RTO ≤ 8 h, with a restore drill before launch |
| NFR-SEC-01 | OWASP ASVS level 2 controls for auth, session, access control, input, files, and payments; security review before each launch |
| NFR-PRIV-01 | Personal data is minimized; reading history and notes are private; retention rules; export and deletion |
| NFR-A11Y-01 | WCAG 2.2 AA on public pages and the reader |
| NFR-I18N-01 | Correct RTL and bidi rendering; Arabic typography rules in the design system |
| NFR-MAINT-01 | CI green on main; domain-critical code (Access, Commerce, normalizer, import) ≥ 80% line coverage |
| NFR-OBS-01 | Structured logs, error tracking, uptime checks, queue and backup alerts |
| NFR-COST-01 | Hosting starts at ≤ US$25/month; AI spend capped by settings |
