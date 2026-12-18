"""Backward-compatible Stage 16.10-B0 regression tests; values are synthetic fixtures only."""
from __future__ import annotations
import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"Tools"))
from validate_nutrient_reference_db import validate_registry
SCHEMA=json.loads((ROOT/"docs/NUTRIENT_REFERENCE_DATA_SCHEMA.json").read_text(encoding="utf-8"))
DB_PATH=ROOT/"DataPacks/Nutrients/NUTRIENT_REFERENCE_DATABASE.json"
CURRENT_DB=json.loads(DB_PATH.read_text(encoding="utf-8")) if DB_PATH.exists() else None
def valid_fixture():
    source={"sourceId":"test-efsa-source","scheme":"EFSA","organization":"Synthetic test authority","title":"Synthetic test source — not real guidance","sourceVersion":"fixture-v1","accessedAt":"2026-01-01","url":"https://example.org/source","licenseStatus":"verified","contentStatus":"validated-values","methodology":"Synthetic fixture only.","notes":"Not a real source."}
    record={"recordId":"synthetic-fixture-only","nutrientId":"protein","referenceSystemId":"test-efsa-source","scheme":"EFSA","referenceType":"AR","value":0.66,"unit":"g/kg/day","population":{"ageMinYears":19,"ageMaxYears":30,"sex":"male","populationGroup":"synthetic healthy adults"},"sourceVersion":"fixture-v1","recordEvidenceUrl":"https://example.org/source/table-1","exactSourcePage":"Synthetic test table, row 1","methodology":"Synthetic fixture only.","licenseEvidenceUrl":"https://example.org/license","licenseEvidenceDate":"2026-01-01","redistributionScope":"open-license","rightsHolder":"Synthetic fixture; not a real rights holder","validationStatus":"validated","applicationMapping":{"baselineAppVersion":"0.14.26","internalSchema":8,"targetAppVersion":"0.14.27","targetAuditStatus":"pending-exact-0.14.27-source","candidateAppNutrientId":"protein","candidateAppUnit":"g/kg/day","mappingMethod":"exact-id-unit","mappingStatus":"matched-in-0.14.26"}}
    return {"format":"nutrilab.nutrient-reference-database","schemaVersion":"1.2.0","datasetVersion":"test-fixture","generatedAt":"2026-01-01T00:00:00Z","referenceSystems":[source],"records":[record],"notes":["Synthetic fixture only."],"nativeReferenceTypeCatalog":[{"scheme":"EFSA","type":"AR","labelEn":"Average Requirement","labelFa":"نیاز متوسط","interpretation":"Synthetic fixture only."}],"sourceChapterCatalog":[],"rightsPolicy":{"numericRedistributionDefault":"blocked-unless-explicitly-verified","metadataOnlySourcesMayContainNumericRecords":False,"allowedRedistributionScopes":["open-license"]}}
class NutrientReferenceValidationTests(unittest.TestCase):
    def test_current_registry_passes_and_contains_only_labeling_rows(self):
        if CURRENT_DB is None: self.skipTest("Master registry belongs to the public repository, not the source-only dev pack")
        self.assertEqual(validate_registry(SCHEMA,CURRENT_DB),[])
        self.assertEqual(len(CURRENT_DB["records"]),27)
        self.assertTrue(all(r["referenceType"]=="NRV_LABELING" for r in CURRENT_DB["records"]))
    def test_valid_fully_evidenced_fixture_passes(self): self.assertEqual(validate_registry(SCHEMA,valid_fixture()),[])
    def test_metadata_only_source_cannot_carry_numeric_records(self):
        d=valid_fixture(); d["referenceSystems"][0].update(contentStatus="metadata-only",licenseStatus="review-required"); e=validate_registry(SCHEMA,d)
        self.assertTrue(any("not approved for numeric values" in x for x in e)); self.assertTrue(any("no verified redistribution license" in x for x in e))
    def test_review_required_license_blocks_rows(self):
        d=valid_fixture(); d["referenceSystems"][0]["licenseStatus"]="review-required"
        self.assertTrue(any("no verified redistribution license" in x for x in validate_registry(SCHEMA,d)))
    def test_record_scheme_must_match_source(self):
        d=valid_fixture(); d["records"][0]["scheme"]="US_DRI"
        self.assertTrue(any("does not match source scheme" in x for x in validate_registry(SCHEMA,d)))
    def test_record_version_must_match_source(self):
        d=valid_fixture(); d["records"][0]["sourceVersion"]="different-edition"
        self.assertTrue(any("sourceVersion does not match" in x for x in validate_registry(SCHEMA,d)))
    def test_population_must_be_identifiable(self):
        d=valid_fixture(); d["records"][0]["population"]={"note":"unspecified"}
        self.assertTrue(any("population must identify" in x for x in validate_registry(SCHEMA,d)))
    def test_efsa_ar_cannot_be_silently_relabelled_ear(self):
        d=valid_fixture(); d["records"][0]["referenceType"]="EAR"
        d["nativeReferenceTypeCatalog"].append({"scheme":"EFSA","type":"EAR","labelEn":"Wrong alias","labelFa":"نام اشتباه","interpretation":"fixture"})
        self.assertTrue(any("not a native type for EFSA" in x for x in validate_registry(SCHEMA,d)))
    def test_duplicate_record_ids_are_rejected(self):
        d=valid_fixture(); d["records"].append(copy.deepcopy(d["records"][0])); d["records"][1]["nutrientId"]="iron"
        self.assertTrue(any("duplicate recordId" in x for x in validate_registry(SCHEMA,d)))
    def test_missing_redistribution_evidence_is_rejected(self):
        d=valid_fixture(); d["records"][0]["licenseEvidenceUrl"]=""
        self.assertTrue(validate_registry(SCHEMA,d))
    def test_duplicate_population_record_is_rejected(self):
        d=valid_fixture(); d["records"].append(copy.deepcopy(d["records"][0])); d["records"][1]["recordId"]="another-id"
        self.assertTrue(any("duplicate nutrient/source/type/unit/population" in x for x in validate_registry(SCHEMA,d)))
    def test_ul_cannot_be_marked_as_a_target(self):
        d=valid_fixture(); d["records"][0]["referenceType"]="UL"; d["records"][0]["isTarget"]=True
        self.assertTrue(validate_registry(SCHEMA,d))
if __name__=="__main__": unittest.main(verbosity=2)
