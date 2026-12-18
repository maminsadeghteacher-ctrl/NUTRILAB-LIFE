#!/usr/bin/env python3
"""Validate the NUTRILAB LIFE nutrient-reference registry.

Numeric records are releaseable only when the exact source, population,
methodology and redistribution rights are evidenced. Metadata-only sources
must never carry numeric rows.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

ALLOWED_SCOPES = {"public-domain", "open-license", "written-permission", "official-api-terms"}
POPULATION_KEYS = {
    "ageMinYears", "ageMaxYears", "ageRange", "lifeStage", "populationGroup",
    "populationLabel", "sex", "pregnancyStatus", "lactationStatus", "description",
}
SCHEME_TYPE_RESTRICTIONS = {
    "EFSA": {"EAR", "RDA", "DGE_ESTIMATED_VALUE", "DGE_GUIDELINE_VALUE", "DGE_RECOMMENDED_INTAKE"},
    "DGE_OEGE": {"EAR", "RDA", "PRI", "AI", "AR"},
    "US_DRI": {"AR", "PRI", "RI", "DGE_ESTIMATED_VALUE", "DGE_GUIDELINE_VALUE", "DGE_RECOMMENDED_INTAKE"},
}


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def validate_registry(schema: dict[str, Any], registry: dict[str, Any]) -> list[str]:
    """Return all schema and domain-rule violations; an empty list means pass."""
    errors: list[str] = []
    try:
        Draft202012Validator.check_schema(schema)
    except Exception as exc:
        return [f"Invalid JSON Schema: {exc}"]

    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    for error in sorted(validator.iter_errors(registry), key=lambda e: (list(map(str, e.path)), e.message)):
        path = ".".join(str(part) for part in error.absolute_path) or "$"
        errors.append(f"{path}: {error.message}")
    if errors:
        return errors

    systems = registry.get("referenceSystems", [])
    records = registry.get("records", [])
    catalog = registry.get("nativeReferenceTypeCatalog", [])
    policy = registry.get("rightsPolicy", {})

    if policy.get("numericRedistributionDefault") != "blocked-unless-explicitly-verified":
        errors.append("rightsPolicy.numericRedistributionDefault must block unverified numeric redistribution")
    if policy.get("metadataOnlySourcesMayContainNumericRecords") is not False:
        errors.append("rightsPolicy.metadataOnlySourcesMayContainNumericRecords must be false")

    system_by_id: dict[str, dict[str, Any]] = {}
    for index, system in enumerate(systems):
        source_id = system["sourceId"]
        if source_id in system_by_id:
            errors.append(f"referenceSystems[{index}]: duplicate sourceId {source_id!r}")
        else:
            system_by_id[source_id] = system

    catalog_keys: set[tuple[str, str]] = set()
    for index, item in enumerate(catalog):
        key = (item["scheme"], item["type"])
        if key in catalog_keys:
            errors.append(f"nativeReferenceTypeCatalog[{index}]: duplicate scheme/type {key!r}")
        catalog_keys.add(key)

    record_ids: set[str] = set()
    fingerprints: set[tuple[str, str, str, str, str]] = set()
    for index, record in enumerate(records):
        prefix = f"records[{index}]"
        record_id = record["recordId"]
        if record_id in record_ids:
            errors.append(f"{prefix}: duplicate recordId {record_id!r}")
        record_ids.add(record_id)

        source_id = record["referenceSystemId"]
        system = system_by_id.get(source_id)
        if system is None:
            errors.append(f"{prefix}: unknown referenceSystemId {source_id!r}")
            continue

        scheme = record["scheme"]
        if scheme != system["scheme"]:
            errors.append(f"{prefix}: record scheme {scheme!r} does not match source scheme {system['scheme']!r}")

        reference_type = record["referenceType"]
        if (scheme, reference_type) not in catalog_keys:
            errors.append(f"{prefix}: missing native type catalog entry for {(scheme, reference_type)!r}")
        if reference_type in SCHEME_TYPE_RESTRICTIONS.get(scheme, set()):
            errors.append(f"{prefix}: {reference_type} is not a native type for {scheme}; preserve the source-native term")

        if system["contentStatus"] != "validated-values":
            errors.append(f"{prefix}: source {source_id!r} is not approved for numeric values (contentStatus={system['contentStatus']!r})")
        if system["licenseStatus"] != "verified":
            errors.append(f"{prefix}: source {source_id!r} has no verified redistribution license")
        if record["validationStatus"] != "validated":
            errors.append(f"{prefix}: numeric records in the distributable registry must have validationStatus='validated'")
        if record["sourceVersion"] != system["sourceVersion"]:
            errors.append(f"{prefix}: record sourceVersion does not match its reference system")

        value = record["value"]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            errors.append(f"{prefix}: value must be a finite JSON number")
        if not record["unit"].strip():
            errors.append(f"{prefix}: unit must not be blank")
        if not isinstance(record["population"], dict) or not (set(record["population"]) & POPULATION_KEYS):
            errors.append(f"{prefix}: population must identify an age range, life stage, sex or population group")

        for key in ("recordEvidenceUrl", "licenseEvidenceUrl", "exactSourcePage", "methodology", "rightsHolder"):
            val = record.get(key)
            if not isinstance(val, str) or not val.strip():
                errors.append(f"{prefix}: {key} is required and must be non-empty")

        if record.get("redistributionScope") not in ALLOWED_SCOPES:
            errors.append(f"{prefix}: redistributionScope is not an allowed verified scope")

        fingerprint = (
            record["nutrientId"], source_id, reference_type,
            record["unit"], _canonical(record["population"]),
        )
        if fingerprint in fingerprints:
            errors.append(f"{prefix}: duplicate nutrient/source/type/unit/population record")
        fingerprints.add(fingerprint)

        if record.get("isTarget") is True or record.get("target") is True:
            errors.append(f"{prefix}: UL/reference record must not be marked as a target")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", default="docs/NUTRIENT_REFERENCE_DATA_SCHEMA.json")
    parser.add_argument("--database", default="DataPacks/Nutrients/NUTRIENT_REFERENCE_DATABASE.json")
    args = parser.parse_args()
    try:
        schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
        registry = json.loads(Path(args.database).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: could not read JSON input: {exc}", file=sys.stderr)
        return 2

    errors = validate_registry(schema, registry)
    if errors:
        print(f"FAIL: {len(errors)} nutrient reference validation error(s)")
        for item in errors:
            print(f"- {item}")
        return 1
    print(
        "PASS: nutrient reference schema/domain validation; "
        f"{len(registry.get('referenceSystems', []))} source systems; "
        f"{len(registry.get('records', []))} approved numeric records."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
