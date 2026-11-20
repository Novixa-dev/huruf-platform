"""Arabic text normalization: the reference implementation of the Huruf normalization spec.

Spec: docs/02-architecture/search-and-arabic.md §2 (rules) and §5 (offsets), and the
`arabic-text-normalization` skill. The golden fixtures in
tools/huruf_tools/fixtures/arabic-normalization.golden.json are shared with the PHP port
(apps/api/app/Domain/Search/ArabicNormalizer.php), which must produce identical output.

Two functions with different jobs:
- clean_display(): what readers see. Keeps letters as written, tashkeel, tatweel and digits.
- search_key():   what search compares. Letters and digits only, folded and lowercased.

The PDF repair helpers at the end (looks_reversed, unreverse_line, repair_lam_alef_artifacts)
are Python-only; they run during extraction, never at query time.

This module is pure: no I/O.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from collections.abc import Iterator

NORMALIZER_VERSION = 1

# --- search_key -------------------------------------------------------------------------

# Step 2: tashkeel, superscript alef and Quranic annotation marks.
_TASHKEEL_RANGES = ((0x064B, 0x065F), (0x0670, 0x0670), (0x0610, 0x061A), (0x06D6, 0x06ED))
TATWEEL = "ـ"

# Step 4: letter folding that is always on.
_LETTER_MAP = {
    "أ": "ا",  # أ → ا
    "إ": "ا",  # إ → ا
    "آ": "ا",  # آ → ا
    "ٱ": "ا",  # ٱ → ا
    "ٲ": "ا",  # ٲ → ا
    "ٳ": "ا",  # ٳ → ا
    "ى": "ي",  # ى → ي
    "ی": "ي",  # ی → ي
    "ې": "ي",  # ې → ي
    "ک": "ك",  # ک → ك
    "ڪ": "ك",  # ڪ → ك
    "ۀ": "ه",  # ۀ → ه
    "ە": "ه",  # ە → ه
    "ہ": "ه",  # ہ → ه
}
_TEH_MARBUTA = {"ة": "ه"}  # ة → ه (option fold_teh_marbuta, default on)
_HAMZA_CARRIERS = {"ؤ": "و", "ئ": "ي"}  # ؤ → و, ئ → ي (option, default off)

# Step 5: Arabic-Indic and Extended Arabic-Indic (Persian) digits.
_DIGITS = {chr(0x0660 + i): str(i) for i in range(10)} | {chr(0x06F0 + i): str(i) for i in range(10)}


def _is_tashkeel(cp: int) -> bool:
    return any(lo <= cp <= hi for lo, hi in _TASHKEEL_RANGES)


def _is_mark(ch: str) -> bool:
    return unicodedata.category(ch)[0] == "M"


def _clusters(text: str) -> Iterator[tuple[int, str]]:
    """Yield (source index, cluster): a character followed by the combining marks after it.

    Normalization works cluster by cluster so that every output character can be traced back
    to a source index (normalize_with_offsets) and NFKC composition (e.g. ا + ٔ → أ) still works.
    """
    n = len(text)
    i = 0
    while i < n:
        j = i + 1
        while j < n and _is_mark(text[j]):
            j += 1
        yield i, text[i:j]
        i = j


def _key_chars(cluster: str, fold_teh_marbuta: bool, fold_hamza_carriers: bool) -> str:
    """Apply spec steps 1-7 to one cluster. Returns letters, digits and spaces (uncollapsed)."""
    out: list[str] = []
    for ch in unicodedata.normalize("NFKC", cluster):  # step 1
        if _is_tashkeel(ord(ch)):  # step 2
            continue
        if ch == TATWEEL or unicodedata.category(ch) == "Cf":  # step 3: tatweel, invisibles
            continue
        ch = _LETTER_MAP.get(ch, ch)  # step 4
        if fold_teh_marbuta:
            ch = _TEH_MARBUTA.get(ch, ch)
        if fold_hamza_carriers:
            ch = _HAMZA_CARRIERS.get(ch, ch)
        ch = _DIGITS.get(ch, ch)  # step 5
        for c in ch.lower():  # step 6
            category = unicodedata.category(c)
            if category[0] == "L" or category == "Nd":  # step 7: keep letters and digits,
                out.append(c)
            elif category[0] == "M":  # drop leftover combining marks,
                continue
            else:  # everything else becomes a space
                out.append(" ")
    return "".join(out)


def normalize_with_offsets(
    text: str, *, fold_teh_marbuta: bool = True, fold_hamza_carriers: bool = False
) -> tuple[str, list[int]]:
    """Return (key, offsets) where key == search_key(text) and offsets[i] is the index in
    `text` of the character that produced key[i]. Used to re-project search highlights onto
    the original text (docs/02-architecture/search-and-arabic.md §5)."""
    chars: list[str] = []
    offsets: list[int] = []
    pending_space: int | None = None  # source index of the first space in the current run
    for start, cluster in _clusters(text):
        for c in _key_chars(cluster, fold_teh_marbuta, fold_hamza_carriers):
            if c == " ":
                if pending_space is None:
                    pending_space = start
                continue
            if pending_space is not None:
                if chars:  # collapse runs; never emit a leading space
                    chars.append(" ")
                    offsets.append(pending_space)
                pending_space = None
            chars.append(c)
            offsets.append(start)
    return "".join(chars), offsets  # trailing spaces are never emitted


def search_key(text: str, *, fold_teh_marbuta: bool = True, fold_hamza_carriers: bool = False) -> str:
    """Normalize text for indexing, querying and duplicate detection (spec §2 steps 1-7)."""
    return normalize_with_offsets(
        text, fold_teh_marbuta=fold_teh_marbuta, fold_hamza_carriers=fold_hamza_carriers
    )[0]


def source_span(text: str, offsets: list[int], start: int, length: int) -> tuple[int, int]:
    """Map a match (start, length) in the key back to a [begin, end) span of the source text.

    The end is extended over the combining marks (tashkeel) of the last matched character.
    """
    if length <= 0 or start < 0 or start + length > len(offsets):
        raise ValueError(f"match ({start}, {length}) is outside the key (len {len(offsets)})")
    begin = offsets[start]
    end = offsets[start + length - 1] + 1
    while end < len(text) and _is_mark(text[end]):
        end += 1
    return begin, end


# --- clean_display ----------------------------------------------------------------------

# Removed for display: bidi controls (LRM, RLM, ALM, embeddings, overrides, isolates), BOM and
# soft hyphen. ZWJ/ZWNJ and ZWSP are kept: they carry meaning in some texts.
_DISPLAY_REMOVE = frozenset(
    ["‎", "‏", "؜", "﻿", "­"]
    + [chr(cp) for cp in range(0x202A, 0x202F)]
    + [chr(cp) for cp in range(0x2066, 0x206A)]
)


def _is_presentation_form(cp: int) -> bool:
    # Arabic Presentation Forms-A without the word ligatures U+FDF0-U+FDFF (ﷲ ﷺ ﷻ … are kept),
    # and Arabic Presentation Forms-B (U+FEFF, the BOM, is removed before this check).
    return 0xFB50 <= cp <= 0xFDCF or 0xFE70 <= cp <= 0xFEFC


def _display_form(ch: str) -> str:
    mapped = unicodedata.normalize("NFKC", ch)
    # Isolated/medial forms of harakat decompose to SPACE or TATWEEL + mark: keep only the mark.
    stripped = mapped.lstrip(" " + TATWEEL)
    if stripped != mapped and stripped and all(_is_mark(c) for c in stripped):
        return stripped
    return mapped


def clean_display(text: str) -> str:
    """Clean extracted text for storage and display without changing what it says.

    Maps presentation-form glyphs to standard letters, removes bidi controls, BOM and soft
    hyphens, normalizes line endings to LF and trims trailing spaces on each line. Keeps
    tashkeel, tatweel, word ligatures (ﷺ) and the original digits.
    """
    for old in ("\r\n", "\r", " ", " "):
        text = text.replace(old, "\n")
    out: list[str] = []
    for ch in text:
        if ch in _DISPLAY_REMOVE:
            continue
        out.append(_display_form(ch) if _is_presentation_form(ord(ch)) else ch)
    return "\n".join(line.rstrip(" \t") for line in "".join(out).split("\n"))


# --- measurements -----------------------------------------------------------------------

_ARABIC_BLOCKS = ((0x0600, 0x06FF), (0x0750, 0x077F), (0x08A0, 0x08FF), (0xFB50, 0xFDFF), (0xFE70, 0xFEFF))


def is_arabic_letter(ch: str) -> bool:
    cp = ord(ch)
    return unicodedata.category(ch)[0] == "L" and any(lo <= cp <= hi for lo, hi in _ARABIC_BLOCKS)


def arabic_ratio(text: str) -> float:
    """Share of letters that are Arabic letters (0.0 when the text has no letters)."""
    letters = arabic = 0
    for ch in text:
        if unicodedata.category(ch)[0] == "L":
            letters += 1
            if is_arabic_letter(ch):
                arabic += 1
    return round(arabic / letters, 4) if letters else 0.0


def fingerprint(text: str, *, length: int = 5000) -> str:
    """Near-duplicate fingerprint: sha256 of the first `length` characters of search_key(text).

    Two copies of a book that differ only in diacritics, tatweel, hamza forms or punctuation
    get the same fingerprint. It changes when NORMALIZER_VERSION changes.
    """
    key = search_key(text[: length * 4])
    if len(key) < length and len(text) > length * 4:
        key = search_key(text)
    return hashlib.sha256(key[:length].encode("utf-8")).hexdigest()


# --- PDF repair helpers (extraction only) -----------------------------------------------

_TA_MARBUTA = "ة"
_ALEF_MAQSURA = "ى"


def _arabic_words(text: str) -> Iterator[str]:
    """Runs of Arabic letters (marks skipped, presentation forms kept)."""
    word: list[str] = []
    for ch in text:
        if is_arabic_letter(ch):
            word.append(ch)
        elif _is_mark(ch) and word:
            continue
        elif word:
            yield "".join(word)
            word = []
    if word:
        yield "".join(word)


def _form(ch: str) -> str:
    """'initial' / 'medial' / 'final' / 'isolated' for presentation forms, else ''."""
    if not _is_presentation_form(ord(ch)):
        return ""
    name = unicodedata.name(ch, "")
    for form in ("INITIAL", "MEDIAL", "FINAL", "ISOLATED"):
        if name.endswith(f"{form} FORM"):
            return form.lower()
    return ""


def reversal_evidence(text: str) -> tuple[int, int]:
    """Count (normal, reversed) signals in Arabic words.

    Logical order: words start with «ال», end with «ة»/«ى», start with an INITIAL glyph form.
    Reversed (visual) order: the mirror images of those signals.
    """
    normal = reversed_ = 0
    for raw_word in _arabic_words(text):
        if _form(raw_word[0]) == "initial" or _form(raw_word[-1]) == "final":
            normal += 1
        if _form(raw_word[0]) == "final" or _form(raw_word[-1]) == "initial":
            reversed_ += 1
        word = "".join(_display_form(c) if _is_presentation_form(ord(c)) else c for c in raw_word)
        if len(word) < 3:
            continue
        if word.startswith("ال"):  # ال…
            normal += 1
        if word.endswith((_TA_MARBUTA, _ALEF_MAQSURA)):
            normal += 1
        if word.startswith((_TA_MARBUTA, _ALEF_MAQSURA)):
            reversed_ += 1
        if len(word) >= 4 and word.endswith("لا"):  # …لا
            reversed_ += 1
    return normal, reversed_


def looks_reversed(text: str, *, min_evidence: int = 5) -> bool:
    """True when Arabic text appears to be in visual (reversed) order, as some PDFs produce."""
    normal, reversed_ = reversal_evidence(text)
    return reversed_ >= min_evidence and reversed_ > 2 * normal


# How PDF text reaches us (verified against PyMuPDF/MuPDF in tests/test_extract.py):
# MuPDF orders right-to-left runs by their position on the page. For a correctly laid-out
# Arabic PDF, letters come out in logical order, but Arabic-Indic number runs come out
# reversed, brackets come out mirrored, and runs around Latin text or European digits come
# out in visual (left-to-right) order: fix_rtl_line() repairs those. When a producer placed
# Arabic glyphs in logical order from left to right (the page looks wrong to readers), every
# right-to-left run comes out reversed in place: unreverse_line() undoes that.
_LATIN_OR_EN = "0-9A-Za-zÀ-ɏ"
_RTL_RUN = re.compile(rf"[^\s{_LATIN_OR_EN}]+(?:\s+[^\s{_LATIN_OR_EN}]+)*")
_LTR_SEGMENT = re.compile(rf"[{_LATIN_OR_EN}](?:[{_LATIN_OR_EN}\s.,:/%+\-]*[{_LATIN_OR_EN}])?")
_INDIC = "٠-٩۰-۹"
_INDIC_RUN = re.compile(rf"[{_INDIC}](?:[{_INDIC}٫٬/.,:\-]*[{_INDIC}])?")
_MIRROR = str.maketrans("()[]{}«»<>", ")(][}{»«><")


def unreverse_line(line: str) -> str:
    """Undo per-run reversal: reverse every right-to-left run (anything except Latin letters,
    European digits and whitespace) in place. Whitespace between runs stays where it is."""
    return _RTL_RUN.sub(lambda m: m.group(0)[::-1], line)


def fix_rtl_line(line: str, *, rtl_paragraph: bool | None = None) -> tuple[str, bool]:
    """Repair one Arabic line extracted from a correctly laid-out PDF. Returns (line, changed).

    `rtl_paragraph=None` treats the line as right-to-left when most of its letters are Arabic;
    pass True when the whole document is Arabic (any line with an Arabic letter is RTL).
    Lines without Arabic letters are always returned unchanged.
    """
    letters = [c for c in line if unicodedata.category(c)[0] == "L"]
    arabic = sum(1 for c in letters if is_arabic_letter(c))
    if rtl_paragraph is False or not (arabic or _INDIC_RUN.search(line)):
        return line, False  # Arabic-Indic digits alone (e.g. a page number) count as Arabic
    if rtl_paragraph is None and arabic * 2 < len(letters):
        return line, False
    # Punctuation at the edges keeps its visual place: a final «.» comes out first. Swap it.
    lead, core, trail = _EDGES.match(line).groups()
    fixed = _fix_rtl_core(core)
    fixed = (trail[::-1].translate(_MIRROR) + fixed + lead[::-1].translate(_MIRROR)).strip()
    return fixed, fixed != line


_EDGES = re.compile(r"^(\W*)(.*?)(\W*)$", re.DOTALL)


def _fix_rtl_core(core: str) -> str:
    fixed = _INDIC_RUN.sub(lambda m: m.group(0)[::-1], core)
    parts: list[tuple[bool, str]] = []  # (is_ltr, text)
    pos = 0
    for m in _LTR_SEGMENT.finditer(fixed):
        if m.start() > pos:
            parts.append((False, fixed[pos : m.start()]))
        parts.append((True, m.group(0)))
        pos = m.end()
    if pos < len(fixed):
        parts.append((False, fixed[pos:]))
    parts = [(ltr, text if ltr else text.translate(_MIRROR)) for ltr, text in parts]
    if any(ltr for ltr, _ in parts):
        return " ".join(text.strip() for _, text in reversed(parts) if text.strip())
    return "".join(text for _, text in parts)


# A lam-alef ligature written in visual order comes out as alef + lam: «الأول» → «األول».
# «اأ» / «اإ» / «اآ» never occur in Arabic spelling, so the word-initial case is safe to repair.
_LAM_ALEF_ARTIFACT = re.compile(r"(?<![ء-ي])([وفبكل]?)ا([أإآ])ل")


def repair_lam_alef_artifacts(text: str) -> tuple[str, int]:
    """Repair word-initial «األ/اإل/اآل» → «الأ/الإ/الآ». Returns (text, number of repairs).

    Mid-word swaps (e.g. «السلام» extracted as «السالم») cannot be told apart from real words
    and are left for human review.
    """
    return _LAM_ALEF_ARTIFACT.subn(lambda m: f"{m.group(1)}ال{m.group(2)}", text)
