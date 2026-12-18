# دفتر ثبت پرامپت‌ها و مشخصات NUTRILAB LIFE
آخرین بازبینی: 2026-12-18

این فایل فهرست مرکزی پرامپت‌های کلان، مشخصات مرحله‌ها و اسناد اجرایی است. سند مرجع هر مرحله در مخزن نگهداری می‌شود؛ ماژول‌های موجود داخل بسته Portable نیز در زمان همگام‌سازی نسخه به GitHub منتقل یا به نسخه/مسیر دقیق ارجاع داده می‌شوند. هیچ سندی صرفاً با عنوان «پرامپت» بدون جایگاه مرحله، وابستگی و معیار پذیرش اجرا نمی‌شود.

| مرحله | عنوان | سند مرجع | وضعیت |
|---|---|---|---|
| 16.3 | Smart Nutrition Plate | docs داخلی بسته 0.14.20: `docs/STAGE-16.3-SMART-NUTRITION-PLATE.md` | پیاده‌سازی پایه موجود؛ پذیرش نهایی بخشی از مرحله‌های بعد |
| 16.4 | Food Science Lab & Offline Data Center | `docs/ROADMAP_FA.md` و گزارش‌های 16.4 | بانک پایه موجود؛ ممیزی و تکمیل همچنان باز |
| 16.5 | Meal Timeline & Interactive Kitchen | سند مرحله در بسته Portable: `docs/STAGE-16.5-MEAL-TIMELINE-KITCHEN.md` | پیاده‌سازی پایه موجود؛ ممیزی |
| 16.6 | Sleep, Hydration & Supplements | سند مرحله در بسته Portable: `docs/STAGE-16.6-LIFE-SUPPORT.md` | پیاده‌سازی پایه موجود؛ ممیزی |
| 16.7 | Life Analytics & Health Calendar | سند مرحله در بسته Portable: `docs/STAGE-16.7-HEALTH-CALENDAR-ANALYTICS.md` | پیاده‌سازی پایه موجود؛ ممیزی |
| 16.8 | Design System & UX | اسناد طراحی/پذیرش در بسته Portable؛ مرجع نقشه راه | نیمه‌کامل |
| 16.9 | AI Daily Import Studio | `docs/specs/AI_DAILY_IMPORT_STUDIO_MASTER_PROMPT_FA.md` و `docs/STAGES/16.9_AI_DAILY_IMPORT_STUDIO_FA.md` | مشخصات ثبت شده؛ پیاده‌سازی باز |
| 16.10 | Nutrient Intelligence & Body Needs Monitor | `docs/specs/NUTRIENT_INTELLIGENCE_BODY_NEEDS_MASTER_PROMPT_FA.md` و `docs/STAGES/16.10_NUTRIENT_INTELLIGENCE_FA.md` | مشخصات ثبت شده؛ ممیزی/معماری آغاز شده |

## قواعد ثبت پرامپت‌های جدید
1. پرامپت کامل در `docs/specs/` نگهداری شود؛ خلاصه اجرایی در `docs/STAGES/` قرار گیرد.
2. شماره مرحله، وابستگی، نسخه مبنا، Schema، محدوده، خروجی و Done criteria ثبت شوند.
3. وضعیت هر سند با وضعیت واقعی کد فرق دارد: «ثبت‌شده» به معنی «پیاده‌سازی‌شده» نیست.
4. هنگام تکرار/توسعه یک قابلیت، سند قبلی حذف نشود؛ نسخه جدید یا تاریخچه تغییر ثبت شود.
5. هیچ داده شخصی UserData در GitHub قرار نگیرد.
6. پایان هر فاز باید Commit، تست واقعی، موارد اجرا‌نشده و گزارش تحویل ثبت کند.
