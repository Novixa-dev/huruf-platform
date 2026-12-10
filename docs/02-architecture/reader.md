# Research reader, citations, comparison, and offline storage

Covers FR-READ-01..12, FR-ACC-03..04, and FR-APP-01..03.
Primary route: `/works/[slug]/read?v={volume}&p={seq}&hl={query}&sel={start}-{end}&compare={slug2}`.

## 1. Layout (Arabic RTL)
- **Top bar:** back to work (arrow pointing right), work title, volume selector («الجزء 1»),
  printed-page indicator «ص 45 (45 / 412)», in-book search, **side-by-side compare** button,
  **read-aloud** toggle, multi-format download menu (`PDF`, `Word`, `TXT`, `EPUB` per policy), and
  the customization sheet.
- **TOC drawer:** collapsible on the start (right) side, showing the hierarchical volume/chapter
  tree with the active section highlighted.
- **Reading canvas:** `<article lang="ar" dir="rtl">` with configurable **page width** (narrow
  `55ch`, comfortable `68ch` default, wide `82ch`, full), `Amiri` or `Noto Naskh Arabic`,
  configurable font size (`16–30px`), line spacing (`1.8`, `2.0`, `2.3`), and theme/color presets
  (Light `#FFFFFF`, Yemeni Paper/Sepia `#F7F4EC`, Sage Soft `#F2F6F1`, Night `#121614`, plus custom
  text/background color pickers). Footnotes sit beneath a subtle divider.
- **Side-by-side comparison mode (`FR-READ-12`, `SOW-03` §4):** at `>= 1024px` (or stacked tabs on
  tablet), clicking «مقارنة مع نص آخر» splits the reading canvas into two synchronized or
  independently scrollable RTL panes so a researcher can compare two editions, a manuscript and its
  edited book, or two historical accounts side by side.
- **Access guidance card:** if a work is `registered`-only and the visitor is a guest beyond
  `preview_pages`, a calm Arabic card invites free registration («هذا العمل متاح للمسجّلين مجانًا»).

## 2. Account-synced customization and annotations (`FR-READ-03/05/06`)
- Reader customization (`font`, `fontSize`, `lineHeight`, `pageWidth`, `theme`, `textColor`,
  `bgColor`) persists locally for instant paint and syncs automatically to
  `users.preferences.reader` across all signed-in devices.
- **Resume & reading history:** stop position debounces to `PUT /api/v1/me/progress/{work}` every
  5 s and on `visibilitychange`, while updating the user's private `reading_history` (unless paused
  by the user; `FR-USR-03`).
- **Selection popover:** selecting text opens a floating RTL toolbar:
  1. **Multi-color highlight** (sage green, warm amber, sky blue, rose) + **private note**;
  2. **Copy quote / academic citation** (`FR-READ-11`);
  3. **Share passage permalink** (WhatsApp, X/Telegram/Facebook, email, or copy link);
  4. **AI explain term / introduce person** (Phase 2 `FR-AI-04`, when enabled);
  5. **Report a text error** (`FR-READ-10`).
- **Resilient anchoring:** highlights, notes, and passage deep links anchor via
  `{quote, prefix, suffix, start, end, content_hash}` with fuzzy fallback so annotations survive
  text corrections or Shamela re-imports.

## 3. Citations and deep-link passage sharing (`FR-READ-11`, `FR-USR-06`)
The citation/share dialog gives the researcher explicit toggles matching `SOW-03` §3.ج:
- **Include attribution:** on («تاريخ حضرموت السياسي — صلاح البكري، ج2، ص45») or off (raw quote);
- **Include direct permalink:** on (`/works/{slug}/read?v=2&p=45&sel=120-265`) or off;
- **Formatting:** rich formatted text / academic style (`APA`, `Chicago`, `MLA`, Arabic traditional,
  `BibTeX`, `RIS`) or plain stripped text;
- **One-click share:** WhatsApp, social platforms, email, or clipboard.
Opening a `sel=` permalink scrolls smoothly to the quoted span and pulses a temporary highlight.

## 4. High-res PDF, manuscript, and facsimile viewer (`FR-READ-07`)
- Lazy-loaded `pdf.js` viewer for companion PDFs and a tile/canvas zoom viewer for high-resolution
  manuscript and historical-document scans.
- Where both structured text (e.g. from Al-Maktaba Al-Shamela) and a companion PDF/scan exist
  (`has_text && has_pdf`), a **«النص بجوار الصورة»** toggle displays the searchable text pane beside
  the corresponding PDF/facsimile page (`>= 1024px`).

## 5. Read-aloud (`FR-READ-08`)
- Uses the Web Speech API (`speechSynthesis`) selecting the best available `ar-*` voice, chunking
  page text sentence by sentence, highlighting the active sentence, supporting `0.8x–1.5x` speed,
  and advancing automatically to the next page.

## 6. Offline reading & storage manager (`FR-APP-01..03`, `ADR-0013`)
- Available across the installable PWA, the `Tauri` Desktop app (Windows & macOS), and the Android
  app when `AccessResolver` grants `CacheOffline` (`allow_offline = true`) on a work.
- Pages, TOC, and bibliographic metadata are stored in IndexedDB; an offline mutation outbox queues
  new highlights, notes, bookmarks, and stop positions (`client_uuid`) and reconciles via
  `POST /api/v1/me/sync` when connectivity returns.
- The **Storage Manager** screen in app settings displays total bytes used, lists cached works with
  per-work size and "Remove offline copy" actions, and clears user caches automatically on sign-out.

## 7. Performance & accessibility
- Reader JS bundle `< 120 KB` gzipped (excluding `pdf.js`, loaded on demand).
- WCAG 2.2 AA contrast verified across all preset themes; full RTL keyboard shortcuts (`←` next
  page, `→` previous page, `/` in-book search, `b` bookmark, `t` TOC, `c` compare).
