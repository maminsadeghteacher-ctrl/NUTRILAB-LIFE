"""Regression tests for the nutrient reference registry gate.

All numeric data in these tests are synthetic fixtures; they are not published
as nutritional guidance and are never added to the production registry.
"""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Tools"))
from validate_nutrient_reference_db import validate_registry  # noqa: E402

SCHEMA = json.loads((ROOT / "docs/NUTRIENT_REFERENCE_DATA_SCHEMA.json").read_text(encoding="utf-8"))
CURRENT_DB = json.loads((ROOT / "DataPacks/Nutrients/NUTRIENT_REFERENCE_DATABASE.json").read_text(encoding="utf-8"))


def valid_fixture():
    source = {
        "sourceId": "test-efsa-source",
        "scheme": "EFSA",
        "organization": "Synthetic test authority",
        "title": "Synthetic test source — not a real nutrition reference",
        "sourceVersion": "fixture-v1",
        "accessedAt": "2026-01-01",
        "url": "https://example.org/source",
        "licenseStatus": "verified",
        "contentStatus": "validated-values",
        "methodology": "Synthetic fixture only.",
        "notes": "Synthetic fixture only; not a real source."
    }
    record = {
        "recordId": "synthetic-fixture-only",
        "nutrientId": "protein",
        "referenceSystemId": "test-efsa-source",
        "scheme": "EFSA",
        "referenceType": "AR",
        "value": 0.66,
        "unit": "g/kg/day",
        "population": {
            "ageMinYears": 19,
            "ageMaxYears": 30,
            "sex": "male",
            "populationGroup": "synthetic healthy adults"
        },
        "sourceVersion": "fixture-v1",
        "recordEvidenceUrl": "https://example.org/source/table-1",
        "exactSourcePage": "Synthetic test table, row 1",
        "methodology": "Synthetic fixture only.",
        "licenseEvidenceUrl": "https://example.org/license",
        "licenseEvidenceDate": "2026-01-01",
        "redistributionScope": "open-license",
        "rightsHolder": "Synthetic test fixture; not a real rights holder",
        "validationStatus": "validated"
    }
    return {
        "format": "nutrilab.nutrient-reference-database",
        "schemaVersion": "1.0.0",
        "datasetVersion": "test-fixture",
        "generatedAt": "2026-01-01T00:00:00Z",
        "referenceSystems": [source],
        "records": [record],
        "notes": ["Synthetic fixture only; do not use as nutritional guidance."],
        "nativeReferenceTypeCatalog": [{
            "scheme": "EFSA",
            "type": "AR",
            "labelEn": "Average Requirement",
            "labelFa": "نیاز متوسط",
            "interpretation": "Synthetic test fixture only."
        }],
        "sourceChapterCatalog": [],
        "rightsPolicy": {
            "numericRedistributionDefault": "blocked-unless-explicitly-verified",
            "metadataOnlySourcesMayContainNumericRecords": False
        }
    }


class NutrientReferenceValidationTests(unittest.TestCase):
    def test_current_registry_passes_and_contains_no_numeric_rows(self):
        self.assertEqual(validate_registry(SCHEMA, CURRENT_DB), [])
        self.assertEqual(CURRENT_DB["records"], [])

    def test_valid_fully_evidenced_fixture_passes(self):
        self.assertEqual(validate_registry(SCHEMA, valid_fixture()), [])

    def test_metadata_only_source_cannot_carry_numeric_records(self):
        data = valid_fixture()
        data["referenceSystems"][0]["contentStatus"] = "metadata-only"
        data["referenceSystems"][0]["licenseStatus"] = "review-required"
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("not approved for numeric values" in e for e in errors))
        self.assertTrue(any("no verified redistribution license" in e for e in errors))

    def test_review_required_license_blocks_numeric_rows(self):
        data = valid_fixture()
        data["referenceSystems"][0]["licenseStatus"] = "review-required"
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("no verified redistribution license" in e for e in errors))

    def test_record_scheme_must_match_source_system(self):
        data = valid_fixture()
        data["records"][0]["scheme"] = "US_DRI"
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("does not match source scheme" in e for e in errors))

    def test_record_version_must_match_source_version(self):
        data = valid_fixture()
        data["records"][0]["sourceVersion"] = "different-edition"
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("sourceVersion does not match" in e for e in errors))

    def test_population_must_be_identifiable(self):
        data = valid_fixture()
        data["records"][0]["population"] = {"note": "unspecified"}
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("population must identify" in e for e in errors))

    def test_efsa_ar_cannot_be_silently_relabelled_as_ear(self):
        data = valid_fixture()
        data["records"][0]["referenceType"] = "EAR"
        data["nativeReferenceTypeCatalog"].append({
            "scheme": "EFSA",
            "type": "EAR",
            "labelEn": "Incorrect alias for test",
            "labelFa": "نام مستعار نادرست",
            "interpretation": "Must still be rejected by the source-type rule."
        })
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("not a native type for EFSA" in e for e in errors))

    def test_duplicate_record_ids_are_rejected(self):
        data = valid_fixture()
        data["records"].append(copy.deepcopy(data["records"][0]))
        data["records"][1]["nutrientId"] = "iron"
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("duplicate recordId" in e for e in errors))

    def test_missing_redistribution_evidence_is_rejected(self):
        data = valid_fixture()
        data["records"][0]["licenseEvidenceUrl"] = ""
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("licenseEvidenceUrl is required" in e for e in errors))

    def test_duplicate_population_record_is_rejected(self):
        data = valid_fixture()
        data["records"].append(copy.deepcopy(data["records"][0]))
        data["records"][1]["recordId"] = "another-id"
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(any("duplicate nutrient/source/type/unit/population" in e for e in errors))

    def test_ul_cannot_be_marked_as_a_target(self):
        data = valid_fixture()
        data["records"][0]["referenceType"] = "UL"
        data["nativeReferenceTypeCatalog"][0]["type"] = "UL"
        data["records"][0]["isTarget"] = True
        errors = validate_registry(SCHEMA, data)
        self.assertTrue(errors)


if __name__ == "__main__":
    unittest.main()
