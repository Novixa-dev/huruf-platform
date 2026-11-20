# Search and Arabic text processing

Covers FR-SRCH-01..11, FR-AI-02 and FR-AI-05.

## 1. Goals
Arabic queries must find the right works and pages regardless of:
- hamza and alef forms;
- ya and alef maqsura;
- ta marbuta;
- diacritics and tatweel;
- digit scripts;
- presentation-form glyphs from bad PDF extraction.

Results must render the **original** text, with diacritics and correct spelling, with the matches
highlighted. Keyword p95 must stay under 300 ms on about 1M pages.

## 2. Normalization spec
There is one spec with two implementations, plus golden fixtures shared by both. The rules are in
the `arabic-text-normalization` skill. The reference implementation is
`tools/huruf_tools/huruf_tools/arabic.py`.

**`search_key(text)`** works cluster by cluster (a character plus the combining marks after
it), so that every output character maps back to a source index and NFKC still composes
«ا + ٔ» into «أ». Each cluster goes through these steps, in order:
1. NFKC. Presentation forms and ligatures become base letters; for example ﷲ becomes الله.
2. Remove tashkeel: U+064B–U+065F, U+0670 (superscript alef), Quranic marks U+0610–U+061A and
   U+06D6–U+06ED.
3. Remove tatweel (U+0640) and every format character (Unicode category Cf): ZWSP, ZWNJ, ZWJ,
   LRM, RLM, ALM, bidi embeddings and isolates, BOM and soft hyphen (D-007).
4. Map letters:
   - أ إ آ ٱ ٲ ٳ → ا
   - ى ی ې → ي
   - ک ڪ → ك
   - ۀ ە ہ → ه
   - ة → ه (option `fold_teh_marbuta`, on by default)
   - ؤ → و and ئ → ي (option `fold_hamza_carriers`, off by default)
5. Digits: ٠–٩ and ۰–۹ → 0–9.
6. Lowercase Latin text.
7. Keep letters and digits; drop leftover combining marks; replace everything else with a
   space. Then, over the whole string: collapse runs of spaces and trim.

**`clean_display(text)`** cleans text without changing its meaning:
- maps presentation forms (U+FB50–U+FDCF and U+FE70–U+FEFC) to base letters, keeping the word
  ligatures U+FDF0–U+FDFF (ﷺ ﷻ ﷲ) as written; isolated and medial harakat forms become the
  combining mark alone;
- removes bidi controls (LRM, RLM, ALM, embeddings, isolates), BOM and soft hyphen;
- normalizes line endings (CRLF, CR, U+2028, U+2029 → LF);
- trims trailing spaces on each line.

It keeps diacritics, tatweel, ZWJ/ZWNJ, and the original digits.

**`fingerprint(text)`** (near-duplicate detection) is the sha256 of the first 5,000 characters
of `search_key(text)`, so copies that differ only in diacritics, hamza forms or punctuation match.

The golden fixtures (`tools/huruf_tools/fixtures/arabic-normalization.golden.json`) hold 34
search-key cases, 14 display cases and 5 offset cases; both implementations must pass all of
them.

`NORMALIZER_VERSION` (currently `1`) is stored with each index build and each import batch.

## 3. Indexes (Meilisearch)
### `works` (one document per published work, plus metadata-only works)
- **Fields:** `id, slug, type, section, title, subtitle, title_norm, people_norm[], people[],
  publisher, publisher_norm, keywords_norm[], description_norm, categories[] (ids), category_names[],
  person_ids[], publisher_id, serial_id, year_gregorian, year_hijri, language, access_mode,
  has_text, popularity, published_at`.
- **searchableAttributes:** `title_norm, people_norm, keywords_norm, publisher_norm,
  description_norm`, in this order.
- **filterableAttributes:** `section, type, categories, person_ids, publisher_id, serial_id,
  year_gregorian, year_hijri, language, access_mode, has_text`.
- **sortableAttributes:** `published_at, year_gregorian, popularity, title_sort`.
- **rankingRules:** `words, typo, proximity, attribute, sort, exactness, popularity:desc`.
- **localizedAttributes:** `[{attributePatterns: ["*_norm"], locales: ["ara"]}]`.
- **typoTolerance:** on; `minWordSizeForTypos {oneTypo: 4, twoTypos: 8}`. It is disabled on
  `year_*`.
- **Synonyms:** from `search_synonyms`, normalized with `search_key` before syncing.

