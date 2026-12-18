# NUTRILAB LIFE

**Offline-first personal nutrition, body analytics and lifestyle management.**

## Data scope
- Branded packaged-food products are intentionally excluded.
- USDA Foundation Foods 2026-10, SR Legacy and FNDDS are included in every successful offline data build; exact post-filter unique counts are recorded in the generated `DataPacks/manifest.json`.
- Food counts are never copied from upstream headline totals: the manifest records the exact imported, non-branded, unique FDC IDs for each source.
- Free Exercise DB: 887 unique exercise records with Persian labels, source IDs and provenance. English source names/instructions are preserved; images are excluded because image rights are not verified.
- Persian names are tagged by localization quality; transliterations are not presented as professionally reviewed translations.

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

## Project roadmap

The staged Persian roadmap, deliverables, acceptance criteria, repository layout and per-stage handoff protocol are maintained in [`docs/ROADMAP_FA.md`](docs/ROADMAP_FA.md).

## Permanent product principles
- **PC desktop only:** Windows PC is the sole official runtime and acceptance platform. Microsoft Edge and Google Chrome desktop are the target browsers. Android, iOS and phones are outside product scope.
- Portable, offline-first operation; no network dependency at runtime.
- User profiles and personal records stay local and must never be committed to this public repository.
- Branded packaged-food products are excluded; scientific data must preserve source IDs, licensing and missing-value semantics.
- The in-app page **اصول ثابت محصول** and [docs/PRODUCT_PRINCIPLES_FA.md](docs/PRODUCT_PRINCIPLES_FA.md) are the permanent policy references.
