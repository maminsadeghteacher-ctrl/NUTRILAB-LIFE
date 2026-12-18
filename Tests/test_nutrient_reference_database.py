import json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"Tools"))
from validate_nutrient_reference_db import validate
class RegistryReleaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((ROOT/"DataPacks/Nutrients/NUTRIENT_REFERENCE_DATABASE.json").read_text(encoding="utf-8"))
    def test_schema_and_release(self): self.assertEqual(validate()["systems"],7)
    def test_exact_record_count(self): self.assertEqual(len(self.data["records"]),27)
    def test_all_are_label_only(self):
        self.assertTrue(all(r["referenceType"]=="NRV_LABELING" and r["assessmentRole"]=="labeling_only" for r in self.data["records"]))
    def test_six_prior_systems_still_metadata_only(self):
        self.assertEqual(sum(s["contentStatus"]=="metadata-only" for s in self.data["referenceSystems"]),6)
    def test_no_adequacy_records(self):
        self.assertFalse(any(r["scheme"] in {"DGE_OEGE","EFSA","US_DRI"} for r in self.data["records"]))
    def test_application_audit_is_limited_to_01426(self):
        a=self.data["applicationMappingAudit"]
        self.assertEqual(a["baselineAppVersion"],"0.14.26")
        self.assertEqual(a["targetAppVersion"],"0.14.27")
        self.assertEqual(a["targetAuditStatus"],"pending-exact-0.14.27-source")
    def test_26_indicator_matches_and_chloride_missing(self):
        mappings=[r["applicationMapping"] for r in self.data["records"]]
        self.assertEqual(sum(m["mappingStatus"]=="matched-in-0.14.26" for m in mappings),26)
        self.assertEqual(sum(m["mappingStatus"]=="no-base-indicator-in-0.14.26" for m in mappings),1)
        chloride=next(r for r in self.data["records"] if r["nutrientId"]=="chloride")
        self.assertIsNone(chloride["applicationMapping"]["candidateAppNutrientId"])
    def test_biotin_maps_to_b7_synonym(self):
        biotin=next(r for r in self.data["records"] if r["nutrientId"]=="biotin")
        self.assertEqual(biotin["applicationMapping"]["candidateAppNutrientId"],"vitaminB7")
        self.assertEqual(biotin["applicationMapping"]["mappingMethod"],"reviewed-synonym-unit")
    def test_chromium_matches_internal_id(self):
        chromium=next(r for r in self.data["records"] if r["nutrientId"]=="chromium")
        self.assertEqual(chromium["applicationMapping"]["candidateAppNutrientId"],"chromium")
if __name__=="__main__": unittest.main(verbosity=2)
