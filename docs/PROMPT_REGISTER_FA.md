# دفتر ثبت پرامپت‌ها و مشخصات NUTRILAB LIFE

> **اولویت P0 و قابلیت پرچم‌دار محصول: خوراک‌یار هوشمند.** تمام توسعه‌های جدید 16.9 و 16.10 باید در خدمت زنجیره گزارش آزاد تا ترازنامه روزانه باشند. 16.9 زیرساخت دریافت/اعتبارسنجی/ثبت است؛ 16.10 تجربه مرکزی کاربر است. مرجع رسمی: [Master Prompt خوراک‌یار](specs/AI_FOOD_INTELLIGENCE_WORKOUT_DAILY_BALANCE_MASTER_PROMPT_FA.md) و [ماتریس اجرای A تا I](STAGES/16.10_AI_FOOD_INTELLIGENCE_MASTER_PLAN_FA.md).
آخرین بازبینی: 2026-12-18 · نسخه برنامه: 0.14.27 · نام فارسی: دیدبان ورود روزانه · Schema: 8

این فایل فهرست مرکزی پرامپت‌های کلان، مشخصات مرحله‌ها و اسناد اجرایی است. «ثبت سند» با «پیاده‌سازی» یکی نیست. اسناد مراحل 16.1 تا 16.8 در بسته Portable موجودند؛ دو Master Build Prompt جدید 16.9 و 16.10 به‌صورت کامل در مخزن GitHub نگهداری می‌شوند.

| مرحله | عنوان | سند مرجع | وضعیت |
|---|---|---|---|
| 16.1 | Human Body Explorer | `docs/STAGE-16.1-BODY-EXPLORER.md` در بسته Portable | پیاده‌سازی پایه؛ پذیرش جامع در 17.0 |
| 16.2 | Life Pulse | `docs/STAGE-16.2-LIFE-PULSE.md` در بسته Portable | پیاده‌سازی پایه؛ پذیرش جامع در 17.0 |
| 16.3 | Smart Nutrition Plate | `docs/STAGE-16.3-SMART-NUTRITION-PLATE.md` در بسته Portable | پیاده‌سازی پایه؛ پذیرش جامع در 17.0 |
| 16.4 | Food Science Lab & Offline Data Center | `docs/ROADMAP_FA.md` و گزارش‌های 16.4 | بانک پایه موجود؛ مترادف‌ها، CIQUAL و پذیرش دسکتاپ باز |
| 16.5 | Meal Timeline & Interactive Kitchen | `docs/STAGE-16.5-MEAL-TIMELINE-KITCHEN.md` در بسته Portable | پیاده‌سازی پایه؛ ممیزی و پذیرش باقی |
| 16.6 | Sleep, Hydration & Supplements | `docs/STAGE-16.6-LIFE-SUPPORT.md` در بسته Portable | پیاده‌سازی پایه؛ ممیزی و پذیرش باقی |
| 16.7 | Life Analytics & Health Calendar | `docs/STAGE-16.7-HEALTH-CALENDAR-ANALYTICS.md` در بسته Portable | پیاده‌سازی پایه؛ ممیزی و پذیرش باقی |
| 16.8 | Design System, Muscle Map & UX | `docs/STAGE-16.8-MUSCLE-MAP.md` و `docs/STAGE-15.2-ACCESSIBILITY.md` در بسته Portable | نیمه‌کامل؛ ممیزی سراسری لازم |
| 16.9 | AI Daily Import Studio | `docs/STAGES/16.9_A_CONTRACT_ADAPTER_FA.md`، `docs/STAGES/16.9_B_PROMPT_FILE_PARSER_VALIDATOR_FA.md` و `docs/STAGES/16.9_C_PREVIEW_INSPECTOR_CONFLICT_RESOLVER_FA.md` به‌همراه پرامپت اصلی | A/B/C در 0.14.27 تکمیل/آزمون‌شده؛ D/E و پذیرش دسکتاپ باز، Commit غیرفعال |
| 16.10 | Nutrient Intelligence & Body Needs Monitor | `docs/specs/NUTRIENT_INTELLIGENCE_BODY_NEEDS_MASTER_PROMPT_FA.md` و `docs/STAGES/16.10_NUTRIENT_INTELLIGENCE_FA.md` | A و داشبورد/روند روی موتور موجود؛ B0 ممیزی مجوز؛ B-alpha بانک 0.1.5-alpha با 27 NRV برچسب‌گذاری؛ شش منبع کفایت قبلی همچنان بدون مقدار عددی؛ ادغام HTML/تحلیل کفایت باز |
| 17.0 | Comprehensive QA & Release 1.0 | `docs/ROADMAP_FA.md` و `docs/DEVICE-ACCEPTANCE-CHECKLIST_FA.md` | آغاز نشده؛ Windows PC/Edge/Chrome/USB باز |

## اسناد اصلی پرامپت
- Stage 16.9: [متن کامل پرامپت](specs/AI_DAILY_IMPORT_STUDIO_MASTER_PROMPT_FA.md) — دریافت JSON، قرارداد مستقل 1.0.0، Preview، Smart Merge، Audit Log و Rollback آفلاین.
- Stage 16.10: [متن کامل پرامپت](specs/NUTRIENT_INTELLIGENCE_BODY_NEEDS_MASTER_PROMPT_FA.md) — پایش دریافت، بانک مراجع، تفسیر علمی، تحلیل روند، پیشنهاد غذا، تعاملات و Biomarker.
- اصول ثابت محصول: [PRODUCT_PRINCIPLES_FA.md](PRODUCT_PRINCIPLES_FA.md).
- نقشه راه: [ROADMAP_FA.md](ROADMAP_FA.md).

