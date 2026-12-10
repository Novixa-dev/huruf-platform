# Product Requirements Document (PRD)

**Version** 2.0 · 2026-11-27 · Status: authoritative baseline aligned with Final Scope v3.0
(`NVX-HRF-2026-SOW-03`, Annex A to `NVX-HRF-2026-AGR-01`).

## Conventions
- **FR IDs** are stable (`FR-<AREA>-NN`) and never renumbered. Items retired by SOW v3.0 are kept
  as `~~FR-AREA-NN~~` with a superseding note so historical references remain traceable.
- **Phase:** `P1` = launch (weeks 1–12); `P2` = completion (weeks 13–20); `Out` = deferred out of
  contract scope per `SOW-03` §7.
- **Label:** `C` = confirmed in `SOW-03`, `MOM-01`, or client brochure · `R` = Novixa value-add
  included in `SOW-03` §4 or engineering baseline · `A` = working assumption (see
  `docs/06-client/open-questions.md`).
- **AC** = testable acceptance criteria.

---

## 1. Catalog (CAT)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-CAT-01 | Works are typed: `book`, `manuscript`, `document`, `thesis`, `research_paper`, `conference_paper`, `periodical_issue`. Each type maps to one of the **5 brochure sections**: `documents` (الوثائق), `manuscripts` (المخطوطات), `books` (الكتب), `theses_research` (الرسائل والبحوث العلمية), `periodicals` (الصحف والمجلات). Shared metadata covers title, subtitle, language, Hijri and Gregorian years, edition, description, and keywords; type-specific fields are validated per type | P1 | C | Creating each type in the admin enforces its required fields and maps to the exact one of the 5 sections (D-019) |
| FR-CAT-02 | People (authors, editors/muhaqqiq, translators, supervisors, compilers, commentators) are linked to works with a role and an order. Person pages show name, name variants, birth and death years (Hijri and Gregorian), bio, linked places, and works | P1 | C | A person page lists works grouped by role; name variants are searchable |
| FR-CAT-03 | Publishers, partner institutions, universities, research centers, government bodies, and newspapers have dedicated pages listing their works | P1 | C | Publisher/institution page renders metadata, logo, and paginated works with counts |
| FR-CAT-04 | Hierarchical subject categories per section seeded from the official brochure taxonomy (all 5 sections × 5 sub-categories each). Browsing shows published counts | P1 | C | Category tree seeds the exact 25 brochure sub-categories under the 5 sections; counts exclude unpublished works |
| FR-CAT-05 | Curated collections and editorial reading lists (e.g. «مدخل إلى تاريخ اليمن») with ordered works, cover, description, and featured flag (`SOW-03` §4) | P1 | C | Featured collections and curated reading lists appear on the home and collections pages in admin-defined order |
| FR-CAT-06 | Serials (newspapers and magazines) with issues; an issue is a work of type `periodical_issue` | P1 | C | A serial page lists its issues ordered by date and issue number |
| FR-CAT-07 | Events (seminars and conferences) linked to the papers and proceedings they produced | P1 | C | An event page lists its papers; a paper links back to its event |
| FR-CAT-08 | Multi-volume works: volumes/parts, a hierarchical table-of-contents tree, and pages preserving printed page numbers | P1 | C | Reader displays volume and printed page; TOC jumps to the exact volume and page sequence |
| FR-CAT-09 | Multi-format files per work: cover image, companion PDF(s) per volume, optional downloadable `DOCX`, `TXT`, and `EPUB` files where sources exist, and page facsimiles (manuscripts, documents, periodicals) | P1 | C | Private files sit on R2 behind signed URLs gated by `AccessResolver` per allowed format and user tier |
| FR-CAT-10 | Keywords (tags) managed in the admin and searchable | P1 | R | Tags autocomplete and merge cleanly in the admin |
| FR-CAT-11 | "Related works" on the work page and inside the reader (shared people, categories, governorate, or collection, blended with semantic similarity) | P1 | C | At least 4 related works are shown when available |
| FR-CAT-12 | Editorial lifecycle `draft` → `in_review` → `published` → `archived`, with soft delete and restore | P1 | C | Only `published` works appear publicly; all state transitions are audited |
| FR-CAT-13 | Pan-Yemeni geographic taxonomy: works are classified by Yemeni governorate and region (seeded with all Yemeni governorates and major historical regions; Hadramout is one governorate among them) for browsing and search filtering from launch (`SOW-03` §3.أ, §3.ط; D-020) | P1 | C | Works link to one or more governorates/regions; catalog and search filter accurately by governorate |

