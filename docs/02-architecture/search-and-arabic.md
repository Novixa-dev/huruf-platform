# Search and Arabic text processing

Covers FR-SRCH-01..12, FR-AI-02, and FR-AI-05.

## 1. Goals (`NVX-HRF-2026-SOW-03` §3.أ)
Researchers must find the exact work and printed page regardless of:
- hamza and alef forms (`أ إ آ ٱ` ↔ `ا`);
- ya and alef maqsura (`ى ی` ↔ `ي`);
- ta marbuta (`ة` ↔ `ه`);
- diacritics (tashkeel), Quranic marks, and tatweel;
- definite article (`أداة التعريف «ال»`, e.g. `الكتاب` ↔ `كتاب`);
- Arabic-Indic, Extended Arabic-Indic, and Western digit scripts;
- presentation-form glyphs from legacy PDFs;
- conceptual wording differences (**search by meaning**, P1) and **queries written in English or
  other languages** retrieving Arabic works (**cross-lingual search**, P2).

Results always display the **original vocalized Arabic text** with matches highlighted, filtered by
**section, category, Yemeni governorate, author, publisher, and year**, while honoring admin
search-visibility policies (`FR-SRCH-11`). Keyword search p95 must stay under 300 ms on ~1M pages.

## 2. Normalization spec (Normalizer v1)
There is one spec with two implementations (Python in `tools/huruf_tools/huruf_tools/arabic.py` and
PHP in `apps/api/app/Domain/Search/ArabicNormalizer.php`), locked together by shared golden
fixtures (`tools/huruf_tools/fixtures/arabic-normalization.golden.json`).

**`search_key(text)`** processes text cluster by cluster so every output character maps back to its
exact source offset (`normalize_with_offsets`):
1. `NFKC` (presentation forms and ligatures become base letters; `ﷲ` → `الله`).
2. Remove tashkeel (`U+064B–U+065F`, `U+0670`, Quranic marks `U+0610–U+061A` and `U+06D6–U+06ED`).
3. Remove tatweel (`U+0640`) and every Unicode format character (`Cf`: ZWSP, ZWNJ, ZWJ, LRM, RLM,
   ALM, bidi controls, BOM, soft hyphen; D-007).
4. Map letters: `أ إ آ ٱ ٲ ٳ → ا` · `ى ی ې → ي` · `ک ڪ → ك` · `ۀ ە ہ → ه` · `ة → ه` (default on) ·
   optional `ؤ → و` and `ئ → ي` (default off).
5. Digits: `٠–٩` and `۰–۹` → `0–9`.
6. Lowercase Latin characters.
7. Keep letters and digits; replace punctuation/symbols with spaces; collapse whitespace and trim.

**Definite article (`الـ`) handling (`FR-SRCH-02`):**
Meilisearch's `localizedAttributes` is configured with `locales: ["ara"]` on all `*_norm` fields,
activating Meilisearch's Arabic Charabia segmenter, which splits proclitic `ال` (so querying `كتاب`
matches `الكتاب` and vice versa) without corrupting root words like `الله` or `الذي`, while keep-intact
offset projection in `normalize_with_offsets` highlights the full word cleanly. Evaluation cases in
`queries.ar.yaml` verify `الـ` recall (`>= 0.95`).

**`clean_display(text)`** maps presentation forms (`U+FB50–U+FDCF`, `U+FE70–U+FEFC`) to base letters
while preserving word ligatures (`ﷺ ﷻ ﷲ`), vocalization, tatweel, and original digits, and strips
invisible bidi junk.

**`fingerprint(text)`** is the `sha256` of the first 5,000 characters of `search_key(text)` for
near-duplicate detection across batches.

## 3. Meilisearch indexes
### `works` (published works whose `search_visibility != 'hidden'`)
- **Fields:** `id, slug, type, section, title, subtitle, title_norm, people_norm[], people[],
  publisher, publisher_norm, governorate_ids[], governorate_names[], keywords_norm[],
  description_norm, categories[], category_names[], person_ids[], publisher_id, serial_id,
  collection_ids[], available_formats[], year_gregorian, year_hijri, language, access_mode,
  search_visibility, has_text, has_pdf, popularity, published_at`.
