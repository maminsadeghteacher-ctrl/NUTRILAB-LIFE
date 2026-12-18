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


## منبع نامزد افزوده‌شده — Health Canada DRI

در نسخه داده‌ای **0.1.3-alpha**، جدول‌های DRI سازمان Health Canada به‌عنوان منبع نامزد ثبت شده‌اند. رکورد Open Government Portal این مجموعه را تحت Open Government Licence – Canada فهرست می‌کند؛ بااین‌حال مجوز حقوق اشخاص ثالث را مستثنا می‌کند و جدول‌ها به گزارش‌های National Academies ارجاع دارند. تا تکمیل بررسی دقیق گزارش/پاورقی و دامنه حق بازتوزیع، این منبع **metadata-only** باقی می‌ماند و هیچ مقدار عددی وارد `records` نشده است.

نوع‌های EAR، RDA، AI و UL در catalog منبع OTHER/Health Canada جدا ثبت شده‌اند. این اقدام آن‌ها را با EFSA AR/PRI یا انواع دیگر هم‌ارز نمی‌کند.

گزارش ممیزی: [NUTRIENT_REFERENCE_SOURCE_AUDIT_FA.md](../../docs/NUTRIENT_REFERENCE_SOURCE_AUDIT_FA.md)  
قرارداد داده: [NUTRIENT_REFERENCE_DATA_SCHEMA.json](../../docs/NUTRIENT_REFERENCE_DATA_SCHEMA.json)


## گسترش فهرست منابع نامزد — بانک 0.1.4-alpha

دو سیستم دیگر به‌صورت فراداده ثبت شده‌اند:

- **Nordic Nutrition Recommendations 2023 (NNR2023):** جدول‌ها تا فوریه 2025 اصلاح شده‌اند؛ صفحه این انتشار مجوز اختصاصی CC BY را ذکر نمی‌کند. Open Access به‌تنهایی مجوز بازتوزیع نیست؛ وضعیت metadata-only / license unknown است.
- **NHMRC Australia/New Zealand NRVs:** سند نسخه 1.2 (سپتامبر 2017) تحت CC BY 4.0 است، اما بخش‌هایی از گزارش‌های National Academies با اجازه درج شده‌اند و حق بازتوزیع مجدد همان محتوا در نرم‌افزار هنوز باید جدا بررسی شود؛ وضعیت metadata-only / review-required است.

به همین دلیل تعداد سیستم‌های مرجع 6 است، اما `records` هنوز خالی و تعداد مقادیر عددی تأییدشده صفر است. قبل از ورود نوع‌های خاصی مانند provisional AR و RDI، Schema مستقل مرجع باید منبع‌محورتر شود. Schema داخلی برنامه همچنان 8 است.

جزئیات: [ممیزی منابع علمی و حقوق بازتوزیع](../../docs/NUTRIENT_REFERENCE_SOURCE_AUDIT_FA.md)
