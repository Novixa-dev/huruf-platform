# Client brief (confidential)

| | |
|---|---|
| Client | Dr. Mohammed bin Salem bin Ali Jaber (الدكتور محمد بن سالم بن علي جابر), project owner and authorized signatory |
| Affiliations | Dar Al-Wifaq Modern Publishing and Distribution House (program founder since 2018); Hadramout Center for Historical Studies, Documentation and Publishing |
| Project | المكتبة الرقمية اليمنية «حروف» (Huruf / HORUF) — pan-Yemeni digital library and research database across all Yemeni governorates |
| Provider | Novixa Software Engineering (نوڤيكسا لهندسة البرمجيات), Mukalla, Hadramout — coordinator Abdulrahman Redhwan |
| Authoritative scope | Final Scope of Work v3.0 (`NVX-HRF-2026-SOW-03`), Annex A to Software Development Agreement `NVX-HRF-2026-AGR-01` (supersedes Proposal v2.0 `NVX-HRF-2026-002` wherever they differ; D-015) |
| Approved path | **Integrated platform (Phase 1 + Phase 2)** — full scope; alternative Start/Launch paths and bookstore sales models are retired |
| Reference the client named | ketabonline.com, as inspiration only; do not copy it |
| Related Novixa work | `hadramout-center.novixa.dev` (Next.js, Arabic RTL); review reusable layout primitives without copying its branding |
| Communication | Dedicated WhatsApp project group (daily + Thursday weekly report), `info@novixa.dev` (formal approvals), Google Meet / Zoom (biweekly 30-min demos), live staging URL, shared Google Drive |

## Owner directives from the scope review (`NVX-HRF-2026-MOM-01` & `SOW-03`)
1. **100% free library content:** all works are free to browse, read, and search. There is no
   buying, selling, or renting of books, and no publisher revenue-share or payout accounting
   (D-016, ADR-0011).
2. **Granular access and download control:** admins decide per work, collection, category, or
   section whether an item is public to all, registered-only, view-online without download (the
   most common setting), search-snippets-only, or catalog-metadata-only, plus which download
   formats (`pdf`, `docx`, `txt`, `epub`) are allowed and for which user tiers.
3. **Financial support and optional Pro subscriptions:** dedicated pages for supporting/donating
   to Huruf (preset or custom amounts, with an opt-in public thank-you page for donors), plus an
   optional subscription strictly for cost-bearing/advanced tools (such as expanded AI quotas),
   fully configurable in the admin (D-017).
4. **Full cost governance:** every feature with an operating cost (especially AI tools and optional
   WhatsApp notifications) has an admin on/off toggle, audience selector, per-user usage limit,
   and hard monthly budget ceiling.
5. **Two payment flows:** receipt upload (bank transfer / remittance) works from Day 1 with
   duplicate detection; electronic card checkout is built and tested end-to-end in **Sandbox Mode**
   behind `PaymentGateway` and activated live via admin credentials once the client provides a
   merchant account (D-018, ADR-0008).
6. **Pan-Yemeni coverage:** Huruf covers all Yemeni governorates and regions; Hadramout content is
   one governorate within the national taxonomy (D-020).
7. **3,000-book corpus on Al-Maktaba Al-Shamela + PDF + Word:** the 700,000-page archive resides in
   Al-Maktaba Al-Shamela («المكتبة الشاملة»), and the ~3,000 books are part of it alongside PDF and
   Word files. Novixa builds dedicated importers preserving Shamela's cataloging/TOC and linking
   companion PDFs to text works when both exist (D-021, ADR-0012).
8. **Apps from the platform:** installable PWA, plus direct-download Desktop (Windows and macOS)
   and Android apps from the website with offline reading and sync for permitted works, followed by
   Apple App Store and Google Play Store publishing in Phase 2 (D-023, ADR-0013).

## Project team and governance (`NVX-HRF-2026-PMP-01`)
| Member | Focus | Ownership in Huruf |
|---|---|---|
| Abdulrahman Redhwan | Project coordinator · Backend, DB & system analysis | Single client point of contact, requirements, PostgreSQL schema, Filament admin, roles/permissions, access & support engine |
| Mohammed Ajrah | Full-Stack · Cloud infrastructure, DevOps & automation | Staging and production environments, CI/CD, backups, monitoring, book-import batch automation |
| Saeed Baqnanah | Full-Stack · Data, search & AI | Arabic normalizer and Meilisearch relevance, semantic and cross-lingual search, Ask Huruf, Al-Maktaba Al-Shamela data extraction |
| Ahmed Al-Kasadi | Full-Stack · Frontend, UX & apps | Visual design system, Next.js public site, reader and personal research tools, PWA / Tauri desktop / Capacitor mobile wrappers |

Novixa may also engage a specialist UI/UX designer during the design milestone under Novixa's
supervision at no extra cost to the client.

## Delivery frame and acceptance rules (`NVX-HRF-2026-AGR-01`)
- **Schedule:** target kickoff Tuesday `2026-12-01` (upon agreement signature and 1st milestone
  payment); **Phase 1 launch** in ~12 weeks (`~2027-02-22`); **Phase 2 completion** in ~20 weeks
  (`~2027-04-19`). Deadlines extend automatically by any delay in client materials or approvals.
- **Milestone Payments:** four ascending milestone installments (15% kickoff / 20% design approval /
  30% Phase 1 launch / 35% Phase 2 final delivery), flexible installments allowed after the first.
  Exact prices, personal remittance details, and commercial documents remain **outside this
  repository** (D-014).
- **Reporting & acceptance:** weekly progress report every Thursday (done, next, blockers, imported
  book count out of 3,000); biweekly 30-minute live review; open in-scope revisions on staging. If
  **10 working days** pass after a milestone demo without substantive objections or formal sign-off,
  Novixa may proceed to the next phase while preserving the client's right to later feedback.
- **Included post-launch:** 6-month bug-fix warranty, 3 months of free hosting/maintenance support,
  and 6 staff training sessions with recorded videos and an Arabic user guide.
- **Paid directly by the client (in the client's name):** hosting, domain, card payment gateway
  fees, Apple and Google developer store accounts, AI API consumption, and optional WhatsApp
  Business messaging fees (Novixa configures them and sets spend caps at no extra fee).
- **Code & IP:** all content and branding belong to the client at all times. Huruf source code and
  designs live in a private Novixa repository during development and transfer in full to the client
  upon completion of contract payments (Agreement Art. 8).

## Confidentiality rules
- Book files, Shamela databases, and client documents stay in `data/` (gitignored) or the client's
  shared storage — never in git, issues, PRs, or test fixtures.
- Never commit pricing figures, invoices, receipts, personal ID numbers, or personal bank/remittance
  details into this repository (D-014).
- Do not publish screenshots of client content without permission.
