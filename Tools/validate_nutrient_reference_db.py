#!/usr/bin/env python3
"""Validate the NUTRILAB LIFE nutrient-reference registry and source-native rules."""
from __future__ import annotations
import json, math, sys
from pathlib import Path
from typing import Any
from jsonschema import Draft202012Validator, FormatChecker
ROOT=Path(__file__).resolve().parents[1]
ALLOWED_SCOPES={"public-domain","open-license","written-permission","official-api-terms","eu-document-reuse-policy"}
POPULATION_KEYS={"ageMinYears","ageMaxYears","ageRange","minAgeYears","maxAgeYears","lifeStage","populationGroup","populationLabel","sex","pregnancyStatus","lactationStatus","description","intendedUse"}
RESTRICTIONS={"EFSA":{"EAR","RDA","DGE_ESTIMATED_VALUE","DGE_GUIDELINE_VALUE","DGE_RECOMMENDED_INTAKE"},"DGE_OEGE":{"EAR","RDA","PRI","AI","AR"},"US_DRI":{"AR","PRI","RI","DGE_ESTIMATED_VALUE","DGE_GUIDELINE_VALUE","DGE_RECOMMENDED_INTAKE"},"EU_FIC":{"EAR","AR","RDA","PRI","AI","UL","RI"}}
EXPECTED={"vitaminA":(800,"µg"),"vitaminD":(5,"µg"),"vitaminE":(12,"mg"),"vitaminK":(75,"µg"),"vitaminC":(80,"mg"),"vitaminB1":(1.1,"mg"),"vitaminB2":(1.4,"mg"),"vitaminB3":(16,"mg"),"vitaminB6":(1.4,"mg"),"folicAcid":(200,"µg"),"vitaminB12":(2.5,"µg"),"biotin":(50,"µg"),"vitaminB5":(6,"mg"),"potassium":(2000,"mg"),"chloride":(800,"mg"),"calcium":(800,"mg"),"phosphorus":(700,"mg"),"magnesium":(375,"mg"),"iron":(14,"mg"),"zinc":(10,"mg"),"copper":(1,"mg"),"manganese":(2,"mg"),"fluoride":(3.5,"mg"),"selenium":(55,"µg"),"chromium":(40,"µg"),"molybdenum":(50,"µg"),"iodine":(150,"µg")}
def _canon(v): return json.dumps(v,sort_keys=True,ensure_ascii=False,separators=(",",":"))
def validate_registry(schema:dict[str,Any],registry:dict[str,Any])->list[str]:
    """Compatibility API used by the original Stage 16.10-B0 regression suite."""
    errors=[]
    try: Draft202012Validator.check_schema(schema)
    except Exception as exc: return [f"Invalid JSON Schema: {exc}"]
    for e in sorted(Draft202012Validator(schema,format_checker=FormatChecker()).iter_errors(registry),key=lambda x:(list(map(str,x.path)),x.message)):
        path=".".join(str(p) for p in e.absolute_path) or "$"; errors.append(f"{path}: {e.message}")
    if errors: return errors
    systems=registry.get("referenceSystems",[]); records=registry.get("records",[])
    catalog=registry.get("nativeReferenceTypeCatalog",[])
    policy=registry.get("rights",registry.get("rightsPolicy",{}))
    if policy.get("numericRedistributionDefault")!="blocked-unless-explicitly-verified": errors.append("rightsPolicy.numericRedistributionDefault must block unverified numeric redistribution")
    if policy.get("metadataOnlySourcesMayContainNumericRecords") is not False: errors.append("rightsPolicy.metadataOnlySourcesMayContainNumericRecords must be false")
    by_id={}
    for i,s in enumerate(systems):
        sid=s["sourceId"]
        if sid in by_id: errors.append(f"referenceSystems[{i}]: duplicate sourceId {sid!r}")
        else: by_id[sid]=s
    types=set()
    for i,item in enumerate(catalog):
        key=(item["scheme"],item["type"])
        if key in types: errors.append(f"nativeReferenceTypeCatalog[{i}]: duplicate scheme/type {key!r}")
        types.add(key)
    ids=set(); fingerprints=set()
    for i,r in enumerate(records):
        p=f"records[{i}]"; rid=r["recordId"]
        if rid in ids: errors.append(f"{p}: duplicate recordId {rid!r}")
        ids.add(rid)
        sid=r["referenceSystemId"]; src=by_id.get(sid)
        if src is None: errors.append(f"{p}: unknown referenceSystemId {sid!r}"); continue
        scheme=r["scheme"]; typ=r["referenceType"]
        if scheme!=src["scheme"]: errors.append(f"{p}: record scheme {scheme!r} does not match source scheme {src['scheme']!r}")
        if (scheme,typ) not in types: errors.append(f"{p}: missing native type catalog entry for {(scheme,typ)!r}")
        if typ in RESTRICTIONS.get(scheme,set()): errors.append(f"{p}: {typ} is not a native type for {scheme}; preserve the source-native term")
        if scheme=="EU_FIC" and typ!="NRV_LABELING": errors.append(f"{p}: EU FIC Annex XIII values are labeling-only, not adequacy types")
        if typ=="NRV_LABELING":
            if scheme!="EU_FIC" or r.get("assessmentRole")!="labeling_only": errors.append(f"{p}: NRV_LABELING must be EU_FIC with assessmentRole labeling_only")
            if r.get("redistributionScope")!="eu-document-reuse-policy": errors.append(f"{p}: NRV_LABELING requires EU document reuse scope")
            if r.get("reusePolicyUrl")!="https://eur-lex.europa.eu/eli/dec/2011/833/oj/eng": errors.append(f"{p}: EU reuse policy evidence is required")
        if src["contentStatus"]!="validated-values": errors.append(f"{p}: source {sid!r} is not approved for numeric values (contentStatus={src['contentStatus']!r})")
        if src["licenseStatus"]!="verified": errors.append(f"{p}: source {sid!r} has no verified redistribution license")
        if r["validationStatus"]!="validated": errors.append(f"{p}: numeric records in the distributable registry must have validationStatus='validated'")
        if r["sourceVersion"]!=src["sourceVersion"]: errors.append(f"{p}: record sourceVersion does not match its reference system")
        v=r["value"]
        if isinstance(v,bool) or not isinstance(v,(int,float)) or not math.isfinite(v): errors.append(f"{p}: value must be a finite JSON number")
        if not r["unit"].strip(): errors.append(f"{p}: unit must not be blank")
        if not isinstance(r["population"],dict) or not (set(r["population"])&POPULATION_KEYS): errors.append(f"{p}: population must identify an age range, life stage, sex or population group")
        for k in ("recordEvidenceUrl","licenseEvidenceUrl","exactSourcePage","methodology","rightsHolder"):
            if not isinstance(r.get(k),str) or not r[k].strip(): errors.append(f"{p}: {k} is required and must be non-empty")
        if r.get("redistributionScope") not in ALLOWED_SCOPES: errors.append(f"{p}: redistributionScope is not an allowed verified scope")
        fp=(r["nutrientId"],sid,typ,r["unit"],_canon(r["population"]))
        if fp in fingerprints: errors.append(f"{p}: duplicate nutrient/source/type/unit/population record")
        fingerprints.add(fp)
        if r.get("isTarget") is True or r.get("target") is True: errors.append(f"{p}: UL/reference record must not be marked as a target")
    return errors
