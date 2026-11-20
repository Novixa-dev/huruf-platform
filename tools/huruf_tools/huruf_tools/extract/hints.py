"""Shared helpers for metadata hints found inside files (document properties)."""

from __future__ import annotations

from ..arabic import is_arabic_letter

# Values that office suites put in document properties and that are never a real title/author.
_JUNK = {
    "",
    "user",
    "admin",
    "administrator",
    "microsoft office user",
    "windows user",
    "owner",
    "hp",
    "dell",
    "lenovo",
    "acer",
    "asus",
    "toshiba",
    "pc",
    "unknown",
    "untitled",
    "document",
    "مستخدم",
    "مستند",
    "بدون عنوان",
}


def meaningful(value: str | None) -> str | None:
    """Return a cleaned property value when it looks like real Arabic metadata, else None."""
    if not value:
        return None
    cleaned = " ".join(value.split())
    if cleaned.lower() in _JUNK or len(cleaned) < 3 or len(cleaned) > 300:
        return None
    if sum(1 for ch in cleaned if is_arabic_letter(ch)) < 2:
        return None
    return cleaned


def property_hints(title: str | None, author: str | None) -> dict[str, str]:
    hints: dict[str, str] = {}
    if value := meaningful(title):
        hints["title"] = value
    if value := meaningful(author):
        hints["author"] = value
    return hints
