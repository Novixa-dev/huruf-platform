"""DOCX extraction with python-docx: paragraphs in body order, styles, bold, page breaks."""

from __future__ import annotations

from pathlib import Path

from ..model import ExtractionError, PageBreak, Paragraph, RawDocument
from .hints import property_hints


def _is_on(element, tag: str, qn) -> bool:
    """True when a run property such as <w:b/> or <w:bCs/> is present and not switched off."""
    found = element.find(qn(tag)) if element is not None else None
    if found is None:
        return False
    return found.get(qn("w:val"), "true").lower() not in ("0", "false", "off")


def _runs(element, qn):
    """Runs of a paragraph in order, including runs inside hyperlinks, insertions and fields,
    but not runs nested in drawings or text boxes (their text is often duplicated)."""
    for child in element:
        if child.tag == qn("w:r"):
            yield child
        elif child.tag != qn("w:pPr"):
            yield from _runs(child, qn)


def _paragraph_blocks(p_element, style: str | None, page_break_before: bool, qn) -> list:
    blocks: list = [PageBreak()] if page_break_before else []
    text_parts: list[str] = []
    bold_flags: list[bool] = []

    def flush() -> None:
        text = "".join(text_parts).strip()
        if text:
            blocks.append(Paragraph(text, style, bool(bold_flags) and all(bold_flags)))
        text_parts.clear()
        bold_flags.clear()

    for run in _runs(p_element, qn):
        rpr = run.find(qn("w:rPr"))
        bold = _is_on(rpr, "w:b", qn) or _is_on(rpr, "w:bCs", qn)
        for child in run:
            if child.tag == qn("w:t"):
                text_parts.append(child.text or "")
                if (child.text or "").strip():
                    bold_flags.append(bold)
            elif child.tag == qn("w:tab"):
                text_parts.append("\t")
            elif child.tag == qn("w:br"):
                if child.get(qn("w:type")) == "page":
                    flush()
                    blocks.append(PageBreak())
                else:
                    text_parts.append("\n")
    flush()
    return blocks


def extract_docx(path: Path) -> RawDocument:
    try:
        import docx
        from docx.oxml.ns import qn
        from docx.text.paragraph import Paragraph as DocxParagraph
    except ImportError as exc:  # pragma: no cover - declared dependency
        raise ExtractionError("dependency_missing", "python-docx") from exc

    try:
        document = docx.Document(str(path))
    except Exception as exc:  # python-docx raises several exception types for broken files
        raise ExtractionError("unreadable_docx", type(exc).__name__) from exc

    raw = RawDocument(format="docx")
    for child in document.element.body.iterchildren():
        if child.tag == qn("w:p"):
            paragraph = DocxParagraph(child, document)
            style = paragraph.style.name if paragraph.style is not None else None
            raw.blocks.extend(
                _paragraph_blocks(child, style, bool(paragraph.paragraph_format.page_break_before), qn)
            )
        elif child.tag == qn("w:tbl"):
            if "tables_flattened" not in raw.warnings:
                raw.warnings.append("tables_flattened")
            for row in child.iter(qn("w:tr")):
                cells = []
                for cell in row.iter(qn("w:tc")):
                    texts = ["".join(t.text or "" for t in p.iter(qn("w:t"))) for p in cell.iter(qn("w:p"))]
                    cells.append(" ".join(t.strip() for t in texts if t.strip()))
                line = " | ".join(c for c in cells if c)
                if line:
                    raw.blocks.append(Paragraph(line))

    props = document.core_properties
    raw.metadata_hints = property_hints(props.title, props.author)
    if not raw.paragraphs():
        raise ExtractionError("no_text", "the document has no paragraphs")
    return raw