## 2. Rights (RGT)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-RGT-01 | Registry of rights holders (publisher, person, partner institution, or Huruf itself) with contact details and agreement notes | P1 | C | CRUD in the admin, restricted to librarian and admin |
| FR-RGT-02 | Rights record per work (`SOW-03` §3.ك): source, permission basis (`public_domain`, `author_permission`, `publisher_permission`, `institutional_agreement`, `huruf_owned`, `unknown`), supporting attachments, granted/expiry dates, availability scope notes, and verifier | P1 | C | Record and private attachments can be verified; expiry raises an admin alert 30 days ahead |
| FR-RGT-03 | A work without a verified rights record is forced to `metadata_only` regardless of its configured access policy | P1 | R | Resolver test proves unverified rights never expose page text, search snippets, downloads, or AI citations |

## 3. Editorial and admin (EDT)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-EDT-01 | Filament admin in Arabic RTL with a live dashboard (work counts by status/section/governorate, import batches, pending support/subscription receipts, top and zero-result searches, AI spend) | P1 | C | Dashboard loads in under 1 s with 3,000 works |
| FR-EDT-02 | Editorial workflow (`SOW-03` §3.د): draft → review → publish; editors submit, reviewers return with notes or approve, librarians publish | P1 | C | Each role sees only allowed transitions; review notes are preserved in history |
| FR-EDT-03 | Static pages CMS: About Huruf, Vision & Objectives, Publishing Rules, Copyright & Takedown, Privacy Policy, Terms of Use, Support/Subscription Policy, FAQ | P1 | C | Saving a page revalidates the public route within 60 s |
| FR-EDT-04 | News, events announcements, and platform-wide announcement banners managed in admin and displayed across web and apps (`SOW-03` §3.ز) | P1 | C | Scheduled publishing and active banner dismissal work on web and PWA/apps |
| FR-EDT-05 | Audio and video media items (upload or allow-listed embed) linked to works, people, or events (`SOW-03` §3.ط) | P1 | C | Embeds only accept allow-listed hosts; items render on work/person/media pages |
| FR-EDT-06 | Sensitive-action audit log (`SOW-03` §3.د): who changed what, when, IP/actor, and old vs new values | P1 | C | Every change to a work, rights record, access policy, payment confirmation, role, or budget cap is logged |
| FR-EDT-07 | Typed system settings: site identity, feature cost switches (on/off, audience `public`/`registered`/`subscribers`, per-user quotas, hard monthly spend cap), payment methods (on/off, accounts, instructions, sandbox/live toggle), notification channels (per-channel toggle and credentials), search synonyms, and scheduled backups (`SOW-03` §2, §3.هـ–ز, §3.ك) | P1 | C | Settings are validated, secrets are encrypted and masked, and kill switches take effect immediately |
| FR-EDT-08 | Admin analytics and reports: content by section/governorate/status, reading stats per work, top queries and **zero-result searches** («عمليات البحث بلا نتائج»), and **donations & Pro subscriptions**, all exportable to Excel (`.xlsx`) (`SOW-03` §3.هـ, §3.ك) | P1 | C | Every report filters by date range and exports valid `.xlsx` files |

