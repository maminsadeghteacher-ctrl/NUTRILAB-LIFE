#!/usr/bin/env python3
"""Idempotently merge the EU FIC label-only subset into a nutrient reference database."""
import json
from datetime import datetime,timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE_ID="refsys-eu-fic-1169-2011"
def augment(master,subset):
    if master.get("format")!="nutrilab.nutrient-reference-database": raise ValueError("unexpected registry format")
    if master.get("schemaVersion") not in {"1.0.0","1.1.0"}: raise ValueError("unsupported schema version")
    by_id={r["recordId"]:r for r in master.setdefault("records",[])}
    for r in subset["records"]:
        old=by_id.get(r["recordId"])
        if old is not None and old!=r: raise ValueError("conflicting record "+r["recordId"])
        if old is None: master["records"].append(r)
    systems=master.setdefault("referenceSystems",[])
    source=next((x for x in systems if x.get("sourceId")==SOURCE_ID),None)
    if source is None:
        systems.append({"sourceId":SOURCE_ID,"scheme":"EU_FIC","organization":"European Parliament and Council / EUR-Lex",
          "title":"Regulation (EU) No 1169/2011 — Annex XIII Part A, adult food-labelling NRVs",
          "sourceVersion":subset["sourceVersion"],"publicationDate":"2011-10-25","accessedAt":"2026-12-18",
          "url":subset["sourceUrl"],"licenseStatus":"verified","contentStatus":"validated-values",
          "methodology":"Food-labelling values only; not dietary requirements or personal targets.",
          "notes":"EUR-Lex reuse conditions, attribution, exceptions and third-party rights apply."})
    elif source.get("scheme")!="EU_FIC" or source.get("url")!=subset["sourceUrl"]: raise ValueError("EU FIC source mismatch")
    catalog=master.setdefault("nativeReferenceTypeCatalog",[])
    if not any(x.get("scheme")=="EU_FIC" and x.get("type")=="NRV_LABELING" for x in catalog):
        catalog.append({"scheme":"EU_FIC","type":"NRV_LABELING","labelEn":"Nutrient Reference Value for food labelling",
          "labelFa":"مقدار مرجع تغذیه‌ای برای برچسب‌گذاری مواد غذایی",
          "interpretation":"Label-only; never an adequacy or personal target.","mustNotAlias":["EAR","AR","RDA","PRI","AI","UL"]})
    chapters=master.setdefault("sourceChapterCatalog",[])
    if not any(x.get("sourceId")==SOURCE_ID and x.get("chapter")=="Annex XIII Part A" for x in chapters):
        chapters.append({"sourceId":SOURCE_ID,"edition":subset["sourceVersion"],"chapter":"Annex XIII Part A",
          "nutrients":[r["nutrientId"] for r in subset["records"]],"status":"licensed-values"})
    rights=master.setdefault("rights",master.get("rightsPolicy",{}))
    scopes=rights.setdefault("allowedRedistributionScopes",[])
    if "eu-document-reuse-policy" not in scopes: scopes.append("eu-document-reuse-policy")
    if "rightsPolicy" in master: master["rightsPolicy"]=rights
    note="EU FIC Annex XIII Part A NRVs are food-labelling benchmarks only, not adequacy values or personal targets."
    if note not in master.setdefault("notes",[]): master["notes"].append(note)
    master["applicationMappingAudit"]=subset["applicationMappingAudit"]
    master["schemaVersion"]="1.2.0"; master["datasetVersion"]="0.1.6-alpha"
    master["generatedAt"]=datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00","Z")
    return master
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(); p.add_argument("--master",required=True,type=Path); p.add_argument("--subset",type=Path,default=ROOT/"DataPacks/Nutrients/EU_FIC_NRV_LABELING_ANNEX_XIII.json"); p.add_argument("--output",required=True,type=Path)
    a=p.parse_args(); d=augment(json.loads(a.master.read_text(encoding="utf-8")),json.loads(a.subset.read_text(encoding="utf-8")))
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(d,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("PASS merged registry",len(d["referenceSystems"]),"systems",len(d["records"]),"records")
