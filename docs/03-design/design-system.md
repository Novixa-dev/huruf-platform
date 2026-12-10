# Design system

Huruf («حروف» / `HORUF`) is a premier Yemeni scholarly institution: calm, authoritative, rooted in
Yemeni heritage, and effortless to read for hours. It is an open academic reference — never a
commercial e-commerce template. Search comes first, Arabic typography leads, and ornament stays
refined.

## 1. Brand identity (`D-026`, from official logo & brochure `M-08`)
The visual palette comes directly from the official Huruf (`حروف / HORUF`) mark — an arched Yemeni
window formed by Arabic calligraphy — and the five-section taxonomy spread in the client's brochure:
- **Calligraphic Arch Sage Green:** `#668766` (brand mark) paired with a deeper WCAG AA interactive
  forest sage (`#3D5A3E`) for primary buttons, active states, and text links on white/paper.
- **Fresh Yemeni Leaf Green:** `#B0CE80` (`HORUF` logotype & ornamental washes, used for soft pills,
  hero watermarks, and dark-mode accents).
- **Window Sky Blue & Sunlit Sand:** `#9CD9EB` (sky arch) and `#FACC94` (sunlit arch), used gently
  for highlights, badges, and callouts.
- **Five Brochure Section Accents (`D-019`):** each of the 5 library sections carries its brochure
  identity color (tuned for AA badge contrast) so researchers recognize document types at a glance.

## 2. Design principles
1. **Search first.** The unified search bar is the hero on `/` and stays accessible in the header.
2. **Text first.** Vocalized Arabic script has generous line-height so tashkeel never clips; subtle
   watermark geometry from the Huruf arch appears only in hero headers and footers.
3. **Calm scholarly density.** Rich bibliographic metadata, governorate chips, and facet counts with
   clean breathing room.
4. **Native RTL.** Built from the start with CSS logical properties (`ms-`, `me-`, `ps-`, `pe-`,
   `start-`, `end-`).
5. **Fast on weak networks & accessible.** WCAG 2.2 AA contrast (`>= 4.5:1`), minimal JS on catalog
   routes, full keyboard navigation, and `prefers-reduced-motion`.

## 3. Tokens (CSS variables; Tailwind v4 `@theme`)
| Token | Light | Dark | Purpose |
|---|---|---|---|
| `--color-ink` | `#1B2420` | `#E7ECE8` | Primary body & reading text |
| `--color-muted` | `#536159` | `#A2B0A7` | Secondary metadata & captions |
| `--color-brand` | `#668766` | `#8EB08E` | Official Huruf logo sage green (brand borders, icons, headers) |
| `--color-accent` | `#3D5A3E` | `#B0CE80` | AA-accessible primary buttons, links, focus rings (`>= 7.1:1` on white) |
| `--color-leaf` | `#B0CE80` | `#4A6634` | Soft brand badges, active pills, hero/footer calligraphic wash |
| `--color-sky` | `#9CD9EB` (text `#1E5670`) | `#35697A` | Info callouts, cross-lingual/AI badges |
| `--color-sand` | `#FACC94` (text `#6E4815`) | `#7A5626` | Text highlights, featured collection accents, donor badges |
| `--color-surface` | `#FFFFFF` | `#141917` | Cards, sheets, modals |
| `--color-paper` | `#F6F5EE` | `#0E1210` | Page background & warm scholarly reading surface |
| `--color-line` | `#DCE0D7` | `#26302B` | Subtle card & table borders |
| `--color-success` / `warning` / `danger` | `#2A7247` / `#A86208` / `#B3261E` | lighter AA variants | Status indicators |

