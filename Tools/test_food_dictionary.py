#!/usr/bin/env python3
"""Offline tests for the Persian food dictionary and search normalizer."""
from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Tools"))

from food_search_normalizer import normalize_search_term, normalize_terms
from build_offline_databanks import load_aliases, localize

ALIAS_FILE = ROOT / "Tools" / "food-fa-aliases.json"

class PersianNormalizerTests(unittest.TestCase):
    def test_persian_arabic_character_variants(self):
        self.assertEqual(normalize_search_term("كيك"), normalize_search_term("کیک"))
        self.assertEqual(normalize_search_term("سيب"), normalize_search_term("سیب"))

    def test_half_space_and_diacritics(self):
        self.assertEqual(normalize_search_term("سیب‌زمینی"), "سیب زمینی")
        self.assertEqual(normalize_search_term("كِیل"), "کیل")

    def test_persian_arabic_and_latin_digits(self):
        self.assertEqual(normalize_search_term("۱۰۰ گرم"), "100 گرم")
        self.assertEqual(normalize_search_term("١٠٠ گرم"), "100 گرم")

    def test_punctuation_and_whitespace(self):
        self.assertEqual(normalize_search_term("  Greek-Yogurt / Plain  "), "greek yogurt plain")

    def test_normalization_is_idempotent(self):
        value = "كِیل‌، خام ۱۲۳"
        once = normalize_search_term(value)
        self.assertEqual(normalize_search_term(once), once)

    def test_term_list_is_unique_and_stable(self):
        self.assertEqual(normalize_terms(["سیب‌زمینی", "سيب زميني", "", None, "Apple"]),
                         ["سیب زمینی", "apple"])

class PersianFoodDictionaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = json.loads(ALIAS_FILE.read_text(encoding="utf-8"))
        cls.entries = cls.raw.get("aliases", [])
        cls.compiled = load_aliases(ALIAS_FILE)

    def test_dictionary_schema_and_regex(self):
        self.assertGreaterEqual(len(self.entries), 250)
        patterns = []
        for entry in self.entries:
            self.assertTrue(entry.get("pattern"))
            self.assertTrue(entry.get("nameFa"))
            self.assertIsInstance(entry.get("aliases"), list)
            patterns.append(entry["pattern"])
            re.compile(entry["pattern"].replace("(?i)", ""), re.I)
        self.assertEqual(len(patterns), len(set(patterns)))

    def test_plural_apple_description_is_curated(self):
        name, synonyms, quality = localize("Apples, raw, with skin", self.compiled)
        self.assertEqual(name, "سیب خام")
        self.assertIn("سیب تازه", synonyms)
        self.assertEqual(quality, "curated-regex")

    def test_regional_ingredient_is_curated(self):
        name, synonyms, quality = localize("Spices, sumac", self.compiled)
        self.assertEqual(name, "سماق")
        self.assertIn("پودر سماق", synonyms)
        self.assertEqual(quality, "curated-regex")

    def test_dried_iranian_lime_is_curated(self):
        name, synonyms, quality = localize("Dried lime", self.compiled)
        self.assertEqual(name, "لیمو عمانی خشک")
        self.assertEqual(quality, "curated-regex")

if __name__ == "__main__":
    unittest.main(verbosity=2)
