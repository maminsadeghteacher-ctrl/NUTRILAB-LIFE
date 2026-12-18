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
    def test_chromium_not_mapped_to_app(self):
        r=next(r for r in self.data["records"] if r["nutrientId"]=="chromium")
        self.assertEqual(r["nutrientMappingStatus"],"unmapped")
if __name__=="__main__": unittest.main(verbosity=2)
