# Sitemap and user journeys

## Public site (`apps/web`)
Arabic routes have no locale prefix; English (Phase 2) uses `/en/...`. Slugs are stable Arabic
slugs with `301` redirect history (FR-SEO-03).

| Route | Page | Phase | Rendering |
|---|---|---|---|
| `/` | Home: search hero, the **5 library sections**, governorate quick-filter, featured collections & curated reading lists, latest works, counters, announcements/news, support CTA | P1 | ISR 10 min |
| `/library` | All works with faceted filters (**section, category, governorate, person, publisher, year, format, availability**) and sort | P1 | SSR (`searchParams`) |
| `/search?q=` | Unified search: works + direct page hits, facets (including governorate), compound query builder, semantic toggle, and cross-lingual mode (P2) | P1 (+P2 cross-lingual) | Client + SSR shell |
| `/sections/[section]` | Section landing for each of the **5 sections**: `documents`, `manuscripts`, `books`, `theses-research`, `periodicals` | P1 | ISR |
| `/categories/[slug]` | Category with sub-categories and works | P1 | ISR |
| `/governorates` and `/governorates/[slug]` | Pan-Yemeni governorates and regions index + works per governorate (interactive map added in P2) | P1 | ISR |
| `/collections` and `/collections/[slug]` | Curated collections and editorial reading lists («قوائم قراءة منتقاة») | P1 | ISR |
| `/works/[slug]` | Work page: bibliographic & Scholar metadata, contributors, governorates, TOC preview, free read CTA, multi-format download menu (`PDF`, `DOCX`, `TXT`, `EPUB` per policy), cite/export (`BibTeX`, `RIS`, `MARC21`, `DC`), deep-link share, QR code, print-copy request, moderated comments, related works | P1 | ISR + client actions |
| `/works/[slug]/read?v=&p=&sel=` | Research reader: TOC, customizable typography & page width, multi-color highlights & notes, read-aloud, error reporting, passage deep-link highlighting, and **side-by-side comparison mode** (`?compare=<slug2>`) | P1 | Client |
| `/works/[slug]/files` | High-res PDF, manuscript, and historical-document viewer (with side-by-side text where available) | P1 | Client |
| `/people` and `/people/[slug]` | Authors and historical figures (enriched into «معجم الأعلام» in P2) | P1 (+P2 dictionary) | ISR |
| `/publishers` and `/publishers/[slug]` | Publishers, universities, research centers, and partner institutions | P1 | ISR |
| `/serials` and `/serials/[slug]` | Newspapers and magazines with their chronological issues | P1 | ISR |
| `/events` and `/events/[slug]` | Conferences and seminars with their research papers | P1 | ISR |
| `/news` and `/news/[slug]` | Platform news, events, and announcements | P1 | ISR |
| `/media` | Audio and video recordings linked to works, people, and events | P1 | ISR |
| `/support-huruf` | Financial support & donations (suggested tiers or custom free amount, receipt upload, Sandbox/live card in P2, opt-in donor wall checkbox) | P1 | ISR + client |
| `/supporters` | Public Donor Thank-You Wall («صفحة شكر للداعمين باختيارهم» — opt-in confirmed supporters only) | P1 | ISR |
| `/pricing` | Optional Pro subscription plans for expanded cost-bearing AI/research features (core library reading & search highlighted as free) | P1 | ISR |
| `/checkout/[order]` | Support or Pro subscription payment: bank/remittance instructions + receipt upload (P1); Sandbox/live card checkout (P2) | P1 (+P2 card) | Client |
| `/account/*` | Profile, **favorites**, **personal reading lists**, **reading history**, bookmarks, highlights & notes, saved searches, support/subscription receipts, notification channels, reader defaults, data export, delete | P1 | Client |
| `/lists/[slug]` | Public shared reading list (editorial or researcher-shared) | P1 | ISR |
| `/ask` | «اسأل حروف» — AI research assistant grounded in cited library pages | P2 | Client |
| `/map` and `/places/[slug]` | Interactive Map of Yemen & governorates + historical places gazetteer | P2 | ISR |
| `/timeline` and `/periods/[slug]` | Interactive Historical Timeline of Yemeni eras | P2 | ISR |
| `/apps` | Applications download hub: one-click PWA install, **Windows & macOS Desktop downloads (`Tauri`)**, **Android `.apk` download**, offline storage guide, and App Store / Google Play badges | P2 | ISR |
| `/pages/[key]` | About, vision & objectives, publishing rules, copyright, privacy, terms, support policy, FAQ | P1 | ISR |
| `/contact`, `/request-a-book` | Contact / copyright notice and missing-book request forms | P1 | Client |
| `/login`, `/register`, `/forgot-password`, `/reset-password`, `/verify-email` | Authentication | P1 | Client |
| `/sitemap.xml`, `/robots.txt` | SEO & Google Scholar crawling | P1 | Route handlers |

