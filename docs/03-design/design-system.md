# Design system

Huruf should feel like a serious, modern Yemeni knowledge institution: calm, scholarly, and
trustworthy. It is not a bookstore template. Search comes first, the reading experience is
comfortable, and the Arabic typography is excellent.

The final palette and logo follow the client's identity (materials checklist M-08). The tokens
below are the working defaults until then.

## 1. Principles
1. **Search first.** The query box is the hero on the home page and is sticky in the header.
2. **Text first.** Typography carries the brand. Ornament is used sparingly: one gold accent and
   a subtle manuscript-inspired pattern in the hero and footer only.
3. **Calm density.** Information-rich catalog pages with generous whitespace and clear hierarchy.
4. **Native RTL.** Designed in RTL, not mirrored afterwards.
5. **Accessible by default.** AA contrast, keyboard paths, and reduced motion.

## 2. Tokens (CSS variables; Tailwind v4 `@theme`)
| Token | Light | Dark | Use |
|---|---|---|---|
| `--color-ink` | #1B2430 | #E8E6E1 | body text |
| `--color-muted` | #5B6573 | #A3A9B2 | secondary text |
| `--color-accent` | #7A1F2B (maroon) | #D0697A | links, primary buttons, focus |
| `--color-gold` | #B08A3E | #C9A55C | highlights, badges, dividers |
| `--color-surface` | #FFFFFF | #121418 | cards |
| `--color-paper` | #F7F3EC | #1A1D22 | page background, reader sepia |
| `--color-line` | #E3DDD2 | #2B3038 | borders |
| `--color-success` / `warning` / `danger` | #2E7D4F / #B26A00 / #B3261E | lighter variants | status |

- **Radius:** 6px (controls) and 12px (cards).
- **Shadow:** `0 1px 2px rgb(0 0 0 / .06)` (cards); a raised variant for menus.
- **Spacing:** a 4px base scale (Tailwind default).
- **Max content width:** 1200px. The reader uses its own measure.
- **Breakpoints:** Tailwind defaults. Test at 390px, 768px, 1280px.

## 3. Typography
| Role | Family | Size / line height | Weight |
|---|---|---|---|
| UI body | IBM Plex Sans Arabic | 16 / 1.7 | 400 |
| UI small | IBM Plex Sans Arabic | 14 / 1.6 | 400 |
| Headings | IBM Plex Sans Arabic | h1 32/1.35, h2 24/1.4, h3 20/1.45 | 700 / 600 |
| Display (hero brand) | Amiri | 44 / 1.2 | 700 |
| Reading text | Amiri (default) or Noto Naskh Arabic | 20 (16–28) / 2.0 | 400 |
| Numerals in the UI | Plex (tabular in tables) | | |

Rules:
- No letter-spacing on Arabic.
- Do not set Arabic text in all-caps-style Latin fonts.
- Mixed scripts use `<bdi>`.
- Diacritics need enough line height that marks don't clip; test with fully vocalized samples.

## 4. Components (shadcn/ui based; RTL-checked)
- **Foundation:** Button (primary, secondary, ghost, link), Input, Select, Combobox, Checkbox,
  Radio, Switch, Tabs, Dialog, Sheet (drawer from the start side), Popover, Tooltip, Toast,
  Badge, Skeleton, Pagination, Breadcrumb, Table.
- **Domain components:**
  - `SearchBar`: suggestions, keyboard navigation, semantic toggle.
  - `FacetPanel`: collapsible groups, counts, a year range slider (Hijri/Gregorian switch).
  - `WorkCard`: cover or a typographic placeholder with the section color, title, people,
    year, and access badge.
  - `PageHitCard`: work title, «ج/ص», snippet with `<mark>`.
  - `AccessBadge`: متاح للجميع / للمسجّلين / للمشتركين / شراء / فهرسة فقط.
  - `PaywallCard`, `PriceTag` (minor units → display).
  - `ReaderToolbar`, `TocTree`, `AnnotationPopover`.
  - `PersonChip`, `CategoryTree`, `CollectionHero`, `StatCounter`.
  - `ReceiptUploader`: drag and drop, preview, size and type checks.
  - `OrderStatusTimeline`.
  - `EmptyState` (illustration-free, text plus action), `ErrorState`.
  - `HijriGregorianDate`.
- Every component documents its props, states (loading, empty, error, success), and RTL notes in a
  short MDX file or a Storybook story (decided in S01).

## 5. Page templates
| Template | Key regions |
|---|---|
| Home | Hero search; section tiles (5); featured collections carousel; latest works grid; stats counters; news strip; support CTA |
| Listing | Breadcrumb; title and count; facet panel (start side, a sheet on mobile); results grid or list toggle; sort; pagination |
| Work | Cover, title block, people, metadata table; access card with CTA; TOC preview; actions (read, files, cite, share, QR, print order); related works |
| Person / Publisher | Header with dates or type; bio; works grouped by role or type |
| Reader | See `docs/02-architecture/reader.md` |
| Checkout | Order summary; method tabs (transfer, card); bank account cards with copy buttons; receipt form; status timeline |
| Account | Side nav; library tabs; orders table; preferences |

## 6. Motion and feedback
- Durations of 150–200 ms, ease-out. Respect `prefers-reduced-motion`.
- Skeletons for content; spinners only for actions under 1 s.
- Toasts for confirmations, and inline errors for forms.

## 7. Reuse from the Hadramout Center project
Review the Hadramout project's RTL layout primitives, header and footer patterns, cards, counters,
and the OG/SEO setup. Adopt them only after checking code quality and accessibility (task
S01-T02). Do not copy its branding.