## 4. Import (IMP)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-IMP-01 | Corpus audit tool: inspects formats (including Al-Maktaba Al-Shamela SQLite/`.bok`, PDF text vs scanned, DOCX/DOC, TXT), encodings, Arabic ratio, page-marker styles, companion PDF matches, and duplicates, recommending scenario A/B/C | P1 | C | Produces `audit.json` and `audit-report.md` without exposing book text; covered by automated tests |
| FR-IMP-02 | Document extraction of `DOCX`, `DOC` (LibreOffice), `TXT` (charset detection), `HTML`, `EPUB`, and text `PDF` into validated multi-volume HBIF JSON with TOC and printed page detection | P1 | C | Golden tests per format; every output validates against the HBIF JSON Schema |
| FR-IMP-03 | HBIF schema validation and deterministic quality score (0–100) with actionable warnings | P1 | R | Score below 70 flags `needs_review`; score below 40 flags `failed` |
| FR-IMP-04 | Idempotent ingest command `huruf:import` with `--dry-run`, exact/near deduplication, person/publisher authority matching, and companion PDF attachment | P1 | C | Re-running is idempotent; companion PDFs attach to matching works without duplicating text |
| FR-IMP-05 | Permanent admin import UI (`SOW-03` §3.ي): client staff upload batches (Shamela files, Word, PDF, optional metadata sheet), inspect quality scores, link PDFs, review, and approve | P1 | C | Staff can import new books after handover from Filament without CLI access |
| FR-IMP-06 | Turnkey import by Novixa of the client's **~3,000 books** (starting with a Week 1 sample of 30–50 books for client review, then batched imports with progress reports and an exceptions list) (`SOW-03` §3.ي) | P1 | C | Sample approved in W1; ≥95% of valid sources imported or explicitly reported with failure/scanned reasons |
| ~~FR-IMP-07~~ | ~~OCR pipeline for non-text scanned material~~ **Out of contract scope per `SOW-03` §7 (D-022):** scanned PDFs without text may be catalogued as image/PDF works (`has_text = false`), while OCR digitization is agreed separately if requested | Out | C | Scanned PDFs are cleanly classified as `pdf_scanned` by `audit` and can be published as PDF-view works |
| FR-IMP-08 | Dedicated **Al-Maktaba Al-Shamela («المكتبة الشاملة»)** importer supporting Shamela v4 SQLite (`master.db` + `<id>.db`) and Shamela v3 `.bok` databases, using Shamela's existing cataloging, volumes, printed pages, footnotes, and TOC as primary structure and linking companion PDFs when both exist (`SOW-03` §3.ي; ADR-0012) | P1 | C | Synthetic v4 SQLite and v3 `.bok` fixtures extract multi-volume HBIF with 100% TOC and page fidelity |

## 5. Search (SRCH)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-SRCH-01 | Unified search across work metadata and full page text, reaching exact pages directly across a single book, a collection, or the entire library (`SOW-03` §3.أ) | P1 | C | Returns both matching works and grouped in-page hits with deep links to the exact page |
| FR-SRCH-02 | Advanced Arabic text normalization handling hamza/alef forms, ta marbuta, alef maqsura, diacritics (tashkeel), tatweel, digit scripts, and definite-article (`الـ`) tokenization across indexing and querying (`SOW-03` §3.أ) | P1 | C | All golden normalization fixtures pass identically in Python and PHP; `الـ` variants match in `search:eval` |
| FR-SRCH-03 | Faceted filtering by **section, subject category, governorate (`المحافظة`), author/contributor, publisher/institution, publication year (Hijri/Gregorian), language, and availability** (`SOW-03` §3.أ) | P1 | C | Facet counts match filtered results including governorate facets |
| FR-SRCH-04 | Fast in-book search with direct jump-to-page and match highlighting | P1 | C | Clicking a hit opens the reader at that page with all occurrences highlighted on the original vocalized text |
| FR-SRCH-05 | Instant search suggestions while typing (work titles, people, categories, governorates) | P1 | R | Responds in under 100 ms p95; fully keyboard-accessible in RTL |
| FR-SRCH-06 | Original-text snippet re-projection preserving diacritics and original orthography around `<mark>` highlights | P1 | C | Snippets render original vocalized spelling with exact match boundaries |
| FR-SRCH-07 | Semantic ("search by meaning" — البحث بالمعنى) hybrid retrieval returning topically relevant passages even when wording differs (`SOW-03` §3.أ) | P1 | C | Conceptual query recall improves on the evaluation set; semantic blend is toggleable |
| FR-SRCH-08 | Advanced compound query builder (exact phrase, excluded terms, field-restricted clauses such as title/author) and scoped search (within a work, collection, category, or governorate) (`SOW-03` §3.أ) | P1 | C | Compound operators and scope chips filter works and page hits deterministically |
| FR-SRCH-09 | Anonymized search analytics in admin: top queries, **zero-result queries**, and click-through rate (180-day retention, no user IDs) (`SOW-03` §3.ك) | P1 | C | Zero-result report exports to Excel; zero PII stored with queries |
| FR-SRCH-10 | Admin-managed Arabic synonyms and Yemeni place/person spelling variants | P1 | R | Saving a synonym updates Meilisearch within 60 s |
| FR-SRCH-11 | Admin search-visibility control per work and user tier: configure whether a work enters full-text search, metadata-only search, snippet-only results, or is hidden from public search (`SOW-03` §3.أ) | P1 | C | `AccessResolver` and index filters enforce search visibility rules across guest, registered, and subscriber states |
| FR-SRCH-12 | **Cross-lingual semantic search** («البحث بلغة أخرى»): researcher queries in English (or other languages) retrieve semantically relevant Arabic works and page passages (`SOW-03` §3.أ; D-024) | P2 | C | Cross-lingual evaluation queries in English retrieve expected Arabic works with `recall@10 >= 0.65` |

