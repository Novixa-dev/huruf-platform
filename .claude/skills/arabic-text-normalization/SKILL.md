---
name: arabic-text-normalization
description: Rules and workflow for Huruf's Arabic text normalization (display cleaning vs search keys), the golden fixtures, Python/PHP parity and re-index requirements. Use whenever code normalizes, compares, indexes, highlights or deduplicates Arabic text.
paths:
  - "tools/huruf_tools/**"
  - "apps/api/app/Domain/Search/**"
  - "apps/api/app/Domain/Import/**"
  - "apps/api/tests/**/Search/**"
---

# Arabic normalization in Huruf

There are two functions with different jobs. Never mix them up.

| Function | Use for | Keeps | Removes or maps |
|---|---|---|---|
| `clean_display(text)` | text stored in `pages.content` and shown to readers | letters as written, diacritics (tashkeel), tatweel, ZWJ/ZWNJ, original digits | bidi control chars, BOM, soft hyphen, presentation-form glyphs → standard letters (except ligature words like ﷺ), CRLF → LF, trailing spaces |
| `search_key(text)` | index fields `*_norm`, query normalization, dedupe fingerprints | letters and digits only | NFKC (per cluster: a character plus its marks); tashkeel and Quranic marks; tatweel; every format character (Cf: ZWSP, ZWNJ, ZWJ, LRM, RLM, ALM, BOM, soft hyphen…); أ إ آ ٱ → ا; ى ی → ي; ک ڪ → ك; ۀ ە ہ → ه; ة → ه; Arabic-Indic and Persian digits → 0-9; Latin lowercased; punctuation and symbols → space; whitespace collapsed |

Options (default in brackets): `fold_teh_marbuta` [true], `fold_hamza_carriers` (ؤ→و, ئ→ي) [false].

## Invariants
- `search_key(search_key(x)) == search_key(x)` (idempotent).
- `search_key` output contains no tashkeel, no tatweel, and no character outside letters, digits,
  and single spaces.
- `clean_display` never removes tashkeel.

## Workflow for any change
1. Edit `tools/huruf_tools/fixtures/arabic-normalization.golden.json` first: add the case with the
   expected output and a `note`.
2. Update `tools/huruf_tools/huruf_tools/arabic.py` and run
   `python3 -m pytest tools/huruf_tools -q -k arabic`.
3. Update the PHP port `apps/api/app/Domain/Search/ArabicNormalizer.php`. Its parity test reads the
   same JSON file.
4. Bump `NORMALIZER_VERSION` in both implementations. A changed search key means the Meilisearch
   indexes must be rebuilt: `php artisan search:reindex --swap`.
5. Record the change in `tracking/DECISIONS.md`.

## Snippets and highlighting
Meilisearch matches on normalized fields, so a highlight must be re-projected onto the original
text. Use `normalize_with_offsets()` (Python) or `ArabicNormalizer::withOffsets()` (PHP), which
return the key plus a map from key index to source index. See
`docs/02-architecture/search-and-arabic.md` §5.
