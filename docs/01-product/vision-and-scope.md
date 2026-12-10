# Vision and scope

## Vision
Huruf («حروف») is the premier open digital reference for Yemeni knowledge across all Yemeni
governorates. A researcher types one query — in Arabic, by meaning, or even in another language —
and reaches the exact book, manuscript, historical document, thesis, or periodical page in seconds.
They read comfortably on web, desktop, or mobile (even offline where permitted), cite passages with
exact volume and printed-page references, compare editions side by side, ask the library questions
grounded in cited sources, and trust that every item is catalogued, rights-cleared, and preserved.

## From the client's brochure (primary source, preserved terms)
- **Name:** المكتبة الرقمية اليمنية «حروف» (`HORUF`), an electronic knowledge-bank program initiated
  by Dar Al-Wifaq Modern Publishing and Distribution since 2018 in partnership with Yemeni
  universities, publishers, academics, research centers, and scholarly associations.
- **Cover motto:** حروف يمانية تناثرت في بطون الكتب واجتمعت بين يديك في مكتبة رقمية شاملة.
- **Slogan:** الريادة في قواعد المعلومات اليمنية.
- **Vision:** تكوين بيئة معلوماتية علمية منظمة في جميع فروع المعارف اليمنية.
- **Mission:** خدمة الباحث الأكاديمي ومن في حكمه بتأمين قواعد معلومات علمية يمنية متخصصة على غرار
  قواعد المعلومات العالمية، وتقريبها للباحثين، والمساهمة في إثراء المحتوى العلمي اليمني والعربي في
  شبكة الإنترنت العالمية.
- **Five sections (per the brochure taxonomy spread and `NVX-HRF-2026-SOW-03` §3.ط; D-019):**
  1. **الوثائق** (`documents`): الوثائق الشخصية، الوثائق الحكومية والسياسية، الوثائق التعليمية،
     الوثائق الإدارية، وثائق متنوعة.
  2. **المخطوطات** (`manuscripts`): العلوم الشرعية، علوم اللغة والأدب، العلوم الإنسانية، العلوم
     التطبيقية، المعارف العامة.
  3. **الكتب** (`books`): العلوم الشرعية، علوم اللغة والأدب، العلوم الإنسانية، العلوم التطبيقية،
     المعارف العامة.
  4. **الرسائل والبحوث العلمية** (`theses_research`): رسائل الدكتوراه، رسائل الماجستير، بحوث
     الندوات، بحوث المؤتمرات، البحوث التكميلية.
  5. **الصحف والمجلات** (`periodicals`): الصحف اليومية، المجلات العلمية المحكمة، المجلات الثقافية
     والأدبية، المجلات السياسية والفكرية، مجلات المرأة والطفل.
- **Geographic scope:** pan-Yemeni across all governorates and regions, with governorate-level
  classification and search filtering from launch (D-020).
- **Publishing rules:**
  - scientific value;
  - not confidential;
  - does not incite strife;
  - Yemeni author or Yemeni subject;
  - author or publisher consent where intellectual property rights exist;
  - a formal agreement with the publishing or organizing body for periodicals, seminars, and
    conference proceedings.
- **Existing digital archive (`Q-02`, `Q-03`):** more than 700,000 pages compiled on **Al-Maktaba
  Al-Shamela («المكتبة الشاملة»)**, of which the initial ~3,000 books (in Shamela databases, PDF,
  and Word) are imported into Huruf during Phase 1. Long-term brochure targets cover +2M pages of
  books/research, 100k pages of manuscripts, and 500k pages of historical documents.

## What Huruf is (and is not)
- **It is** an open-access research library and scholarly database: rigorous cataloging, pan-Yemeni
  governorate taxonomy, Arabic full-text and semantic search, a customizable research reader,
  rights governance, voluntary donor support, and optional Pro subscriptions strictly for
  cost-bearing advanced tools (ADR-0011).
- **It is not** a paid e-book store, a rental shop, a copy of `ketabonline.com`, or an unmoderated
  social network.