## Admin panel (`apps/api`, Filament `/admin`)
- **Dashboard:** work counts across the 5 sections & governorates, pending editorial reviews,
  pending donation/subscription receipts, import batches (`X / 3,000`), top & **zero-result**
  searches, AI & notification spend vs monthly cap.
- **Catalog:** Works (type-aware), People, Publishers & Partner Bodies, Categories (5-section tree),
  Governorates & Places, Collections & Curated Reading Lists, Serials, Events, Tags, MARC21/DC
  export.
- **Editorial & Moderation:** Review queue (`draft` → `in_review` → `published`), Text-error
  reports, Moderated work comments (with global/per-work toggle), Print-copy requests, Book
  requests.
- **Content & Announcements:** Static pages, News & announcements (web/app banners), Audio/video
  media.
- **Rights & Access:** Rights holders, Per-work rights records & attachments, Granular access &
  multi-format download policies (`PDF`, `DOCX`, `TXT`, `EPUB` per tier, plus search visibility and
  bulk apply).
- **Import:** Al-Maktaba Al-Shamela (`.db`/`.bok`), PDF, and Word batches — upload, quality scores,
  companion PDF linking, authority matching, approve, re-process.
- **Support & Subscriptions:** Donations, Public donor wall moderation, Pro subscription plans &
  quotas, Promo codes, Pending receipt confirmations (with duplicate flags), Payment methods &
  Sandbox/live card gateway settings.
- **Reports (Excel `.xlsx`):** Content & governorates, Reading stats, Search & zero-result queries,
  Donations & Pro subscriptions.
- **People & Security:** Users, Roles & granular permissions, Staff 2FA enforcement, Sensitive
  operations audit log.
- **Settings:** Site identity, Cost-bearing feature switches & monthly budget caps (AI, WhatsApp),
  Notification channels (Email, Web/In-App, Browser Push, App Push, WhatsApp), Search synonyms,
  Scheduled backups.

## Partner institutions portal (P2, Filament `/portal`)
Institution overview, Submit a work & files for Huruf editorial review, Submission status &
reviewer notes, Read & citation impact statistics for the institution's published works.

---

## Key user journeys (Playwright E2E gates)
| ID | Journey | Steps (happy path) | Phase |
|---|---|---|---|
| J1 | Search, read & deep-link cite | Home → search «تاريخ حضرموت» → filter by governorate or section → open page hit → reader opens with match highlighted → select passage → copy formatted citation + permalink → open permalink in new tab at exact passage | P1 |
| J2 | Browse the 5 sections & compare | Home → section «المخطوطات» or «الكتب» → category → work page → open reader → open side-by-side comparison with a second work | P1 |
| J3 | Register, customize & sync | Open a `registered`-only work → prompt «سجّل مجانًا للقراءة» → register & verify → adjust font, theme, and page width → add multi-color highlight, note, and favorite → reopen and verify saved state & reading history | P1 |
| J4 | Support Huruf & donor wall | `/support-huruf` → choose preset or custom donation amount → opt in to public thank-you wall → pick remittance/bank account → upload transfer reference + receipt → status «بانتظار التأكيد» → confirmed in J6 → donor appears on `/supporters` | P1 |
| J5 | Optional Pro AI subscription | `/pricing` → select Pro plan (expanded AI quotas) → upload receipt → confirmed in J6 → expanded AI quota unlocked; core reading remains free before and after expiry | P1 |
| J6 | Finance confirms receipt | Admin → Pending receipts → inspect receipt image, duplicate check, and reference → Confirm → donation/subscription activated, audit logged, user notified (under 2 minutes) | P1 |
| J7 | Editorial workflow & rights | Editor creates/edits work → attaches rights record + companion PDF → submits → reviewer approves → librarian verifies rights & sets view-only or multi-format download policy → publishes → live with Google Scholar meta tags within 60 s | P1 |
| J8 | Import Shamela & Word/PDF batch | Librarian uploads Shamela DB / Word / PDF batch → inspects quality scores, TOC, and companion PDF links → approves batch → draft works appear in editorial queue | P1 |
| J9 | Ask Huruf & cross-lingual search | `/ask` → ask research question in Arabic → answer with clickable work/volume/page citations (or explicit refusal when ungrounded); `/search` → English query finds matching Arabic sources | P2 |
| J10 | Card payment (Sandbox / live) | Support or Pro checkout → choose electronic card → complete 3DS in Sandbox Mode → signed webhook + server re-fetch → confirmed idempotently | P2 |
| J11 | Partner institution submits | Partner logs into `/portal` → uploads research paper + PDF → Huruf reviewer/librarian approves and publishes → partner views read statistics | P2 |
| J12 | Map, timeline & offline app | `/map` → select Yemeni governorate → browse works; install PWA / download app from `/apps` → save permitted work for offline reading → read offline and sync highlights on reconnect | P2 |