## 6. Reader and personal research tools (READ)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-READ-01 | Professional multi-volume text reader with print-matching page numbers and permanent page/passage URLs | P1 | C | `/works/{slug}/read?v={vol}&p={seq}` opens the exact volume and printed page |
| FR-READ-02 | Collapsible RTL table-of-contents tree, go-to-page jump, keyboard shortcuts, and mobile swipe navigation | P1 | C | Left/right arrow keys and swipe gestures follow RTL reading direction |
| FR-READ-03 | Full saved reader customization (`SOW-03` §3.ب): font family, font size, text & background colors/themes (light, sepia, night/dark, custom presets), **page width**, and line spacing, persisted in the user's account across devices (and locally for guests) | P1 | C | Changing any typography/layout control updates live and syncs across devices when signed in |
| FR-READ-04 | In-reader full-text search with match navigation (see FR-SRCH-04) | P1 | C | — |
| FR-READ-05 | Bookmarks, stop positions, and automatic resume at the last read position synced across devices (`SOW-03` §3.ب) | P1 | C | Reopening a work on another device resumes at the user's latest saved position |
| FR-READ-06 | Multi-color text highlights (4+ colors) and private research notes synced across devices, resilient to text re-imports via quote+offset re-anchoring (`SOW-03` §3.ب) | P1 | C | Highlights and notes sync across devices and survive minor text corrections |
| FR-READ-07 | High-resolution PDF, manuscript, and historical-document facsimile viewer with pan/zoom and synchronized text-beside-image mode where both exist (`SOW-03` §3.ب) | P1 | C | Smooth zoom on mobile and desktop; side-by-side text + image view at `>= 1024px` |
| FR-READ-08 | Read-aloud («قراءة صوتية») inside the reader using Arabic speech synthesis with play/pause, speed control, and continuous page advance (`SOW-03` §3.ب) | P1 | C | Plays Arabic text cleanly when an Arabic voice is available and falls back gracefully otherwise |
| FR-READ-09 | Policy-enforced download and copy governance: multi-format download menu (`PDF`, `DOCX`, `TXT`, `EPUB` where available) enabled only for permitted formats and user tiers; view-only mode disables file downloads (`SOW-03` §2, §3.أ) | P1 | C | Unpermitted format or tier receives `403`; large copy actions optionally append attribution per policy |
| FR-READ-10 | "Report a text error" («الإبلاغ عن خطأ في النص») from any text selection inside the reader, routed to the editorial correction queue (`SOW-03` §4) | P1 | C | Selection creates an anchored report with work, volume, page, and quoted snippet |
| FR-READ-11 | Rich academic citation and deep-link sharing (`SOW-03` §3.ج): quote text with or without source attribution (work, author, volume, printed page) and with or without direct permalink, formatted or plain text, in common academic styles; permanent deep links to a **work, page, paragraph, or selected passage** that open directly to that exact spot; quick share to WhatsApp, social platforms, and email | P1 | C | Opening a shared passage permalink scrolls to and highlights the exact quoted passage; copy modes toggle reference, link, and formatting |
| FR-READ-12 | **Side-by-side comparison of two texts** («المقارنة بين نصّين جنبًا إلى جنب») inside the reader so researchers can inspect two works, editions, or volumes in parallel panes (`SOW-03` §4; D-024) | P1 | R | Split-pane reader loads a second work/volume with independent or locked scrolling on desktop/tablet |

## 7. Accounts and researcher workspace (USR)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-USR-01 | Frictionless reader/researcher registration and sign-in (email + password, email verification, password reset) (`SOW-03` §3.د) | P1 | C | Rate-limited; clean RTL forms; guest reading remains open for `public` works |
| FR-USR-02 | User profile, saved reader customization, and per-channel notification preferences (`SOW-03` §3.ب, §3.ز) | P1 | C | Users can toggle every active notification channel individually |
| FR-USR-03 | Personal research library (`SOW-03` §3.ب): **favorites («المفضلة»)**, last reading position, **personal reading history («سجل القراءة»)** with clear/pause privacy controls, bookmarks, highlights/notes, support receipts, and optional Pro subscription status | P1 | C | All personal lists paginate cleanly and remain strictly private to the user |
| FR-USR-04 | Personal reading lists (private or shareable via permalink), alongside admin-published curated reading lists (`SOW-03` §3.ب, §4) | P1 | C | Users create, reorder, and optionally share reading lists |
| FR-USR-05 | Saved searches (including compound filter rules) with optional notifications when newly published works match (`SOW-03` §3.أ) | P1 | C | Saved search digest alerts respect user notification preferences |
| FR-USR-06 | Academic citation export (`APA`, `Chicago`, `MLA`, Arabic traditional, `BibTeX`, `RIS`) for works, pages, and selected passages (`SOW-03` §3.ج) | P1 | C | Exported `BibTeX` and `RIS` files import cleanly into Zotero and Mendeley |
| FR-USR-07 | Self-service personal data export (JSON) and account deletion | P1 | R | Account deletion purges personal history/annotations and anonymizes accounting records |
| FR-USR-08 | Mandatory two-factor authentication (2FA) for admin and editorial staff roles (`SOW-03` §3.ك) | P1 | C | Staff accounts cannot access `/admin` until 2FA is enrolled and verified |

