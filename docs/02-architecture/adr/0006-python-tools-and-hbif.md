# ADR-0006: Python extraction tools emitting HBIF JSON; Laravel only ingests

- **Status:** Accepted
- **Date:** 2026-11-20
- **Related:** FR-IMP-*

## Context
About 3,000 client books in unknown mixed formats. Extraction quality is the biggest delivery
risk. The best document libraries (PyMuPDF, python-docx, charset-normalizer, Tesseract bindings)
are in Python.

## Options considered
1. **PHP-only extraction:** one runtime, but much weaker DOCX, PDF, and Arabic tooling.
2. **Python tools plus a JSON contract (HBIF):** best tooling; extraction can be tested
   independently and re-run offline; Laravel stays simple.
3. **A third-party conversion SaaS:** cost, confidentiality concerns, and uneven Arabic quality.

## Decision
Option 2. HBIF 1.0 is defined by a JSON Schema in `tools/huruf_tools/huruf_tools/schemas/`. The
Python normalizer is the reference implementation, and the PHP port must pass the same golden
fixtures.

## Consequences
- **Positive:** reproducible imports (raw files, tool version, HBIF); fast iteration on samples.
- **Negative:** the api container must include Python 3 plus the package for admin uploads.
- **Follow-ups:** S02 adds the `huruf:import` command and the admin upload job.