### Five section tokens (matching the official brochure spread)
| Section key | Arabic | Brochure tint | AA foreground / badge |
|---|---|---|---|
| `documents` | الوثائق | `#76A7CC` | `#27577D` on `#EAF3FA` |
| `manuscripts` | المخطوطات | `#E89369` | `#8C3E19` on `#FDF0E9` |
| `books` | الكتب | `#83BF6D` | `#2F6620` on `#EEF7EA` |
| `theses_research` | الرسائل والبحوث العلمية | `#8F70B2` | `#543778` on `#F3EEF9` |
| `periodicals` | الصحف والمجلات | `#66AD95` | `#23634F` on `#E8F5F0` |

- **Radius:** `8px` (inputs, buttons) and `14px` (cards, panels).
- **Shadow:** `0 1px 2px rgb(27 36 32 / .06)` on cards; `0 8px 24px rgb(27 36 32 / .10)` on popovers.
- **Max container width:** `1240px`; reader measure configurable (`55ch` / `68ch` / `82ch` / `100%`).
- **Viewport verification:** test every UI change at `390px`, `768px`, and `1280px`.

## 4. Typography
| Role | Family | Size / line-height | Weight |
|---|---|---|---|
| UI body | `IBM Plex Sans Arabic` | `16px / 1.7` | `400` |
| UI secondary | `IBM Plex Sans Arabic` | `14px / 1.6` | `400 / 500` |
| Headings | `IBM Plex Sans Arabic` | `h1 32/1.35`, `h2 24/1.4`, `h3 20/1.45` | `700 / 600` |
| Hero display | `Amiri` | `42px / 1.25` | `700` |
| Reader body | `Amiri` (default) or `Noto Naskh Arabic` | `20px` (`16–30px`) / `2.0` (`1.8–2.3`) | `400` |
| UI numerals | Western digits (`0–9`, tabular in tables; D-004) | — | — |

Rules:
- Never apply `letter-spacing` or synthetic oblique/italic to Arabic script.
- Wrap mixed Arabic/Latin strings (ISBN, DOIs, English queries, URLs) in `<bdi>` or `dir="auto"`.
- Verify vocalized classical texts in all reader themes so harakat and shadda never collide.

## 5. Key domain components (`shadcn/ui` + RTL `DirectionProvider`)
- `SearchBar`: unified box, typeahead suggestions, semantic & P2 cross-lingual toggles, expandable
  compound query builder (exact phrase, exclude word, field filter).
- `SectionTile` (×5) & `GovernorateFilterBar`: visual browse across the 5 brochure sections and 22
  Yemeni governorates.
- `WorkCard`: cover or typographic section-tinted cover, title, contributors, Hijri/Gregorian year,
  governorate chip, and availability/format badges (`PDF`, `نص`).
- `PageHitCard`: work title, «ج/ص», and vocalized snippet with `<mark>`.
- `AvailabilityBadge`: «متاح للجميع»، «للعرض دون تنزيل»، «للمسجّلين مجانًا»، «فهرسة فقط».
- `DownloadFormatMenu`: lists `PDF`, `Word`, `TXT`, `EPUB` with per-tier availability states.
- `ReaderToolbar`, `ReaderCustomizationSheet` (font, size, colors, theme, page width, line spacing),
  `SideBySideComparePane`, `ReadAloudBar`, `TocTree`, `SelectionPopover` (4+ highlight colors, note,
  flexible citation/permalink share, report error).
- `CitationModal`: toggles for reference, permalink, formatting, academic styles (`APA`, `Chicago`,
  `MLA`, Arabic, `BibTeX`, `RIS`), and `MARC21`/`Dublin Core` record download, plus one-click
  WhatsApp share.
- `DonationCard`, `DonorWallGrid` (`/supporters`), `ReceiptUploader` (drag-and-drop, duplicate
  reference validation), and `OfflineStorageManager` (PWA/Desktop/Android).

## 6. Reuse from the Hadramout Center project
Reuse battle-tested RTL layout primitives, responsive drawers, counters, and OG/SEO helpers from
`hadramout-center.novixa.dev` after code-quality and `axe` verification (`S01-T02`), applying
Huruf's distinct green calligraphic identity.
