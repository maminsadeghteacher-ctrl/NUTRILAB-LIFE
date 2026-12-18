# NUTRILAB LIFE

**Offline-first personal nutrition, body analytics and lifestyle management.**

## Repository status
This public repository currently contains the data-engineering pipeline, dictionaries, exercise source pack, tests and documentation. The full portable desktop application source is not yet committed to this repository. The full Portable package is assembled separately from the application's HTML source and generated offline data packs; the GitHub Actions ZIP is a database-only artifact, not the complete application.

## Data scope
- Branded packaged-food products are intentionally excluded.
- USDA Foundation Foods 2026-10, SR Legacy and FNDDS are included in every successful offline data build; exact post-filter unique counts are recorded in the generated `DataPacks/manifest.json`.
- Food counts are never copied from upstream headline totals: the manifest records the exact imported, non-branded, unique FDC IDs for each source.
- Free Exercise DB: 887 unique exercise records with Persian labels, source IDs and provenance. English source names/instructions are preserved; images are excluded because image rights are not verified.
- Persian names are tagged by localization quality; transliterations are not presented as professionally reviewed translations. Persian and English search terms are normalized for Arabic/Persian character variants, diacritics, half-space and digits.

## Build
GitHub Actions workflow **Build offline food and exercise databases** downloads official public datasets, excludes branded items, creates Persian-labelled JSON shards and publishes one ZIP artifact. Dataset packs are generated artifacts and are not committed as hundreds of megabytes to Git.

## Data integrity
- Original source IDs, provenance, licenses and nutrient rows are retained.
- Unknown nutrient values are not guessed or converted to zero.
- Exercise MET/calories, sets and repetitions are not invented.
- Branded products and unverified exercise images are not included.
- User-specific profile and journal data must remain local and must never be committed.

## Sources
- USDA FoodData Central: https://fdc.nal.usda.gov/ — public domain / CC0.
- Free Exercise DB: https://github.com/yuhonas/free-exercise-db — exercise text under Unlicense.
- CIQUAL 2025 is a planned additional source and will only be included with its attribution/license text and original source version.

