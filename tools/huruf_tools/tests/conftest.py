"""Shared fixtures. All test documents are synthetic: never put client text in this folder."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

FIXTURES = Path(__file__).resolve().parents[1] / "fixtures"

# Synthetic sentences written for the tests.
SENTENCES = [
    "تتناول هذه الدراسة تاريخ المدن القديمة في جنوب الجزيرة العربية وأثرها في الحياة العلمية.",
    "وقد اعتمد الباحث على مصادر متعددة من المخطوطات والوثائق المحفوظة في المكتبات العامة.",
    "ويضم الكتاب فصولا عن العلماء والقضاة والتجار ودورهم في المجتمع والثقافة.",
    "وتبين الوثائق أن الرحلة العلمية كانت سمة بارزة من سمات تلك المرحلة الزمنية.",
]

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/TTF/DejaVuSans.ttf",
    "/Library/Fonts/Arial Unicode.ttf",
    "C:/Windows/Fonts/DejaVuSans.ttf",
    "C:/Windows/Fonts/trado.ttf",
    "C:/Windows/Fonts/arial.ttf",
]


@pytest.fixture(scope="session")
def golden() -> dict:
    return json.loads((FIXTURES / "arabic-normalization.golden.json").read_text(encoding="utf-8"))


def arabic_font() -> str | None:
    return next((path for path in FONT_CANDIDATES if Path(path).exists()), None)


def make_docx(path: Path, items: list[tuple], *, title: str | None = None, author: str | None = None) -> Path:
    """Build a DOCX. Items: ("h", text, level) heading, ("p", text) paragraph,
    ("b", text) bold paragraph, ("break",) page break, ("table", [[cell, ...], ...])."""
    import docx
    from docx.enum.text import WD_BREAK

    document = docx.Document()
    if title is not None:
        document.core_properties.title = title
    if author is not None:
        document.core_properties.author = author
    for item in items:
        kind = item[0]
        if kind == "h":
            document.add_heading(item[1], level=item[2])
        elif kind == "p":
            document.add_paragraph(item[1])
        elif kind == "b":
            document.add_paragraph().add_run(item[1]).bold = True
        elif kind == "break":
            document.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif kind == "table":
            rows = item[1]
            table = document.add_table(rows=len(rows), cols=len(rows[0]))
            for r, row in enumerate(rows):
                for c, value in enumerate(row):
                    table.cell(r, c).text = value
    path.parent.mkdir(parents=True, exist_ok=True)
    document.save(str(path))
    return path


def visual(logical: str) -> str:
    """Code points in left-to-right screen order for a simple right-to-left line (no digits or
    Latin): how a correctly laid-out Arabic PDF places its glyphs."""
    return logical[::-1]


def make_pdf(path: Path, pages: list[list[str]], *, font: str | None = None) -> Path:
    """Build a PDF: one list of lines per page (an empty list makes a blank page).

    Glyphs are placed left to right in the given code-point order (no shaping). Pass
    visual(...) strings to simulate a correctly laid-out Arabic PDF, or logical strings to
    simulate a producer that wrote Arabic left to right (it extracts reversed).
    """
    pymupdf = pytest.importorskip("pymupdf")
    document = pymupdf.open()
    for lines in pages:
        page = document.new_page()
        y = 72
        for line in lines:
            if font:
                page.insert_text((36, y), line, fontsize=8, fontname="arabic", fontfile=font)
            else:
                page.insert_text((36, y), line, fontsize=8)
            y += 40  # far apart: each line becomes its own text block
    path.parent.mkdir(parents=True, exist_ok=True)
    document.save(str(path))
    document.close()
    return path


@pytest.fixture
def font() -> str:
    found = arabic_font()
    if not found:
        pytest.skip("no font with Arabic glyphs found")
    return found


def soffice_available() -> bool:
    return bool(shutil.which("soffice") or shutil.which("libreoffice"))