## 8. Access and availability governance (ACC)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-ACC-01 | Granular free-content access modes (`SOW-03` §2; ADR-0011): `public` (available to all — platform default), `registered` (signed-in users only), `search_only` (search with short snippets only, no full-page view), `metadata_only` (catalog entry only), and `institutional` (Phase 2). Hierarchical resolution: `work` → `collection` / `category` / `section` → `rights_holder` → `platform` | P1 | C | `AccessResolver` matrix tests cover every mode × scope × user tier × rights verification state |
| FR-ACC-02 | Admin policy management at platform, section, category, collection, rights-holder, and single-work levels, plus bulk apply | P1 | C | Bulk policy updates execute via queued jobs and record full audit entries |
| FR-ACC-03 | Clear Arabic guidance card when access requires sign-in (`registered`), institutional verification, or is restricted to snippets/catalog only (`search_only`, `metadata_only`) | P1 | C | Reader and work pages explain the exact availability rule and sign-in CTA without paid book paywalls |
| FR-ACC-04 | Per-work and per-policy **multi-format download and offline controls** (`SOW-03` §2): toggle online-view-only («للعرض دون تنزيل») vs permitted download formats (`pdf`, `docx`, `txt`, `epub`) and permitted user tiers (`public`, `registered`, `subscribers`), plus `allow_offline` for app caching | P1 | C | Each file download endpoint checks both format permission and user tier via `AccessResolver` |
| FR-ACC-05 | Scheduled embargo release (`free_after` date) automatically switching a restricted work to `public` | P1 | R | Daily scheduled job and runtime resolver check both honor `free_after` |
| FR-ACC-06 | Institutional access by verified academic/partner email domain with active date window | P2 | R | Verified `@university.edu.ye` users automatically unlock `institutional` items |
| FR-ACC-07 | Staff with `content.read_any` bypass reading restrictions for editorial review while respecting download audit rules | P1 | R | Editorial preview is logged and never leaks into public caches |