## قواعد ثبت پرامپت‌های جدید
1. پرامپت کامل در `docs/specs/` نگهداری شود؛ خلاصه اجرایی، وابستگی‌ها و معیار پذیرش در `docs/STAGES/` قرار گیرد.
2. شماره مرحله، نسخه مبنا، Schema، وابستگی، محدوده، خروجی و Done criteria ثبت شوند.
3. وضعیت «ثبت‌شده»، «طراحی‌شده»، «پیاده‌سازی‌شده»، «آزمون‌شده» و «پذیرفته‌شده» از هم جدا باشند.
4. اسناد قبلی حذف نشوند؛ اصلاحات مهم نسخه‌گذاری یا در تاریخچه تغییرات ثبت شوند.
5. اطلاعات شخصی و UserData در GitHub عمومی قرار نمی‌گیرند.
6. پایان هر فاز باید Commit، تست واقعی، موارد اجرا‌نشده و گزارش تحویل داشته باشد.

### ثبت زیرفاز 16.10-B0 — «مرجع‌بان تغذیه»
منابع نامزد Health Canada DRI، Nordic Nutrition Recommendations 2023 و NHMRC Australia/New Zealand NRVs به فهرست منابع اضافه شدند؛ حقوق بازتوزیع هرکدام محدودیت‌های جدا دارد. بانک 0.1.4-alpha شش سیستم دارد و تا تکمیل بررسی منبع/جدول هیچ عددی منتشر نمی‌شود. ابزار اعتبارسنجی بانک و آزمون‌های CI نیز اضافه شده‌اند؛ run شماره 50359547293 با 12 آزمون موفق و نتیجه PASS برای 6 سیستم مرجع و صفر رکورد عددی تأییدشده پایان یافت. این ثبت مستندات/بانک است، نه نسخه اجرایی Portable.


### ثبت زیرفاز 16.10-B-alpha — «مرجع برچسب‌گذاری اروپا»
بانک مرجع 0.1.5-alpha و Schema مستقل 1.1.0 ثبت شد. 27 NRV از Annex XIII Part A با نوع مستقل EU_FIC/NRV_LABELING و نقش labeling_only اضافه شدند. شش سامانه DGE/EFSA/US DRI/Health Canada/NNR2023/NHMRC حفظ و metadata-only ماندند. نمونه مفسر type-aware و تست‌های محلی 22 Node + 6 Python اضافه شدند. این بسته نسخه Portable جدید نیست و ادغام در HTML و پذیرش Windows باز است.


### ثبت 16.10-B1 — نقشهٔ شاخص‌های تغذیه‌ای (0.1.6-alpha)
ممیزی فهرست پایه 73 شاخص در HTML برنامه 0.14.26 انجام شد: 25 تطبیق مستقیم شناسه/واحد، یک تطبیق مترادفی biotin به vitaminB7، و chloride بدون شاخص پایه؛ chromium تطبیق مستقیم دارد. ممیزی 0.14.27 همچنان در انتظار فایل دقیق همان نسخه است. نسخه Schema مرجع 1.2.0؛ Schema داخلی برنامه 8 بدون تغییر. 27 رکورد همچنان NRV_LABELING و فقط مخصوص برچسب‌گذاری هستند.


## ثبت قابلیت پرچم‌دار — خوراک‌یار هوشمند (نسخه مشخصات 1.0)

**عنوان:** AI Food Intelligence · Workout Analyzer · Daily Nutrition Balance  
**اولویت:** P0 / مهم‌ترین قابلیت NUTRILAB LIFE  
**سند مادر:** [پرامپت جامع خوراک‌یار هوشمند](specs/AI_FOOD_INTELLIGENCE_WORKOUT_DAILY_BALANCE_MASTER_PROMPT_FA.md)  
**ماتریس اجرایی:** [مرحله 16.10 — A تا I](STAGES/16.10_AI_FOOD_INTELLIGENCE_MASTER_PLAN_FA.md)

این قابلیت جریان مرکزی نرم‌افزار است: گزارش آزاد روزانه، Prompt Builder و تبادل دستی JSON با ChatGPT، دریافت و اعتبارسنجی محلی، تطبیق بانک، محاسبه با موتور موجود، ترازنامه دریافت در برابر نیاز/هدف معتبر، Preview و تأیید، و ثبت امن. 16.9 زیرساخت ورودی/ثبت برای این قابلیت است، نه محصول مستقل نهایی.

فازها: A ممیزی و قرارداد؛ B زبان طبیعی و ظروف؛ C ارزش غذایی؛ D تمرین؛ E آب و فعالیت و نیاز روزانه؛ F ترازنامه؛ G بانک دانش و مقایسه؛ H ثبت امن؛ I سخت‌سازی و پذیرش. وضعیت هر فاز در سند ماتریس و نقشه راه به‌صورت مجزا ثبت می‌شود. ثبت مشخصات به معنی تکمیل کد یا انتشار Portable نیست.
