# huruf_tools

Python tooling for the Huruf book migration: the Arabic normalizer (reference implementation),
the corpus audit, and extraction of DOCX, DOC, TXT and PDF files into **HBIF** JSON, the contract
that `php artisan huruf:import` ingests.

- Architecture: `docs/02-architecture/import-pipeline.md` (ADR-0006)
- Normalization spec: `docs/02-architecture/search-and-arabic.md` §2 and §5
- Operating procedure: `docs/07-content/book-import-runbook.md`

## Install and test
```bash
make tools-install          # pip install -e "tools/huruf_tools[dev]"
make tools-test             # python3 -m pytest tools/huruf_tools -q
python3 -m huruf_tools --version
```
Python 3.12+. PyMuPDF (PDF support) is optional (`[pdf]` extra) and imported lazily. Legacy
`.doc` files need LibreOffice (`soffice`) on the PATH.

## Commands
```bash
python3 -m huruf_tools normalize "إِنَّ الْكِتَابَ"              # → ان الكتاب
python3 -m huruf_tools normalize "الْكِتَاب" --offsets           # key + source offsets (JSON)
python3 -m huruf_tools normalize "ﺍﻟﻜﺘﺎﺏ" --display              # clean_display → الكتاب
python3 -m huruf_tools audit data/raw/b01-sample --out data/reports/b01-sample
python3 -m huruf_tools extract data/raw/b01-sample --out data/hbif/b01-sample \
    [--page-marker-position end|start] [--target-page-chars 1800] [--encoding cp1256]
python3 -m huruf_tools validate data/hbif/b01-sample
```

| Command | Writes | Exit code |
|---|---|---|
| `audit` | `audit.json`, `audit-report.md` (counts and file names only) | 0, or 2 for a bad input path |
| `extract` | `<file>.hbif.json` per file, `extract-report.json` | 0, or 2 for bad arguments |
| `validate` | nothing (prints OK/INVALID per file) | 0 all valid, 1 any invalid, 2 nothing found |

## Modules
| Module | Job | I/O |
|---|---|---|
| `arabic.py` | `search_key`, `clean_display`, `normalize_with_offsets`, `source_span`, `fingerprint`, `arabic_ratio`, PDF repair helpers | none |
| `structure.py` | pages (PDF pages, page markers, page breaks, virtual pages) and TOC detection | none |
| `quality.py` | quality score and status (runbook §3) | none |
| `hbif.py` | build and validate HBIF 1.0 (`schemas/hbif-1.0.schema.json`) | reads the bundled schema |
| `formats.py` | format detection by magic bytes, sha256 | reads files |
| `extract/` | `docx`, `doc` (LibreOffice), `txt` (encoding detection), `pdf` (PyMuPDF) → `RawDocument` | reads files |
| `pipeline.py` | batch extraction, duplicates, `extract-report.json` | reads and writes |
| `audit.py` | batch audit and scenario A/B/C | reads and writes |
| `cli.py` | argument parsing and printing | argv, stdout |

## PDF text: what MuPDF gives us and what we repair
MuPDF orders right-to-left text by its position on the page. For correctly laid-out Arabic PDFs
the letters come out in logical order, but Arabic-Indic numbers come out reversed («٥٤٤١» for
«١٤٤٥»), brackets come out mirrored, final punctuation comes out at the start of the line, and
runs around Latin words or European digits come out in visual order. `fix_rtl_line()` repairs
those per line (warning `rtl_lines_reordered:N`). PDFs whose producer wrote Arabic left to right
extract with every right-to-left run reversed; `looks_reversed()` detects that on the whole
document and `unreverse_line()` restores it (warning `reversed_text_fixed`). Word-initial
lam-alef ligature artifacts («األول») are repaired; mid-word ones («السالم» for «السلام») cannot
be told apart from real words and are left for review. The tests in `tests/test_extract.py`
build real PDFs, so a MuPDF upgrade that changes this behavior fails the suite.

**Prefer DOCX or TXT sources over PDF whenever the client has both.**

## Rules
- The normalizer is a spec: add golden cases to `fixtures/arabic-normalization.golden.json`
  first, then change the code, then the PHP port; bump `NORMALIZER_VERSION` when output changes.
- Tests use synthetic text only. Never commit client files.
- Reports never contain book text (file names and numbers only); validation messages are cut
  to 80 characters.