## 9. Financial support, Pro subscriptions, and payments (COM)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-COM-01 | Optional **Pro subscription plans** strictly for cost-bearing/advanced tools (such as expanded AI quotas), with core reading and search remaining free; plan tiers, currencies, prices, and feature quotas are 100% admin-managed (`SOW-03` §2; ADR-0011) | P1 | C | Admin can create, price, toggle, or hide all Pro plans without code changes |
| FR-COM-02 | Unified checkout and order state machine for **library support/donations** and **optional Pro subscriptions** (no book purchases or rentals; D-016) | P1 | C | Totals are validated server-side in integer minor units; human-readable reference `HRF-YYYY-NNNNNN` |
| FR-COM-03 | **Payment by receipt** («الدفع بالإيصال», live from launch): donor or subscriber transfers via configured bank/remittance accounts and uploads the transfer reference number and receipt image/PDF (`<= 5 MB`), with **duplicate-receipt detection** and admin notification (`SOW-03` §3.هـ) | P1 | C | Duplicate `(bank_account_id, transfer_reference)` or duplicate file hash is flagged `409`/warning; receipts stored on private disk |
| FR-COM-04 | Finance confirmation queue and audit log: confirm or reject with a reason; confirmation atomically records the donation (and optional donor wall entry) or activates the Pro subscription and notifies the user (`SOW-03` §3.هـ) | P1 | C | Single DB transaction; full confirmation history and notification dispatched |
| FR-COM-05 | Pro subscription lifecycle: activation on payment confirmation, 7-day expiry reminder, clean downgrade to free tier on expiry, and renewal via new order | P1 | C | Boundary-time tests verify activation, reminder, and graceful fallback to free quotas |
| FR-COM-06 | Optional promotional/scholarship codes for Pro subscriptions (percent or 100% waiver, validity window, usage limit) | P1 | R | Atomic usage counter; total never drops below zero |
| FR-COM-07 | Dedicated **Support & Donations** pages («دعم المشروع والتبرع») with admin-configured suggested tiers or custom free amounts and donor receipt confirmation (`SOW-03` §2) | P1 | C | Guests or signed-in users can submit preset or custom support amounts and receive confirmation |
| FR-COM-08 | **Electronic card payment** («الدفع بالبطاقة الإلكترونية») built behind a provider-agnostic `PaymentGateway` interface, **fully tested end-to-end in Sandbox Mode** (`SandboxCardGateway` + pluggable live adapter such as Moyasar), and ready for zero-code live activation from admin settings once the client provides merchant credentials (`SOW-03` §3.هـ; ADR-0008) | P2 | C | Full 3DS/callback/webhook/idempotency flow passes in Sandbox Mode; switching to a live gateway uses admin settings only |
| FR-COM-09 | Admin cancellation and refund recording for subscriptions/donations with audit trail | P1 | R | Refund updates payment/order status, revokes Pro quota boost if applicable, and logs actor and reason |
| FR-COM-10 | Financial support and Pro subscription reports with **Excel (`.xlsx`) export** (`SOW-03` §3.هـ) | P1 | C | Admin filters by date, method, currency, and status, and exports reconciled `.xlsx` sheets |
| ~~FR-COM-11~~ | ~~Publisher revenue shares (basis points) and royalty/partner split ledger~~ **Removed in `SOW-03` §1, §5 (D-016):** books are 100% free; publisher royalty splits are not needed | Out | C | Superseded by ADR-0011 |
| ~~FR-COM-12~~ | ~~Publisher payout records and publisher sales earnings view~~ **Removed in `SOW-03` §1, §5 (D-016):** no book sales or publisher payouts | Out | C | Superseded by ADR-0011 |
| FR-COM-13 | **Public Donor Thank-You Wall** («صفحة شكر للداعمين باختيارهم»): donors explicitly choose whether to appear on `/supporters` (by name or title, with optional moderated note) or remain anonymous (`SOW-03` §2; D-017) | P1 | C | Only confirmed donations with `is_public = true` appear on `/supporters`; admin can hide/moderate entries |

## 10. Artificial Intelligence (AI)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-AI-01 | Admin cataloging assistant (`SOW-03` §3.و): extracts bibliographic fields, suggests section/category/governorate and keywords, and drafts or translates the work abstract; suggestions remain flagged `ai_suggested` until human approval | P1 | C | Never auto-publishes; token count and cost logged per request |
| FR-AI-02 | Semantic embeddings pipeline for hybrid search (FR-SRCH-07) and cross-lingual retrieval (FR-SRCH-12) | P1 | C | Resumable batch job with pre-run cost estimate and budget guard |
| FR-AI-03 | **"Ask Huruf" («اسأل حروف»)**: answers researcher questions strictly from library content with direct citations to work, volume, and page, and **explicitly declares when no source is found** (`SOW-03` §3.و) | P2 | C | 100% of answers include clickable passage citations or an explicit no-source refusal; honors `AccessResolver` |
| FR-AI-04 | In-reader AI research helpers (`SOW-03` §3.و): summarize a chapter or paper, explain a technical/historical term, and introduce a mentioned person («التعريف بعلَم»), plus related-work suggestions, cached per target | P2 | C | Outputs carry AI disclosure labels, cite source pages where applicable, and reuse cached results |
| FR-AI-05 | Semantic related-works recommendations feeding FR-CAT-11 | P1 | C | — |
| FR-AI-06 | AI-assisted English translation of work titles/abstracts for editorial review (`SOW-03` §3.و) | P2 | C | Stored as draft until approved by an editor |
| FR-AI-07 | Complete AI & cost-feature governance (`SOW-03` §2, §3.و): per-feature on/off switch, audience selector (`public`, `registered`, `subscribers`), per-user daily/monthly quota, hard monthly spend ceiling with automatic shutoff, and live usage dashboard | P1 | C | Reaching the monthly cap immediately halts non-cached AI calls with `503` and alerts admins |