## Verified data build and portable application — 2026-12-18
The latest successful GitHub Actions build after named-brand filter updates (commit 355002e1ab2e149ff0fe604202dcfaeaa85348c7, run [50313304851](https://github.com/maminsadeghteacher-ctrl/NUTRILAB-LIFE/actions/runs/50313304851)) produced **12,480 unique unbranded USDA food records**: 424 Foundation, 6,793 SR Legacy and 5,263 FNDDS. The generated source pack contains 126 source JSON shards. The portable app's embedded SR/FNDDS search index contains 12,056 rows in 121 gzip shards; Foundation is a separate 424-row seed. The exercise library contains 887 records. The Persian food dictionary has 332 matching patterns; these are not food-record counts. CI passed the dictionary/normalizer tests and build/integrity steps.

The full `NUTRILAB-LIFE-دیدبان-ورود-روزانه-0.14.27.zip` is a separately assembled PC-only application package delivered as a conversation artifact; it is not a GitHub Release asset. The Persian release name is **دیدبان ورود روزانه**; internal Schema remains 8. Stage 16.9-A/B/C now provide the independent daily-import 1.0.0 contract and non-mutating Schema-8 adapter, offline Prompt Builder, JSON template, local file parser/validator, record-level preview, Data Integrity Inspector, explicit non-branded food matching and session-only conflict decisions. No record can be committed; `canCommit=false`. The local automated suite passed 52 test commands with 54 PASS outputs and zero failures; 148 JSON files parsed, with zero JSON Schema meta-validation errors. All 16 UserData files remain byte-identical to the 0.14.21 baseline. Physical Windows/Edge/Chrome/USB acceptance remains open. See [the 0.14.27 acceptance report](docs/ACCEPTANCE-REPORT-0.14.27.md) and [Stage 16.9-C report](docs/STAGES/16.9_C_PREVIEW_INSPECTOR_CONFLICT_RESOLVER_FA.md).



## USDA nutrient mapping audit — 0.14.23
The portable build maps 66 of 73 base nutrient IDs through 67 direct FDC mapping rows. Nine exact additions (starch, ethanol, caffeine, fluoride, molybdenum, folic acid, total trans fatty acids, DHA and EPA) include tested unit handling. Seven scientifically non-equivalent IDs remain deliberately unmapped. See [the mapping audit](docs/NUTRIENT_MAPPING_AUDIT_FA.md) and [machine-readable audit record](docs/FDC_NUTRIENT_MAPPING_AUDIT_0.14.23.json). Missing source nutrients remain unknown; no medical deficiency diagnosis or numeric nutrient-reference value is generated from incomplete data.

## Project roadmap

The staged Persian roadmap, deliverables, acceptance criteria, repository layout and per-stage handoff protocol are maintained in [`docs/ROADMAP_FA.md`](docs/ROADMAP_FA.md).

The prompt register is maintained in [`docs/PROMPT_REGISTER_FA.md`](docs/PROMPT_REGISTER_FA.md). Stage 16.9 (AI Daily Import Studio) and stage 16.10 (Nutrient Intelligence & Body Needs Monitor) each have a full specification under `docs/specs/` and an implementation plan under `docs/STAGES/`.



## Stage 16.10 — Nutrient Intelligence
The 0.14.21 portable build contains a partial Stage 16.10-A implementation: nutrient-intake overview using the existing aggregation engine, separate food/supplement averages, complete/incomplete/unlogged coverage, and an offline metadata registry for DGE/ÖGE, EFSA and US DRI. The registry intentionally has **0 approved numeric reference values** until source methodology and redistribution rights are checked. Internal Schema 8 is unchanged. See [`docs/NUTRIENT_REFERENCE_SOURCE_AUDIT_FA.md`](docs/NUTRIENT_REFERENCE_SOURCE_AUDIT_FA.md), [`docs/NUTRIENT_MAPPING_AUDIT_FA.md`](docs/NUTRIENT_MAPPING_AUDIT_FA.md), and [`docs/ACCEPTANCE-REPORT-0.14.21.md`](docs/ACCEPTANCE-REPORT-0.14.21.md). The full portable HTML remains a separately delivered artifact, not committed to this public repository.

The **AI Daily Import Studio (stage 16.9)** has completed sub-stages 16.9-A/B/C at code and automated-test level. Portable 0.14.27 (Persian release name **دیدبان ورود روزانه**) includes the three-column day/record preview, Data Integrity Inspector, explicit non-branded food matching and session-only conflict decisions. Decisions do not modify current records; no commit is available. This public repository contains specifications and reports, not the full portable HTML application or UserData. Smart Merge, transactional commit/undo and Windows desktop acceptance remain open. See the [16.9-A report](docs/STAGES/16.9_A_CONTRACT_ADAPTER_FA.md), [16.9-B report](docs/STAGES/16.9_B_PROMPT_FILE_PARSER_VALIDATOR_FA.md), [16.9-C report](docs/STAGES/16.9_C_PREVIEW_INSPECTOR_CONFLICT_RESOLVER_FA.md), [implementation plan](docs/STAGES/16.9_AI_DAILY_IMPORT_STUDIO_FA.md), and [original master prompt](docs/specs/AI_DAILY_IMPORT_STUDIO_MASTER_PROMPT_FA.md).

## Permanent product principles
- **PC desktop only:** Windows PC is the sole official runtime and acceptance platform. Microsoft Edge and Google Chrome desktop are the target browsers. Android, iOS and phones are outside product scope.
- Portable, offline-first operation; no network dependency at runtime.
- User profiles and personal records stay local and must never be committed to this public repository.
- Branded packaged-food products are excluded; scientific data must preserve source IDs, licensing and missing-value semantics.
- The in-app page **اصول ثابت محصول** and [docs/PRODUCT_PRINCIPLES_FA.md](docs/PRODUCT_PRINCIPLES_FA.md) are the permanent policy references.


## Nutrient reference governance — 2026-12-18
The nutrient reference registry is now dataset **0.1.4-alpha** with **six source systems**. Health Canada DRI tables are `review-required / metadata-only` because the Open Government Licence – Canada excludes third-party rights. Nordic Nutrition Recommendations 2023 is `unknown / metadata-only` because its publication-specific page does not state a reuse licence; the Nordic Council's general Open Access policy does not itself transfer copyright. NHMRC Australia/New Zealand NRVs are `review-required / metadata-only`: the publication states CC BY 4.0 but separately documents permission from National Academies Press to include specified DRI report sections, so reuse of those portions needs exact review. DGE/ÖGE and EFSA also remain metadata-only; no numeric reference rows have been admitted.

A dedicated validator and automated tests enforce schema validity, source/version matching, native reference-type separation, population scope, and explicit redistribution evidence before any numeric row can enter a release dataset. GitHub Actions run [50359547293](https://github.com/maminsadeghteacher-ctrl/NUTRILAB-LIFE/actions/runs/50359547293) passed 12 tests and registry validation: 6 source systems, 0 approved numeric records. This is a data-governance change in the public repository, not a new portable application build. The full portable HTML remains separate and is not committed here. See [Stage 16.10-B0](docs/STAGES/16.10_B_REFERENCE_DATABASE_FA.md) and [the source-rights audit](docs/NUTRIENT_REFERENCE_SOURCE_AUDIT_FA.md).


## Nutrient reference data update — 16.10-B-alpha

The reference registry is now **0.1.5-alpha**, Persian release name **مرجع برچسب‌گذاری اروپا**. It preserves the six existing metadata-only reference systems and adds EU FIC as the seventh system with 27 Annex XIII Part A adult food-labelling NRVs. These are `NRV_LABELING` values only—not EAR, AR, RDA, PRI, AI, UL, dietary adequacy thresholds or personal targets. The six previous systems still contribute **zero numeric adequacy records**. The independent reference schema is 1.1.0; application Schema 8 is unchanged. This is a data/contract/interpreter development update, **not a new portable application build**; the HTML application remains outside this public repository.

See [the stage report](docs/STAGES/16.10_B_EU_FIC_LABEL_NRV_FA.md), [acceptance report](docs/ACCEPTANCE-REPORT-16.10-B-alpha.md), [source audit](docs/NUTRIENT_REFERENCE_SOURCE_AUDIT_FA.md), and [nutrient registry readme](DataPacks/Nutrients/README_FA.md).


## Nutrient reference map — 16.10-B1 / 0.1.6-alpha

Persian release name: **نقشهٔ شاخص‌های تغذیه‌ای**. The EU FIC label-only reference dataset remains 27 NRVs, strictly `NRV_LABELING` / `labeling_only`. A source audit of the actual 0.14.26 portable archive's `index.html` found 73 unique base nutrient IDs: 25 direct ID+unit matches, one reviewed synonym (EU `biotin` to app `vitaminB7`), and one missing app base indicator (`chloride`). Chromium is a direct ID+unit match. This evidence is limited to 0.14.26; the exact 0.14.27 HTML/ZIP was not available, so its status remains pending. Reference DB schema is 1.2.0; in-app Schema 8 is unchanged. No new portable application build was made.

See [16.10-B1 mapping audit](docs/STAGES/16.10_B1_APPLICATION_MAPPING_AUDIT_FA.md), [acceptance report](docs/ACCEPTANCE-REPORT-16.10-B1-alpha.md), [reference registry](DataPacks/Nutrients/NUTRIENT_REFERENCE_DATABASE.json), and [schema](docs/NUTRIENT_REFERENCE_DATA_SCHEMA.json).


## Product flagship — خوراک‌یار هوشمند

**خوراک‌یار هوشمند (AI Food Intelligence · Workout Analyzer · Daily Nutrition Balance) اولویت P0 و مهم‌ترین قابلیت NUTRILAB LIFE است.** هدف، تبدیل گزارش آزاد غذا، نوشیدنی، تمرین و فعالیت روزانه به داده ساختاریافته، محاسبه محلی با موتور موجود و ترازنامه شفاف دریافت در برابر نیاز/هدف معتبر است. AI از طریق Prompt Builder و تبادل دستی JSON با ChatGPT استفاده می‌شود؛ برنامه برای کارکرد معمول به AI API یا اینترنت وابسته نیست.

- [پرامپت مادر رسمی نسخه 1.0](docs/specs/AI_FOOD_INTELLIGENCE_WORKOUT_DAILY_BALANCE_MASTER_PROMPT_FA.md)
- [ماتریس ممیزی و نقشه اجرای A تا I](docs/STAGES/16.10_AI_FOOD_INTELLIGENCE_MASTER_PLAN_FA.md)
- [نقشه راه رسمی](docs/ROADMAP_FA.md)

مرحله 16.9 زیرساخت دریافت و ثبت امن این جریان است؛ مرحله 16.10 تجربه مرکزی خوراک‌یار و ترازنامه روزانه را می‌سازد. موتور مواد مغذی و Schema 8 باید حفظ شوند؛ داده ناموجود صفر نیست؛ پروفایل AI منبع مرجع نیست؛ NRV برچسبی EU FIC معیار کفایت تغذیه‌ای نیست. این ثبت راهبردی به معنی ادغام این قابلیت در HTML یا انتشار Portable جدید نیست.
