# Reader

Covers FR-READ-01..11, FR-ACC-03/04 and FR-APP-01. Route: `/works/[slug]/read?p={seq}&v={volume}&hl={query}`.

## Layout (RTL)
- **Top bar:** back to the work (the arrow points right), work title (truncated), volume picker,
  page indicator «ص 45 (45/412)», a search icon, and the settings sheet.
- **TOC drawer:** on the right (start side), collapsible; a tree with the current section
  highlighted.
- **Page body:** reading measure 60–75 characters, the Amiri font by default, line height 2.0,
  justified text with `text-align: justify; text-justify: inter-word` (no hyphenation). Footnotes
  appear below a divider.
- **Bottom bar (mobile):** previous and next (swipe too), a progress bar filling right to left,
  bookmark, notes, and share or cite.
- **Paywall card:** replaces the page body when the page is not in the preview. It shows the
  options from `offers` (register, subscribe, buy, rent) in Arabic.

## Behavior
- Fetch the current page plus prefetch the next 2 pages (`/pages?from=&to=`). Keep a cache of 10
  pages in memory. Never persist protected text to localStorage. In P2, the PWA offline cache for
  subscribers is encrypted and limited.
- **Keyboard:** ← next page and → previous page (RTL logic), `/` focuses search, `b` toggles the
  bookmark, `t` toggles the TOC. All of these are announced to screen readers.
- **Resume:** guest progress goes to localStorage `{slug: seq}`. Logged-in progress uses PUT
  `/me/progress`, debounced to 5 s, and on page hide.
- **Highlights from search:** `hl` is normalized and matched against the page with
  `normalize_with_offsets` (same algorithm as snippets), and the matches are wrapped in `<mark>`.
- **Annotations:** text selection opens a popover (highlight color, note, copy with citation,
  report error). Anchors use a text-quote selector `{quote, prefix, suffix}` plus character
  offsets and the page `content_hash`.
- **Copy limit:** `copy` event, see `access-and-commerce.md` §3.
- **Preferences:** font size (16–28px in 5 steps), theme (light #FFFFFF, sepia #F7F1E3, dark
  #121212), line height (1.8, 2.0, 2.2), font (Amiri or Noto Naskh). Stored in localStorage and in
  `users.preferences.reader`.
- **Read-aloud (P2):** `speechSynthesis` with an `ar-*` voice when available; sentence chunking;
  highlight of the current sentence; continues to the next page.
- **Files view:** pdf.js viewer for the volume PDF. Facsimiles use an image viewer with zoom and
  pan. Side by side with the text at ≥1024px when `has_facsimile`.

## Performance
- The reader route JS bundle stays under 120 KB gzipped (excluding pdf.js, which loads lazily).
- The page API p95 must meet NFR-PERF-03. Public pages are cached at the edge; protected ones are
  not.
- Arabic font subsetting comes from `next/font`, plus `font-display: swap`, and the reading font
  is preloaded on the reader route only.

## Accessibility
- Page text sits in `<article lang="ar" dir="rtl">` and footnotes in `<aside>`.
- The visible focus and controls have Arabic `aria-label`s.
- Contrast passes AA in all three themes.
- Zoom up to 200% with no horizontal scroll at 320px.
