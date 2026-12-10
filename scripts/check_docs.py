#!/usr/bin/env python3
"""Docs integrity check: links, ID uniqueness and cross-references. Run: make check-docs.

Checks (errors fail the run, exit code 1):
- relative Markdown links point to files that exist;
- IDs are defined once: FR/NFR (PRD), HRF (backlog), SNN-TNN (sprint files), Q (open questions),
  M (materials), R (risks), D (decisions), ADR numbers (file names);
- every referenced ID is defined (references inside `code` and code blocks are ignored, so
  examples are allowed);
- every backlog story names an existing sprint file, and that sprint file mentions the story;
- every FR and NFR in the PRD is covered by at least one backlog story.
"""

from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {
    ".git",
    "node_modules",
    "vendor",
    "data",
    ".venv",
    ".next",
    "build",
    "dist",
    ".pytest_cache",
    ".ruff_cache",
}

PRD = ROOT / "docs/01-product/prd.md"
BACKLOG = ROOT / "planning/backlog.md"
SPRINTS = ROOT / "planning/sprints"
QUESTIONS = ROOT / "docs/06-client/open-questions.md"
MATERIALS = ROOT / "docs/06-client/materials-checklist.md"
RISKS = ROOT / "planning/risk-register.md"
DECISIONS = ROOT / "tracking/DECISIONS.md"
ADR_DIR = ROOT / "docs/02-architecture/adr"

PATTERNS = {
    "FR": re.compile(r"\b(?:FR|NFR)-[A-Z0-9]+-\d{2}\b"),
    "HRF": re.compile(r"\bHRF-\d{3}\b"),
    "TASK": re.compile(r"\bS\d{2}-T\d{2}\b"),
    "Q": re.compile(r"\bQ-\d{2}\b"),
    "M": re.compile(r"\bM-\d{2}\b"),
    "R": re.compile(r"\bR-\d{2}\b"),
    "D": re.compile(r"\bD-\d{3}\b"),
    "ADR": re.compile(r"\bADR-\d{4}\b"),
}
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"^\s*(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")


def markdown_files() -> list[Path]:
    return sorted(
        p for p in ROOT.rglob("*.md") if not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts)
    )


def prose_lines(path: Path) -> list[tuple[int, str]]:
    """Lines outside fenced code blocks, with inline code removed."""
    lines, fenced = [], False
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if FENCE.match(line):
            fenced = not fenced
            continue
        if not fenced:
            lines.append((number, INLINE_CODE.sub("", line)))
    return lines


def table_ids(path: Path, pattern: re.Pattern[str]) -> list[tuple[str, int]]:
    """IDs defined in the first column of Markdown table rows."""
    found = []
    if not path.exists():
        return found
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        cells = line.split("|")
        if line.lstrip().startswith("|") and len(cells) > 2:
            m = pattern.fullmatch(cells[1].strip().strip("*~"))
            if m:
                found.append((m.group(0), number))
    return found


def task_ids() -> list[tuple[str, str, int]]:
    """(task id, file name, line) for checkbox task lines in sprint files."""
    found = []
    for path in sorted(SPRINTS.glob("sprint-*.md")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            m = re.match(r"^\s*- \[[ x~!]\] \*\*(S\d{2}-T\d{2})\*\*", line)
            if m:
                found.append((m.group(1), path.name, number))
    return found


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    files = markdown_files()

    # 1. Links.
    for path in files:
        for number, line in prose_lines(path):
            for target in LINK.findall(line):
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                file_part = target.split("#", 1)[0]
                if file_part and not (path.parent / file_part).exists():
                    errors.append(f"{path.relative_to(ROOT)}:{number}: broken link {target}")

    # 2. Definitions and uniqueness.
    defined: dict[str, set[str]] = defaultdict(set)

    def define(kind: str, entries: list[tuple[str, int]], where: Path) -> None:
        for identifier, number in entries:
            if identifier in defined[kind]:
                errors.append(f"{where.relative_to(ROOT)}:{number}: {identifier} is defined twice")
            defined[kind].add(identifier)

    define("FR", table_ids(PRD, PATTERNS["FR"]), PRD)
    define("HRF", table_ids(BACKLOG, PATTERNS["HRF"]), BACKLOG)
    define("Q", table_ids(QUESTIONS, PATTERNS["Q"]), QUESTIONS)
    define("M", table_ids(MATERIALS, PATTERNS["M"]), MATERIALS)
    define("R", table_ids(RISKS, PATTERNS["R"]), RISKS)
    define("D", table_ids(DECISIONS, PATTERNS["D"]), DECISIONS)
    for task, name, number in task_ids():
        if task in defined["TASK"]:
            errors.append(f"planning/sprints/{name}:{number}: {task} is defined twice")
        if f"sprint-{task[1:3]}.md" != name:
            errors.append(f"planning/sprints/{name}:{number}: {task} belongs in sprint-{task[1:3]}.md")
        defined["TASK"].add(task)
    for adr in ADR_DIR.glob("[0-9][0-9][0-9][0-9]-*.md"):
        defined["ADR"].add(f"ADR-{adr.name[:4]}")

    # 3. References.
    for path in files:
        for number, line in prose_lines(path):
            for kind, pattern in PATTERNS.items():
                for identifier in pattern.findall(line):
                    if identifier not in defined[kind]:
                        errors.append(f"{path.relative_to(ROOT)}:{number}: {identifier} is not defined")

    # 4. Backlog ↔ sprints, and FR coverage.
    covered: set[str] = set()
    sprint_text = {p.name: p.read_text(encoding="utf-8") for p in SPRINTS.glob("sprint-*.md")}
    for line in BACKLOG.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.split("|")]
        story = cells[1].strip("*~") if len(cells) > 1 else ""
        if len(cells) < 9 or not PATTERNS["HRF"].fullmatch(story):
            continue
        frs, sprint, status = cells[3], cells[6], cells[8].strip("*~")
        covered.update(PATTERNS["FR"].findall(frs))
        if status == "deferred":
            continue
        name = f"sprint-{sprint[1:]}.md" if re.fullmatch(r"S\d{2}", sprint) else None
        if not name or name not in sprint_text:
            errors.append(f"planning/backlog.md: {story} names sprint {sprint!r}, which has no sprint file")
        elif story not in sprint_text[name]:
            errors.append(f"planning/sprints/{name}: does not mention {story} (backlog says {sprint})")
    for requirement in sorted(defined["FR"] - covered):
        errors.append(f"docs/01-product/prd.md: {requirement} is not covered by any backlog story")

    for message in warnings:
        print(f"warning: {message}")
    for message in errors:
        print(f"error: {message}")
    counts = ", ".join(f"{len(v)} {k}" for k, v in sorted(defined.items()))
    print(f"check_docs: {len(files)} Markdown files; defined {counts}; {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