### `pages` (one document per page of a text work; about 1M documents)
- **Fields:** `id (work_id-seq), work_id, work_slug, work_title, section, categories, access_mode,
  volume, seq, printed_number, section_title, text_norm`.
- **searchableAttributes:** `text_norm`, `section_title`.
- **filterableAttributes:** `work_id, section, categories, access_mode, volume`.
- `distinct` is applied at query time on `work_id` for the "best page per work" view.
- **Embedder (hybrid):** `default` with source `rest` or `openAi`, depending on ADR-0010. The
  documentTemplate is `"{{doc.work_title}} — {{doc.section_title}}: {{doc.text_norm|truncatewords: 300}}"`.
  The semantic ratio defaults to 0.4 and is configurable in settings.

Index settings are applied by `php artisan search:configure`. Re-indexing is zero-downtime: build
`works_v{n}` and `pages_v{n}`, then swap aliases. Meilisearch index swap is used, and the old index
is deleted after verification.

## 4. Query path
1. Normalize the query with `search_key`.
2. If it is empty after normalization, return an empty result.
3. Build filters only from whitelisted parameters; never pass raw user filter strings.
4. Run a multi-search: `works` (limit 20, with facets) plus `pages` (limit 20,
   `showMatchesPosition: true`, `attributesToRetrieve` without the text). Use hybrid when
   enabled.
5. For each page hit, decide `SearchSnippet` through `AccessResolver`. Denied hits keep the
   metadata but drop the snippet.
6. Re-project the snippet (§5).
7. Log the anonymized query (FR-SRCH-09).

## 5. Snippet re-projection (FR-SRCH-06)
Meilisearch returns match positions inside `text_norm`, which has no diacritics and folded
letters. To show the original text:
1. Load the original `pages.content` for the hits (at most 20 rows, one query).
2. Compute `normalize_with_offsets(content)`. It returns `key` (equal to `search_key(content)`)
   and `offsets[i]`, the source index of `key[i]`.
3. Map each match `(start, length)` in the key to `(offsets[start], offsets[start+length-1]+1)`
   in the source. Extend to word boundaries.
4. Cut a window of about 160 characters around the first match, escape it as HTML, wrap matches
   in `<mark>`, and return `snippet_html`.

The Python reference implements and tests `normalize_with_offsets`. The PHP port must match it,
and parity tests check the offsets as well.

## 6. Suggestions (FR-SRCH-05)
Prefix search on `works.title_norm`, `people` names, and category names. Limit 8, with a 100 ms
budget and a 60 s cache per normalized prefix.

## 7. In-book search (FR-SRCH-04)
Search `pages` with `filter: work_id = X`, sorted by `seq` after relevance trimming (top 200). The
response lists page hits with snippets. The reader opens `?p=seq&hl=<query>`.

## 8. Evaluation (quality gate)
- `tools/search-eval/queries.ar.yaml` holds 50–100 real queries. They are collected from the
  client in S00 (question Q-09) and from the sample books. Each entry has expected work and page
  IDs and a type (known-item, topical, person, place, spelling-variant, conceptual).
- `php artisan search:eval` reports recall@10, MRR, and nDCG@10 per type, and latency p50 and p95.
- Targets at launch:
  - recall@10 ≥ 0.85 overall;
  - spelling-variant ≥ 0.95;
  - conceptual ≥ 0.6 with hybrid on.
- Any normalization or ranking change must show the before and after metrics in its PR.

## 9. Fallback
If Meilisearch is down, `/search` falls back to PostgreSQL full-text on `works.title_norm`
(trigram plus `simple` tsvector), metadata only, with a banner. Health alerts fire.

## 10. Known limits and next steps
- Meilisearch has no Arabic stemming. Hybrid search and synonyms cover morphology. If the
  evaluation shows gaps on broken plurals or roots, add a light stem field (`text_stem`) built by an
  Arabic light stemmer in the import pipeline. This would be ADR-worthy.
- OCR text (P2) is indexed separately as `ocr: true` and down-weighted.
- The Quranic dagger alef (U+0670) is removed, so «ٱلْعَٰلَمِينَ» gives «العلمين», not the plene
  spelling «العالمين» (golden case SK-033). Removing it is right for common words such as «هٰذا»
  and «ذٰلك»; Quranic spellings rely on synonyms and hybrid search.
- A zero-width space between two words joins them (SK-028). Real texts rarely use it; revisit
  if the sample audit shows otherwise.