## 11. Internationalization (I18N)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-I18N-01 | Arabic-first native RTL experience with 100% of UI strings externalized in translation files from Day 1 (`SOW-03` §3.ك) | P1 | C | Lint rule blocks hard-coded UI literals; logical CSS properties enforced |
| FR-I18N-02 | English user interface (`/en`), translatable catalog metadata, and `hreflang` SEO tags (`SOW-03` §3.ط, §6) | P2 | C | Language switcher preserves current route and query context |

## 12. Yemeni knowledge exploration (EXP)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-EXP-01 | Interactive **Map of Yemen and its governorates** («خريطة اليمن ومحافظاتها») and places gazetteer (`SOW-03` §3.ط) | P2 | C | Clicking any Yemeni governorate or historical city displays its linked works, people, and events |
| FR-EXP-02 | Interactive **Historical Timeline** («خط زمني للفترات التاريخية») across Yemeni eras (Hijri and Gregorian) (`SOW-03` §3.ط) | P2 | C | Researchers filter works, manuscripts, documents, and people by historical period |
| FR-EXP-03 | **Biographical and Geographical Dictionary** («معجم الأعلام والأماكن») cross-linking Yemeni scholars/figures, places, and primary sources (`SOW-03` §3.ط) | P2 | C | Dedicated browse/search directory with cross-linked bibliographies |
| FR-EXP-04 | Thematic collections and curated reading pathways across Yemeni disciplines and governorates | P1 | C | Powered by FR-CAT-05 |

## 13. Sharing, community engagement, and notifications (ENG)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-ENG-01 | Editorial moderation queue for in-reader text-error reports (FR-READ-10) | P1 | C | Status workflow (`new`, `accepted`, `fixed`, `rejected`) with optional thank-you notification |
| FR-ENG-02 | Reader requests for missing Yemeni books/sources | P1 | R | Moderated admin queue; requester notified when fulfilled |
| FR-ENG-03 | **Moderated comments and reactions on works** («تعليقات وتفاعل على الأعمال»), supervised by admin before publication, with global and per-work enable/disable switches (`SOW-03` §3.ج) | P1 | C | Unapproved comments never appear publicly; disabling comments on a work or globally hides the form immediately |
| FR-ENG-04 | Email newsletter subscription with double opt-in and CSV/Excel export | P1 | R | — |
| FR-ENG-05 | Contact and copyright-notice form with anti-spam protection | P1 | C | Protected by Turnstile/honeypot and IP rate limits |
| FR-ENG-06 | Printable high-resolution **QR code** (`SVG` and `PNG`) per work for printed editions that opens its digital Huruf page directly (`SOW-03` §4) | P1 | C | Admin downloads print-ready QR assets; scanning resolves to the canonical permalink |
| FR-ENG-07 | **Request a printed copy** («طلب نسخة مطبوعة») from the owner or publisher whenever a work is marked print-available and has an assigned fulfillment contact/link (`SOW-03` §3.ج) | P1 | C | Work page shows the print-request form or direct WhatsApp/store handoff only when enabled on that work |
| FR-ENG-08 | Core notifications and announcements via **Email** and **In-Site / In-App** center (receipt status, subscription reminders, saved-search digests, editorial notices) with per-user preferences (`SOW-03` §3.ز) | P1 | C | Users control which notification categories they receive |
| FR-ENG-09 | **Extended notification channels** (`SOW-03` §3.ز): **Browser Web Push**, **Mobile/Desktop App Push**, and **optional WhatsApp Business** messaging, each with dedicated admin settings, enable/disable toggle, budget limits, and per-user opt-in controls | P2 | C | Every channel can be toggled independently in admin; WhatsApp uses a provider interface and defaults to off until enabled |

## 14. Partner institutions portal (PRT)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-PRT-01 | **Partner & Contributing Institutions Portal** («بوابة الجهات المشاركة», Filament `/portal`): universities, research centers, and publishers upload works and files for editorial review before publication, and view read/impact statistics for their contributions (`SOW-03` §3.ط) | P2 | C | Contributors only access their own institution's submissions and read counts; nothing publishes without Huruf editorial review |
| ~~FR-PRT-02~~ | ~~Publisher commercial sales and royalty earnings dashboard~~ **Removed in `SOW-03` §5 (D-016):** replaced by non-commercial read/impact statistics inside FR-PRT-01 | Out | C | Superseded by ADR-0011 |

