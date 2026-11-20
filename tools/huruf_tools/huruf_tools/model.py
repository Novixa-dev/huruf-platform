"""Shared data model between extractors and the structure step (pure, no I/O)."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Paragraph:
    """One paragraph of extracted text, with the formatting hints the structure step uses."""

    text: str
    style: str | None = None
    bold: bool = False


@dataclass(frozen=True, slots=True)
class PageBreak:
    """A page boundary. `printed_number` is the number of the page that ENDS here, when known."""

    printed_number: str | None = None


Block = Paragraph | PageBreak


@dataclass
class RawDocument:
    """What every extractor returns: ordered blocks plus metadata hints and warnings.

    `paged` is True when the blocks come from physical pages (PDF), so every PageBreak is real.
    """

    format: str
    blocks: list[Block] = field(default_factory=list)
    paged: bool = False
    metadata_hints: dict[str, str] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)

    def paragraphs(self) -> list[Paragraph]:
        return [b for b in self.blocks if isinstance(b, Paragraph)]

    def text(self) -> str:
        return "\n".join(p.text for p in self.paragraphs())


class ExtractionError(Exception):
    """A file could not be extracted. `reason` is a short machine-readable code."""

    def __init__(self, reason: str, detail: str = "") -> None:
        super().__init__(f"{reason}: {detail}" if detail else reason)
        self.reason = reason
        self.detail = detail
