# Open questions (client)

Status: `open` · `asked` (date) · `answered` (answer recorded and affected docs updated) ·
`assumed` (working assumption).

Most kickoff questions were answered during the November 2026 scope discussion and recorded in
`NVX-HRF-2026-MOM-01` (reviewed `2026-11-27`) and `NVX-HRF-2026-SOW-03` (v3.0).

| ID | Question | Answer / current assumption | Affects | Status |
|---|---|---|---|---|
| Q-01 | Is a Saudi commercial registration and linked Saudi bank account available for card acquiring (Moyasar)? | **Answered (2026-11-27):** Not available currently (may become available in the future). Card checkout is built and tested end-to-end in **Sandbox Mode** behind `PaymentGateway` and activated live once merchant credentials exist; receipt upload handles Day-1 donations and Pro subscriptions (D-018) | S05, S07, ADR-0008, ADR-0011 | answered |
| Q-02 | What formats are the ~3,000 books in, and how are they organized? | **Answered (2026-11-27):** Mostly PDF, plus Word (`DOCX`/`DOC`) and databases exported from **Al-Maktaba Al-Shamela («المكتبة الشاملة»)** with existing cataloging/TOC. Exact Shamela DB version tracked in Q-16 (D-021) | S00, S02–S05, ADR-0012 | answered |
| Q-03 | Where are the 700,000 pages mentioned in the brochure, and are the 3,000 books part of them? | **Answered (2026-11-27):** The 700,000 pages exist on Al-Maktaba Al-Shamela, and the ~3,000 books are part of that collection (D-021) | Import plan, ADR-0012 | answered |
| Q-04 | Is there an existing Huruf website or database to migrate? | **Answered (2026-11-27):** No legacy website or system requires migration | S00 | answered |
| Q-05 | What is the rights status of the works to be published? | **Answered (2026-11-27):** Only public-domain works or works authorized by their rights holders are published. Admin tracks source, permission basis, attachments, and availability scope per work; unverified items remain `metadata_only` | S02, S04, S05 | answered |
| Q-06 | Which works are free vs restricted, and what is the default access policy? | **Answered (2026-11-27):** All works are **100% free** (no buying, selling, or renting). Platform default is `public` online reading with download disabled unless permitted ("للعرض دون تنزيل" is the common rule), with full admin overrides (`public`, `registered`, `search_only`, `metadata_only`) and multi-format download controls (D-016) | S04, ADR-0011 | answered |
| Q-07 | How should subscriptions work if content is free? | **Answered (2026-11-27):** Core reading and search stay free; optional **Pro subscriptions** unlock or expand cost-bearing/advanced features only (such as expanded AI tools), with plans, prices, and quotas fully managed in the admin (D-017) | S05, ADR-0011 | answered |
| Q-08 | Are publisher/author revenue-share percentages needed? | **Answered (2026-11-27):** Cancelled — not needed because all books are free and there are no book sales (D-016) | S05, S08, ADR-0011 | answered |
| Q-09 | Can the editorial team provide 50–100 real search queries researchers use, with expected works? | Working assumption: Novixa drafts evaluation queries from the Week 1 sample and pilot batches; the client reviews them | S03 | open |
| Q-10 | Logo, visual identity, and domain name for Huruf? | **Answered on logo (2026-12-01):** Official Huruf (`حروف / HORUF`) logo and brochure palette received (sage green `#668766`, leaf green `#B0CE80`, sky blue `#9CD9EB`, warm sand `#FACC94`; D-026). Domain is not yet registered; client will share preferred domain to register in his name (Q-17) | S01, S03 | answered |
| Q-11 | Who approves milestones, and who are the daily admin users? | **Answered (2026-11-27):** Dr. Mohammed (or a delegate he designates) approves milestones directly; the daily editorial/admin team will be assigned later before launch | S00, S06 | answered |
| Q-12 | Should subscription revenue be distributed to rights holders by reads? | **Answered (2026-11-27):** No — publisher royalties and revenue ledgers are removed in SOW v3.0; subscriptions fund Pro AI/platform features only (D-016, D-017) | S08, ADR-0011 | answered |
| Q-13 | How do Huruf and Hadramout content («الخزانة الحضرمية») relate? | **Answered (2026-11-27):** Huruf is a national platform for Yemeni knowledge across **all Yemeni governorates**; Hadramout content is included as one governorate alongside all others, with governorate classification and filtering in P1 (D-020) | S01, S03, S09 | answered |
| Q-14 | Should the English UI be live at Phase 2 delivery, and who reviews translated taxonomy/static pages? | Confirmed in Phase 2 scope (`SOW-03` §3.ط, §6); AI-assisted drafts reviewed by client editorial staff before publishing | S08 | assumed |
| Q-15 | Who owns the Apple App Store and Google Play developer accounts and fees? | **Answered (2026-11-27):** Client owns and pays for Apple and Google store accounts directly in Phase 2 (`SOW-03` §3.ح, §7); Novixa prepares builds and store listings, plus direct-download PWA, Windows/macOS desktop, and Android packages from the site (D-023) | S10, ADR-0013 | answered |
| Q-16 | Which exact Al-Maktaba Al-Shamela database format does the client's archive use (Shamela v3 `.bok` Access Jet files, Shamela v4 SQLite `master.db` + `<id>.db`, or exported files), and how are companion PDFs named/matched to Shamela book IDs? | `huruf_tools` supports both SQLite v4 and `.bok` v3; confirm exact schema and PDF naming convention on the Week 1 sample (`b01-sample`) | S00-T08, S02, ADR-0012 | open |
| Q-17 | What is the client's preferred domain name (e.g. `huruf.org` / `horuf.org`), and which bank/remittance accounts should appear on the public Support & Pro Subscription page at Phase 1 launch? | Register domain in Dr. Mohammed's name and email; configure client's public support accounts in Filament settings before launch | S03, S05, S06 | open |

When an open question is answered:
1. Record the answer and date here.
2. Add or supersede a line in `tracking/DECISIONS.md`.
3. Update the docs, backlog stories, and sprint tasks it affects, then run `make check-docs`.
