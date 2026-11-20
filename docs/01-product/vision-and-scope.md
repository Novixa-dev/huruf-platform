# Vision and scope

## Vision
Huruf (حروف) is the first digital reference for Yemeni knowledge. A researcher types one query and
reaches the exact book, page, manuscript, or document in seconds. They read comfortably on any
device, can ask the library a question and get an answer that cites its sources, and trust that
every item is catalogued, rights-cleared, and preserved.

## From the client's brochure (primary source, preserved terms)
- **Name:** المكتبة الرقمية اليمنية «حروف» (HORUF), a program of Dar Al-Wifaq Modern Publishing
  and Distribution since 2018. Partners: Yemeni universities, publishers, academics, research
  centers, and scholarly associations.
- **Vision:** تكوين بيئة معلوماتية علمية منظمة في جميع فروع المعارف اليمنية.
- **Mission:** خدمة الباحث الأكاديمي ومن في حكمه بتأمين قواعد معلومات علمية يمنية متخصصة على غرار
  قواعد المعلومات العالمية.
- **Slogan:** الريادة في قواعد المعلومات اليمنية.
- **Sections:**
  - الوثائق
  - المخطوطات والكتب (subjects: علوم شرعية، لغة وأدب، علوم إنسانية، علوم تطبيقية، معارف عامة)
  - الرسائل والبحوث العلمية
  - الصحف والمجلات
- **Publishing rules:**
  - scientific value;
  - not confidential;
  - does not incite strife;
  - Yemeni author or Yemeni subject;
  - author or publisher consent where rights exist;
  - a formal agreement with the publishing body for periodicals and conference proceedings.
- **Reported:** more than 700,000 pages added by end of 2022. The 2023–2026 plan covers 2M pages
  of books and research, 100k pages of manuscripts, and 500k pages of documents. What was achieved
  is an open question, Q-03.

## What Huruf is (and is not)
- **It is** a research library and database: rigorous cataloguing, Arabic search across metadata
  and full text, a reader, rights management, and sustainable access models.
- **It is not** a bookstore template, a copy of ketabonline.com, or a social network.

## Users
- **Researchers and graduate students:** the primary users.
- **General readers** interested in Yemen.
- **Editorial staff (Dar Al-Wifaq):** editors, reviewers, librarian, finance.
- **Contributing institutions** (universities, publishers): Phase 2 portal.
- **Rights holders:** they see reads and earnings in Phase 2.

## Scope by phase (Integrated path, the recommended contract)
| Phase | Weeks | Outcome |
|---|---|---|
| **P1: Launch** | 1–12 | Five sections; catalog and admin; Arabic keyword and semantic search; reader; accounts; access policies; subscriptions, purchases, and donations by **bank transfer with receipt**; the AI cataloging assistant; news, events, and media; SEO; the client's ~3,000 text books imported by Novixa; launch |
| **P2: Completion** | 13–20 | "Ask Huruf" (RAG) and summaries; **Moyasar card payments** (once the merchant account is approved); English UI; contributor portal and publisher dashboard; revenue shares and payouts; institutional access; map, timeline, and people dictionary; advanced research tools; reviews; read-aloud; PWA offline reading; store apps (Capacitor) |

### Contract paths
The client may choose a lighter path. Every story in `planning/backlog.md` is tagged with the
paths that include it.
- **S (Start):** five sections, search, reader, accounts, admin, rights, free and paid access with
  transfer payment, and the import.
- **L (Launch):** all of P1, plus card payments.
- **I (Integrated):** P1 and P2.

Deferred features can be added later at the same terms without a rebuild. The architecture keeps
every P2 feature additive.

## Out of scope (unless separately agreed)
- Proofreading of book text.
- Human transcription of scanned material. The OCR **tooling** is in P2 scope; human
  proofreading is not.
- Fully native mobile apps; the store apps are a Capacitor wrapper of the web app.
- Hosting, domain, gateway, app-store, and AI usage fees, which the client pays directly.

## Success criteria at launch (P1)
1. At least 95% of the delivered text books are published or in review with verified metadata.
   Every exception is listed in the batch reports.
2. Keyword search p95 is under 300 ms on the full corpus. The evaluation set reaches recall@10
   ≥ 0.85.
3. A purchase or subscription by bank transfer can be completed end to end, with finance
   confirmation, in under 5 minutes of staff time.
4. Core Web Vitals pass on mobile for the home, work, search, and reader pages.
5. Client staff can add, review, and publish a work without Novixa's help, after 3 training
   sessions.
