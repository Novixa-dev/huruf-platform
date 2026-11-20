"""Extractors: one per source format, each returning a RawDocument.

Only `docx`, `doc` (via LibreOffice), `txt` and `pdf` are supported in v0.1. HTML, EPUB, RTF
and ODT are planned (HRF-050).
"""

from __future__ import annotations

from pathlib import Path

from ..formats import detect_format
from ..model import ExtractionError, RawDocument


def extract_file(path: Path, *, fmt: str | None = None, encoding: str | None = None) -> RawDocument:
    """Extract one file. Raises ExtractionError with a short reason code on failure."""
    fmt = fmt or detect_format(path)
    if fmt == "docx":
        from .docx import extract_docx

        return extract_docx(path)
    if fmt == "doc":
        from .doc import extract_doc

        return extract_doc(path)
    if fmt == "txt":
        from .txt import extract_txt

        return extract_txt(path, encoding=encoding)
    if fmt == "pdf":
        from .pdf import extract_pdf

        return extract_pdf(path)
    raise ExtractionError("unsupported_format", fmt)


__all__ = ["ExtractionError", "RawDocument", "extract_file"]
