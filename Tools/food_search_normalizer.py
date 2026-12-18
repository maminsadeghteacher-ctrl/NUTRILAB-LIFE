#!/usr/bin/env python3
"""Unicode-aware normalizer for Persian/English offline food search."""
from __future__ import annotations

import re
import unicodedata
from collections.abc import Iterable

_TRANSLATE = str.maketrans({
    "ي": "ی", "ى": "ی", "ك": "ک", "ۀ": "ه", "ة": "ه",
    "أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا",
    "٠": "0", "١": "1", "٢": "2", "٣": "3", "٤": "4",
    "٥": "5", "٦": "6", "٧": "7", "٨": "8", "٩": "9",
    "۰": "0", "۱": "1", "۲": "2", "۳": "3", "۴": "4",
    "۵": "5", "۶": "6", "۷": "7", "۸": "8", "۹": "9",
    "ـ": "",
})
_SEPARATORS = {"\u200c", "\u200d", "\ufeff"}

def normalize_search_term(value: object) -> str:
    """Normalize text without transliterating or inventing a translation."""
    if value is None:
        return ""
    text = unicodedata.normalize("NFKC", str(value)).casefold().translate(_TRANSLATE)
    output: list[str] = []
    for char in text:
        if char in _SEPARATORS:
            output.append(" ")
            continue
        if unicodedata.category(char).startswith("M"):
            continue
        if char.isalnum():
            output.append(char)
        else:
            output.append(" ")
    return re.sub(r"\s+", " ", "".join(output)).strip()

def normalize_terms(values: Iterable[object]) -> list[str]:
    """Return unique, non-empty normalized terms while preserving order."""
    result: list[str] = []
    seen: set[str] = set()
    for value in values:
        term = normalize_search_term(value)
        if term and term not in seen:
            seen.add(term)
            result.append(term)
    return result
