# Sitemap and user journeys

## Public site (apps/web)
Arabic routes have no prefix; English (P2) uses `/en/...`. The slug is the Arabic slug.

| Route | Page | Phase | Rendering |
|---|---|---|---|
| `/` | Home: search hero, sections, featured collections, latest works, stats, news | P1 | ISR 10 min |
| `/library` | All works with filters (section, category, person, publisher, year, access) and sort | P1 | SSR (searchParams) |
| `/search?q=` | Unified results: works and page hits, facets, semantic toggle | P1 | Client + SSR shell |
| `/sections/[section]` | Section landing (documents, manuscripts-books, theses-research, periodicals) | P1 | ISR |
| `/categories/[slug]` | Category with sub-categories and works | P1 | ISR |
| `/collections` and `/collections/[slug]` | Curated collections | P1 | ISR |
| `/works/[slug]` | Work page: metadata, people, TOC preview, access card, related, cite, share, QR, print link | P1 | ISR + client access card |
| `/works/[slug]/read?p=&v=` | Reader | P1 | Client (protected data) |
| `/works/[slug]/files` | PDFs and facsimiles viewer | P1 | Client |
| `/people/[slug]` | Person page | P1 | ISR |
| `/publishers/[slug]` | Publisher or institution page | P1 | ISR |
| `/serials/[slug]` | Newspaper or magazine with issues | P1 | ISR |
| `/events` and `/events/[slug]` | Conferences and seminars | P1 | ISR |
| `/news` and `/news/[slug]` | News | P1 | ISR |
| `/media` | Audio and video | P1 | ISR |
| `/pricing` | Plans and support options | P1 | ISR |
| `/checkout/[order]` | Payment: transfer instructions plus receipt upload; card (P2) | P1 | Client |
| `/support-huruf` | Donations | P1 | ISR + client |
| `/account/*` | Profile, library, bookmarks, notes, orders, subscription, preferences, data export, delete | P1 | Client |
| `/account/lists` and `/lists/[id]` | Reading lists | P2 | Client / ISR |
| `/ask` | Ask Huruf (AI) | P2 | Client |
| `/map` and `/places/[slug]` | Map and gazetteer | P2 | ISR |
| `/timeline` and `/periods/[slug]` | Timeline | P2 | ISR |
| `/pages/[key]` | About, objectives, publishing rules, copyright, privacy, terms, refund, FAQ | P1 | ISR |
| `/contact`, `/request-a-book` | Forms | P1 | Client |
| `/login`, `/register`, `/forgot-password`, `/reset-password`, `/verify-email` | Auth | P1 | Client |
| `/sitemap.xml`, `/robots.txt` | SEO | P1 | Route handlers |

## Admin panel (apps/api, Filament, `/admin`)
- **Dashboard:** status counts, pending reviews, pending receipts, import batches, top and
  no-result searches, AI spend.
- **Catalog:** Works, People, Publishers, Categories, Collections, Serials, Events, Tags.
- **Editorial:** Review queue, Error reports, Book requests, Reviews (P2).
- **Content:** Pages, News, Media.
- **Rights and access:** Rights holders, Rights records, Access policies (platform default, holder,
  bulk).
- **Import:** Batches (upload, results, review, approve, re-process).
- **Commerce:** Orders, Pending receipts, Payments, Plans, Subscriptions, Coupons, Donations, Bank
  accounts, Ledger and payouts (P2).
- **Reports:** Content, Reading, Search, Finance (Excel export).
- **People and security:** Users, Roles, Audit log.
- **Settings:** Site, Payments, AI, Search (synonyms), Backups, Integrations.

## Contributor portal (P2, Filament `/portal`)
My submissions, Submit a work, Files, Statistics, Earnings (rights holders).

---

## Journeys (each becomes a Playwright e2e spec)
| ID | Journey | Steps (happy path) | Phase |
|---|---|---|---|
| J1 | Search and read | Home → type «تاريخ حضرموت» → see works and page hits → open a hit → reader opens at the page with the term highlighted → next page → bookmark | P1 |
| J2 | Browse | Home → section «المخطوطات والكتب» → category → filter by century → work page → read | P1 |
| J3 | Register and resume | Open a registered-only work → paywall card "سجّل مجانًا" → register → verify email → back on the same page → close → reopen → resumes | P1 |
| J4 | Buy by bank transfer | Work (purchase mode) → "شراء" → order created → pick bank account → upload receipt plus reference → status «بانتظار التأكيد» → (J6) → notification → read full work | P1 |
| J5 | Subscribe | Pricing → yearly plan → transfer → confirmed → subscriber works unlocked → expiry reminder at day −7 | P1 |
| J6 | Finance confirms | Admin → Pending receipts → open receipt image → compare amount and reference → Confirm → order paid, access granted, user notified (under 2 minutes) | P1 |
| J7 | Editor publishes | Editor creates or imports a work → uploads PDF → submits → reviewer approves → librarian verifies rights → publishes → it appears on the site within 60 s | P1 |
| J8 | Import a batch | Librarian uploads 20 DOCX files → results with quality scores → reviews 2 → approves the batch → works become drafts in the review queue | P1 |
| J9 | Ask Huruf | `/ask` → question in Arabic → answer with 3 citations → click a citation → reader page | P2 |
| J10 | Card payment | Checkout → card (mada) → 3DS → webhook → paid → access | P2 |
| J11 | Contributor submits | Portal login → submit thesis plus PDF → status in review → librarian publishes → contributor sees stats | P2 |
| J12 | Map browse | `/map` → Hadramout → works list → work | P2 |
