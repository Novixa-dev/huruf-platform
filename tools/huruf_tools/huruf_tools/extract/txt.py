"""Plain-text extraction with encoding detection (UTF-8, UTF-16, cp1256 and others)."""

from __future__ import annotations

import codecs
from pathlib import Path

from ..arabic import arabic_ratio
from ..model import ExtractionError, PageBreak, Paragraph, RawDocument


def decode_bytes(data: bytes, encoding: str | None = None) -> tuple[str, str]:
    """Decode bytes and return (text, encoding used).

    Order: explicit encoding, BOMs, strict UTF-8, then charset-normalizer. Arabic files saved by
    old Windows tools are usually cp1256; when the detector's guess is not Arabic but cp1256
    is, cp1256 wins (this avoids «ÇáßÊÇÈ» mojibake).
    """
    if encoding:
        try:
            return data.decode(encoding), encoding
        except (LookupError, UnicodeDecodeError) as exc:
            raise ExtractionError("decode_failed", f"{encoding}: {type(exc).__name__}") from exc
    if data.startswith(codecs.BOM_UTF8):
        return data[len(codecs.BOM_UTF8) :].decode("utf-8", errors="replace"), "utf-8-sig"
    if data.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        return data.decode("utf-16", errors="replace"), "utf-16"
    try:
        return data.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        pass

    from charset_normalizer import from_bytes

    best = from_bytes(data).best()
    guess = (str(best), best.encoding) if best is not None else None
    try:
        cp1256 = data.decode("cp1256")
    except UnicodeDecodeError:
        cp1256 = None
    if cp1256 is not None:
        ratio = arabic_ratio(cp1256)
        if ratio >= 0.5 and (guess is None or ratio > arabic_ratio(guess[0]) + 0.2):
            return cp1256, "cp1256"
    if guess is None:
        raise ExtractionError("decode_failed", "unknown encoding")
    return guess


def extract_txt(path: Path, *, encoding: str | None = None) -> RawDocument:
    text, used = decode_bytes(path.read_bytes(), encoding)
    raw = RawDocument(format="txt", metadata_hints={})
    if used not in ("utf-8", "utf-8-sig"):
        raw.warnings.append(f"encoding:{used}")
    pages = text.replace("\r\n", "\n").replace("\r", "\n").split("\f")
    for i, page in enumerate(pages):
        if i:
            raw.blocks.append(PageBreak())
        raw.blocks.extend(Paragraph(line.strip()) for line in page.split("\n") if line.strip())
    if not raw.paragraphs():
        raise ExtractionError("no_text", "the file is empty")
    return raw