def validate(path=None):
    target=Path(path) if path else ROOT/"DataPacks/Nutrients/NUTRIENT_REFERENCE_DATABASE.json"
    data=json.loads(target.read_text(encoding="utf-8"))
    schema=json.loads((ROOT/"docs/NUTRIENT_REFERENCE_DATA_SCHEMA.json").read_text(encoding="utf-8"))
    errs=validate_registry(schema,data)
    assert not errs,"; ".join(errs[:10])
    assert data.get("schemaVersion")=="1.2.0" and data.get("datasetVersion")=="0.1.6-alpha"
    systems={s["sourceId"]:s for s in data["referenceSystems"]}
    assert len(systems)==7 and "refsys-eu-fic-1169-2011" in systems
    rows=data["records"]; assert len(rows)==27 and all(r["referenceType"]=="NRV_LABELING" for r in rows)
    audit=data.get("applicationMappingAudit",{})
    assert audit.get("baselineAppVersion")=="0.14.26" and audit.get("targetAppVersion")=="0.14.27"
    assert audit.get("targetAuditStatus")=="pending-exact-0.14.27-source"
    assert (audit.get("appBaseIndicatorCount"),audit.get("exactIdAndUnitMatches"),audit.get("reviewedSynonymAndUnitMatches"),audit.get("noBaseIndicatorMatches"))==(73,25,1,1)
    mappings=[r.get("applicationMapping",{}) for r in rows]
    assert sum(m.get("mappingStatus")=="matched-in-0.14.26" for m in mappings)==26
    assert sum(m.get("mappingStatus")=="no-base-indicator-in-0.14.26" for m in mappings)==1
    biotin=next(r for r in rows if r["nutrientId"]=="biotin")
    assert biotin["applicationMapping"]["candidateAppNutrientId"]=="vitaminB7"
    chloride=next(r for r in rows if r["nutrientId"]=="chloride")
    assert chloride["applicationMapping"]["candidateAppNutrientId"] is None
    chromium=next(r for r in rows if r["nutrientId"]=="chromium")
    assert chromium["applicationMapping"]["candidateAppNutrientId"]=="chromium"
    found={r["nutrientId"]:(r["value"],r["unit"]) for r in rows}; assert found==EXPECTED
    for s in systems.values():
        if s["contentStatus"]=="metadata-only": assert not any(r["referenceSystemId"]==s["sourceId"] for r in rows)
    return {"systems":len(systems),"records":len(rows),"euLabelNrvs":len(rows),"approvedAdequacyValues":0,"appBaselineMatches":26,"unmatchedAppIndicators":1,"datasetVersion":data["datasetVersion"],"schemaVersion":data["schemaVersion"]}
if __name__=="__main__":
    try: print("PASS nutrient reference registry",validate())
    except Exception as exc: print("FAIL nutrient reference registry:",exc,file=sys.stderr); raise SystemExit(1)
