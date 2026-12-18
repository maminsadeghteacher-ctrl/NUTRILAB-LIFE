# Nutrient Reference Database — 0.1.2-alpha

This offline package currently contains source metadata, native reference-type definitions and DGE/ÖGE chapter currency metadata. The numeric records array is intentionally empty: no numeric requirement or upper-limit values have passed both exact scientific provenance and redistribution-rights review.

## Reference systems
- DGE/ÖGE: third edition, first issue 2025; current source erratum status recorded through May 2026. The 12 chapter groups include source-reported nutrient derivation basis years. These basis years are not the edition publication date.
- EFSA: source-native AR, PRI, AI, RI and UL remain separate; AR is not relabelled as US EAR. The public topic page review date is not treated as publication date for every DRV.
- US DRI / National Academies: EAR, RDA, AI and UL remain specific to the source report and population/life-stage group.

## Rights and validation
Access to a PDF, Excel file, finder or online table is not automatically permission to redistribute numeric content. Each future record must carry exact page/opinion evidence, population, value/unit, methodology, source version, license evidence, rights holder and permitted redistribution scope. Records from metadata-only sources are blocked by the application validator.

Schema 1.0.0 is separate from application Schema 8. No numeric value is currently approved. Empty records do not mean zero intake or zero nutritional need.

The portable application 0.14.23 also has an independent USDA/FDC mapping audit: 66 of 73 base nutrient IDs mapped directly; 7 scientifically non-equivalent IDs remain unmapped. See docs/NUTRIENT_MAPPING_AUDIT_FA.md.
