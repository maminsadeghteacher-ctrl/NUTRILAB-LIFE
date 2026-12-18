#!/usr/bin/env python3
"""Validate the public nutrient reference registry and prevent label NRVs becoming adequacy goals."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).resolve().parents[1]
EXPECTED={
"vitaminA":(800,"µg"),"vitaminD":(5,"µg"),"vitaminE":(12,"mg"),"vitaminK":(75,"µg"),"vitaminC":(80,"mg"),
"vitaminB1":(1.1,"mg"),"vitaminB2":(1.4,"mg"),"vitaminB3":(16,"mg"),"vitaminB6":(1.4,"mg"),
"folicAcid":(200,"µg"),"vitaminB12":(2.5,"µg"),"biotin":(50,"µg"),"vitaminB5":(6,"mg"),
"potassium":(2000,"mg"),"chloride":(800,"mg"),"calcium":(800,"mg"),"phosphorus":(700,"mg"),
"magnesium":(375,"mg"),"iron":(14,"mg"),"zinc":(10,"mg"),"copper":(1,"mg"),"manganese":(2,"mg"),
"fluoride":(3.5,"mg"),"selenium":(55,"µg"),"chromium":(40,"µg"),"molybdenum":(50,"µg"),"iodine":(150,"µg")}
def validate(path=ROOT/"DataPacks/Nutrients/NUTRIENT_REFERENCE_DATABASE.json"):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    schema=json.loads((ROOT/"docs/NUTRIENT_REFERENCE_DATA_SCHEMA.json").read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    errors=list(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(data))
    assert not errors, "schema: "+"; ".join(x.message for x in errors[:6])
    assert data["schemaVersion"]=="1.1.0" and data["datasetVersion"]=="0.1.5-alpha"
    systems={x["sourceId"]:x for x in data["referenceSystems"]}
    assert len(systems)==7 and "refsys-eu-fic-1169-2011" in systems
    rights=data.get("rights",data.get("rightsPolicy",{}))
    assert "eu-document-reuse-policy" in rights["allowedRedistributionScopes"]
    rows=data["records"]
    assert len(rows)==27
    found={}
    for r in rows:
        s=systems[r["referenceSystemId"]]
        assert s["scheme"]==r["scheme"] and s["licenseStatus"]=="verified" and s["contentStatus"]=="validated-values"
        assert r["validationStatus"]=="validated"
        if r["referenceType"]=="NRV_LABELING":
            assert r["scheme"]=="EU_FIC" and r["assessmentRole"]=="labeling_only"
            assert r["redistributionScope"]=="eu-document-reuse-policy"
            assert r["reusePolicyUrl"]=="https://eur-lex.europa.eu/eli/dec/2011/833/oj/eng"
            found[r["nutrientId"]]=(r["value"],r["unit"])
        else: raise AssertionError("Only EU labeling rows are approved in this dataset version")
    assert found==EXPECTED
    for s in systems.values():
        if s["contentStatus"]=="metadata-only":
            assert not any(r["referenceSystemId"]==s["sourceId"] for r in rows)
    return {"systems":len(systems),"records":len(rows),"labelNrvs":len(found),"approvedAdequacyValues":0}
if __name__=="__main__":
    print("PASS JSON Schema Draft 2020-12")
    print("PASS registry",validate())
