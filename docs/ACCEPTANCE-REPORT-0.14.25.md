# NUTRILAB LIFE — Acceptance Report 0.14.25

**Date:** 2026-12-18  
**App version:** 0.14.25  
**Internal schema:** 8  
**Status:** Development preview; partial delivery for Stage 16.9-A.

## Result

**Accepted within the scope of 16.9-A.** The daily import contract 1.0.0, independent JSON Schema Draft 2020-12 and pure adapter that plans mappings to Schema 8 were implemented and tested. The adapter does not mutate current data and keeps `canCommit=false`.

## Evidence

| Check | Result |
|---|---:|
| Automated test commands | 49 |
| PASS markers | 51 |
| Failures | 0 |
| JSON files parsed | 148 |
| JSON Schema errors | 0 |
| UserData files compared to 0.14.21 baseline | 16/16 byte-identical |
| Internal schema migration | None; Schema 8 unchanged |

## Accepted scope

- Offline `nutrilab-life.daily-import` 1.0.0 contract and strict JSON Schema.
- Exact catalog-ID food/supplement matching; no name-only auto-match.
- Unit conversion only through explicit base units, registered portions or food-specific density.
- Sleep timestamp, timezone and wake-up date validation.
- Staging of non-mappable records: unknown food, unsupported hydration, supplements, measurements, workout structures, notes, day status and catalog proposals.
- Independent preservation of workout plan/actual.
- No mutation of existing data and no commit.

## Not accepted in this version

| Capability | Status |
|---|---|
| Prompt Builder and JSON file input | 16.9-B, open |
| UI-connected validation and error display | 16.9-B, open |
| Preview, Data Integrity Inspector and Conflict Resolver | 16.9-C, open |
| Smart Merge, native snapshots, transaction, audit log and undo | 16.9-D, open |
| Final UI, offline and desktop Edge/Chrome tests | 16.9-E, open |
| Windows PowerShell and physical USB | Not tested |

## Conclusion

**16.9-A is accepted; Stage 16.9 overall remains partial.** Version 0.14.25 does not present file import or final record registration in the application UI. Windows, Edge, Chrome, directory-permission and USB acceptance remain outstanding.

Automated test report: `Tests/TEST_REPORT_0.14.25.txt`.
