---
paths:
  - "tools/**/*"
  - "scripts/**/*.py"
---

# Python tools rules (tools/huruf_tools)

- **Python 3.12+.** Dependencies are declared in `tools/huruf_tools/pyproject.toml`; keep them
  minimal. `pymupdf` is optional and imported lazily.
- **Pure functions first.**
  - `arabic.py`, `structure.py`, and `hbif.py` must stay free of I/O.
  - Extractors return a `RawDocument` (paragraphs plus page breaks plus metadata hints).
  - Only `cli.py` touches argv and stdout.
- **The normalizer is a spec.**
  - Any change to `arabic.py` updates `fixtures/arabic-normalization.golden.json` first, then the
    code.
  - The PHP port in `apps/api` must pass the same fixtures.
  - Bump `NORMALIZER_VERSION` when output changes. Search must re-index when it changes.
- **HBIF output** must validate against `huruf_tools/schemas/hbif-1.0.schema.json`. Any schema
  change requires a version bump and an ADR.
- **Never print or log book text** beyond short snippets (max 80 chars) in reports. Reports go to
  `data/reports/` (gitignored).
- **Tests.**
  - `python3 -m pytest tools/huruf_tools -q` must pass.
  - Fixtures are synthetic. Never commit client files.
- **Formatting.** `ruff format` and `ruff check` clean.