## Users
- **Researchers, academics, and graduate students:** the primary users.
- **General readers** interested in Yemeni history, literature, and heritage.
- **Editorial and administrative staff:** editors, reviewers, librarian/content lead, finance
  officer, and platform administrator.
- **Supporters and Pro subscribers:** donors supporting the library and researchers subscribing to
  expanded cost-bearing AI quotas.
- **Contributing institutions** (universities, research centers, publishers): Phase 2 submission
  portal (`/portal`).

## Agreed scope by phase (`NVX-HRF-2026-SOW-03` v3.0 — Integrated Platform)
The client approved the complete **Integrated Platform (both phases)** (`D-015`). Earlier Start (`S`)
and Launch (`L`) proposal variants and book-sales/royalty features are superseded.

| Phase | Weeks | Target window | Outcome |
|---|---|---|---|
| **P1: Launch** | 1–12 | `2026-12-01` → `~2027-02-22` | Five sections and governorate classification; catalog and RTL Filament admin; granular free-access and multi-format download policies (`PDF`, `Word`, `TXT`, `EPUB`); Arabic keyword, compound, and semantic search; full research reader (saved customization, multi-color highlights, notes, bookmarks, favorites, reading lists, history, read-aloud, side-by-side text comparison, error reports, PDF/facsimile viewer); academic citations, deep-link passage sharing, moderated comments, QR codes, and print-copy requests; Google Scholar meta tags and MARC21/Dublin Core/BibTeX/RIS catalog export; AI cataloging assistant and cost/budget controls; donations (with opt-in donor thank-you wall) and optional Pro subscriptions via **receipt upload**; email and in-app notifications + announcements; ~3,000 books imported from **Al-Maktaba Al-Shamela, PDF, and Word** (linking PDFs to text); production launch |
| **P2: Completion** | 13–20 | `2027-02-23` → `~2027-04-19` | **Ask Huruf** (citation-grounded RAG), reader chapter/paper summaries, term explanations, and person lookups; **cross-lingual semantic search** (search in English/other languages to find Arabic content); **electronic card payment** built and tested in Sandbox Mode behind `PaymentGateway` (ready for instant live activation upon merchant credentials); **English UI** (`/en`); **partner/contributor portal** (`/portal`) and institutional access; **interactive Map of Yemen, Historical Timeline, and People & Places Dictionary**; **installable PWA, direct-download Windows/macOS Desktop (`Tauri`) and Android (`Capacitor`) apps** with offline reading, sync, and storage management, plus **Apple App Store and Google Play** submissions; **extended notifications** (Browser Push, App Push, and optional WhatsApp Business) |

## Out of scope (`NVX-HRF-2026-SOW-03` §7, unless separately agreed)
- External provider and consumption fees: hosting, domain registration, payment gateway fees, Apple
  and Google developer store accounts, AI API consumption, and WhatsApp Business messaging fees
  (paid directly by the client in the client's name; configured by Novixa at no extra charge).
- Separate native codebases per operating system (desktop and mobile apps are built from the
  platform itself via PWA, Tauri, and Capacitor; ADR-0013).
- Linguistic proofreading of book texts, and OCR / digitization of non-text scanned materials that
  have no text source (agreed separately after inspection; ADR-0012).
- Intellectual-property clearance of content itself (remains the owner's responsibility; the
  platform provides the rights registry and access controls to enforce it).

## Success criteria at Phase 1 launch
1. At least 95% of the ~3,000 delivered books (Shamela, PDF, Word) are imported with preserved
   structure, companion PDF links where provided, and verified metadata; every exception is
   documented with its reason in the batch reports.
2. Keyword search p95 is under 300 ms on the full corpus, and the evaluation set reaches
   `recall@10 >= 0.85`.
3. A donation or Pro subscription payment by receipt upload can be submitted and confirmed by
   finance in under 2 minutes of staff time, updating the donor wall (when opted in) or activating
   Pro quotas atomically.
4. Core Web Vitals pass on mobile 4G for home, work, search, and reader pages.
5. Client editorial staff can import, review, set access/download rules, and publish works
   independently after the launch training sessions.