## 15. Applications and offline access (APP)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-APP-01 | **Installable Progressive Web App (PWA)** from the website on mobile and desktop, with **offline reading for permitted works**, automatic sync of progress/highlights/notes on reconnect, and **offline storage space management** (`SOW-03` §3.ح; ADR-0013) | P2 | C | Offline airplane-mode test passes for permitted works; storage manager displays usage and clears cached works cleanly |
| FR-APP-02 | **Apple App Store and Google Play Store** builds (`Capacitor` wrapper) prepared and submitted under the client's store accounts (`SOW-03` §3.ح; store fees on client) | P2 | C | Signed release bundles and bilingual store assets ready for submission |
| FR-APP-03 | **Direct-download Desktop app (Windows & macOS via `Tauri`) and direct-download Android app (`.apk` via `Capacitor`/TWA)** hosted on `/apps` on the Huruf website, sharing the platform's offline reading, sync, and storage settings (`SOW-03` §3.ح; D-023, ADR-0013) | P2 | C | Signed Windows, macOS, and Android installers build in CI and download from `/apps` |

## 16. SEO and academic interoperability (SEO)
| ID | Requirement | Ph | L | AC |
|---|---|---|---|---|
| FR-SEO-01 | SSR/ISR public pages with canonical URLs, Open Graph cards, Schema.org JSON-LD (`Book`, `ScholarlyArticle`, `Person`, `Organization`, `BreadcrumbList`), and **academic search metadata (`Highwire Press citation_*` and Dublin Core meta tags)** so works index cleanly in Google Scholar and reference managers (`SOW-03` §3.ك, §4) | P1 | C | Work pages emit valid JSON-LD and `citation_title` / `citation_author` / `citation_publication_date` tags; Zotero browser connector detects full metadata |
| FR-SEO-02 | Split XML sitemaps, `robots.txt`, and Google Search Console / Google Scholar indexing readiness | P1 | C | Sitemap index covers all published works, people, categories, collections, and governorates |
| FR-SEO-03 | Permanent URLs and stable Arabic slugs for every work and page, with `301` redirects when a slug changes (`SOW-03` §3.ج) | P1 | C | Renaming a slug records a redirect row and responds `301` to the canonical URL |
| FR-SEO-04 | **Standard library cataloging export** («تصدير بيانات الفهرسة بمعايير مكتبية معروفة»): export bibliographic records in **MARC21 XML / MARC-JSON and Dublin Core XML** (alongside BibTeX/RIS) to prepare Huruf for linking with international library catalogs and OAI-PMH repositories (`SOW-03` §4; D-024) | P1 | R | Single-work and admin batch metadata exports validate against MARC21 XML and Dublin Core schemas |

---

## Non-functional requirements
| ID | Requirement |
|---|---|
| NFR-PERF-01 | Fast on weak networks and mobile 4G (`SOW-03` §3.ك): LCP < 2.5 s, CLS < 0.1, INP < 200 ms on home, work, search, and reader pages |
| NFR-PERF-02 | Keyword search p95 < 300 ms; hybrid/cross-lingual search p95 < 800 ms; typeahead suggestions p95 < 100 ms on the 3,000-work / ~1M-page corpus |
| NFR-PERF-03 | Reader page API p95 < 150 ms (cached) / < 400 ms (uncached) |
| NFR-SCALE-01 | Launch corpus ~3,000 works / ~700k–1M pages; architecture scales to 10,000+ works / 5M pages without redesign |
| NFR-AVAIL-01 | 99.5% monthly availability; configurable scheduled off-site backups from admin (default weekly, RPO <= 7 days, configurable to daily 24 h); RTO <= 8 h verified by a restore drill before launch |
| NFR-SEC-01 | TLS everywhere, OWASP ASVS Level 2 controls, mandatory staff 2FA, rate limiting / scraping protection, private signed media URLs, and pre-launch security audit (`SOW-03` §3.ك) |
| NFR-PRIV-01 | Data minimization; private reading history, bookmarks, and notes; anonymized search logs; user data export and account deletion |
| NFR-A11Y-01 | WCAG 2.2 AA compliance across public pages and the reader in all themes |
| NFR-I18N-01 | Native Arabic-first RTL layout and bidirectional rendering; vocalized Arabic typography without clipped diacritics |
| NFR-MAINT-01 | Green CI on `main`; >= 80% test coverage on domain-critical modules (`AccessResolver`, support/subscriptions, normalizer, Shamela/file import) |
| NFR-OBS-01 | Structured JSON logs, error tracking, uptime checks, queue monitoring, and backup/budget alerts |
| NFR-COST-01 | Lean base hosting (<= US$25/month at launch) and strict admin kill-switches + monthly caps on every variable-cost integration (AI, WhatsApp) |