- **searchableAttributes:** `title_norm, people_norm, keywords_norm, governorate_names,
  publisher_norm, description_norm`.
- **filterableAttributes:** `section, type, categories, governorate_ids, person_ids, publisher_id,
  serial_id, collection_ids, available_formats, year_gregorian, year_hijri, language, access_mode,
  search_visibility, has_text`.
- **sortableAttributes:** `published_at, year_gregorian, popularity, title_sort`.
- **localizedAttributes:** `[{attributePatterns: ["*_norm", "governorate_names"], locales: ["ara"]}]`.

### `pages` (pages of works whose `search_visibility` allows text indexing; ~700k–1M rows)
- **Fields:** `id (work_id-seq), work_id, work_slug, work_title, section, categories,
  governorate_ids, collection_ids, access_mode, search_visibility, volume, seq, printed_number,
  section_title, text_norm`.
- **searchableAttributes:** `text_norm, section_title`.
- **filterableAttributes:** `work_id, section, categories, governorate_ids, collection_ids,
  access_mode, search_visibility, volume`.
- **Hybrid & cross-lingual embedder:** multilingual embedding model selected during `S04-T09`
  benchmarking (supporting both Arabic conceptual similarity in P1 and English→Arabic cross-lingual
  retrieval in P2). Template:
  `"{{doc.work_title}} — {{doc.section_title}}: {{doc.text_norm|truncatewords: 300}}"`.

Zero-downtime re-indexing builds `works_v{n}` and `pages_v{n}` and atomically swaps aliases.

## 4. Compound queries, search visibility, and cross-lingual search
1. **Compound query builder (`FR-SRCH-08`):** compiles structured inputs (`phrase` exact match via
   quoted Meilisearch phrase syntax, `exclude` negative terms via `-term`, field-scoped rules via
   `attributesToSearchOn`, and scope filters `work_id` / `collection_ids` / `categories` /
   `governorate_ids`) strictly from whitelisted parameters.
2. **Admin search-visibility enforcement (`FR-SRCH-11`):**
   - `hidden`: excluded from public search indexes (`staff` admin search still sees it in Postgres).
   - `metadata_only`: indexed in `works`, excluded from `pages` (no full-text hits or snippets).
   - `registered_only`: `pages` hits and snippets are returned only to authenticated users; guests
     see the `works` metadata hit with a «سجّل مجانًا للبحث داخل النص» badge.
   - `full_text` (default): full `works` and `pages` hits per `AccessResolver::decide(SearchSnippet)`.
3. **Cross-lingual semantic search (`FR-SRCH-12`, Phase 2):**
   - When `mode=cross_lingual` (or automatic script detection sees a non-Arabic query such as
     `"history of Hadramout trade in the Indian Ocean"`), the pipeline runs **multilingual vector
     search** (`semanticRatio = 0.85`) paired with a cached lightweight **Arabic query expansion**
     (via `AiGateway` when enabled) so both conceptual passages and exact Arabic proper nouns match.
   - Gated by `FeatureGate('cross_lingual')` in admin settings.

## 5. Vocalized snippet re-projection (`FR-SRCH-06`)
Meilisearch returns match positions on `text_norm`. The API loads `pages.content` for the top 20
page hits in one query, maps normalized spans back onto the original vocalized text via
`normalize_with_offsets`, cuts a ~160-character window around the match, HTML-escapes the text, and
wraps exact words in `<mark>`.

## 6. Evaluation gate (`FR-SRCH-02`, `FR-SRCH-12`)
`tools/search-eval/queries.ar.yaml` (plus `queries.cross_lingual.yaml` in P2) is executed by
`php artisan search:eval`:
- Arabic overall `recall@10 >= 0.85`;
- Spelling & `الـ` definite-article variants `>= 0.95`;
- Conceptual Arabic hybrid queries `>= 0.60`;
- Phase 2 cross-lingual English→Arabic queries `>= 0.65`.
