---
paths:
  - "apps/web/src/**/*"
  - "apps/api/app/Filament/**/*"
  - "apps/api/lang/**/*"
  - "apps/web/messages/**/*"
---

# Arabic and RTL UI rules

- **Copy.**
  - Arabic copy follows `docs/03-design/ui-copy-arabic.md`: Modern Standard Arabic, respectful,
    concise, consistent terms from `docs/01-product/glossary.md`.
  - Never machine-translate UI strings without review. Flag new strings in the PR for the
    `arabic-ux-reviewer`.
- **Mixed text.** Mixed Arabic and Latin text (ISBN, URLs, English titles) is wrapped in
  `<bdi>`, or `dir="auto"` on inputs, to avoid bidi scrambling.
- **Numbers.** Western digits are the default in UI chrome (decision D-004). Book text keeps its
  original digits.
- **Dates.** Show Hijri (هـ) and Gregorian (م) for publication years where both exist; use
  `Intl.DateTimeFormat('ar-SA-u-ca-islamic-umalqura')` for Hijri.
- **Layout.**
  - Mirror layouts: sidebars on the right, back arrows pointing right.
  - Progress bars fill right-to-left.
  - Charts keep a numeric axis but put Arabic labels on the right.
- **Typography.**
  - UI line height 1.6; reading line height 1.9 to 2.1; reading measure 60 to 75 characters.
  - Never use letter-spacing on Arabic text, and never faux-bold or faux-italic it.
- **Filament** panels are set to Arabic locale and RTL; column labels come from translation files.
