# NUTRILAB LIFE 0.14.23 — Stage 16.10-B acceptance report

Date: 2026-12-18  
Application: 0.14.23 · Internal Schema: 8  
Status: Development build; not final 1.0.

## Implemented in this increment
- Exact USDA/FDC nutrient mapping increased to 66 unique internal nutrient IDs out of 73; 67 mapping rows total.
- Nine exact additions: Starch 209, Alcohol/Ethanol 221, Caffeine 262, Fluoride 313, Molybdenum 316, Folic acid 431, Total trans fatty acids 605, DHA 621 and EPA 629.
- Explicit fluoride unit conversion µg → mg is covered by a conversion test; original source amount/unit and provenance remain available.
- Seven non-equivalent IDs remain deliberately unmapped: chromium, omega3, omega6, glutamine, carotenoids, polyphenols and flavonoids.
- Missing and unsupported nutrient values remain unknown; no numeric reference value is invented. Schema 8 is unchanged.

## Dataset baseline
- USDA Foundation: 424
- USDA SR Legacy: 6,793
- USDA FNDDS: 5,263
- Unique USDA foods: 12,480
- Free Exercise DB: 887
- Branded packaged products: excluded by policy.

## Automated checks
- Tests/test_syntax.sh: 46 commands, 48 PASS markers, 0 failures.
- Draft 2020-12 nutrient reference schema: 0 validation errors.
- 147 JSON files parsed successfully.
- 16 of 16 UserData files matched the user-provided 0.14.21 ZIP byte-for-byte; no missing, extra or changed files.
- Tests ran in Linux with Node.js and Python; they are not physical Windows/browser acceptance.

## Not performed
- Windows PC / PowerShell acceptance.
- Actual Edge and Chrome desktop visual/interaction acceptance.
- Real browser file permission and save/restore round-trip on the target Windows machine.
- USB transfer, close/reopen and recovery on physical PC.
- Numeric DGE/EFSA/US DRI reference values remain metadata-only pending exact evidence and redistribution permission.
- Full type-aware interpretation, nutrient gaps/trends, food recommendations, interactions, alert engine, biomarkers and reports remain open.
- Stage 16.9 AI Daily Import Studio remains specified but not integrated.

A Chromium/Playwright attempt in the build environment was blocked by administrator policy (ERR_BLOCKED_BY_ADMINISTRATOR); no browser pass is claimed.

**Result:** automated local tests passed. This is a verified development package, not the final 1.0 release.
