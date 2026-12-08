# گزارش اصلاحات و ممیزی پس از اصلاح اسناد Adapter — S5.5-F

- نتیجه: **PASS برای اصلاحات اسنادی و کنترل سازگاری پس از اصلاح**
- آمادگی اجرای `mapping_dry_run`: **نیازمند تصمیم/طرح اجرایی جداگانه؛ این مرحله مجوز اجرا نیست**
- شاخه: `research/konkurstudy-1405-1406`
- خط مبنا: گزارش S5.5-E، commit `164819a3a7a1cab686d6529a7c5e344aec43cfec`
- دامنه: اصلاح محدود F-01 تا F-05 و ممیزی مجدد اسناد؛ بدون کدنویسی Adapter و بدون اجرای تبدیل.

## 1. خلاصه نتیجه

هر پنج اقدام S5.5-E در سطح اسناد اعمال شد:
- F-01: literal `\\n` در سربرگ Adapter Contract و دو ردیف جدول Manifest Spec به newline واقعی تبدیل شد.
- F-02: بررسی دقیق‌تر نشان داد provenance در Manifest Spec از قبل وجود داشت، بنابراین ادعای «نبود provenance» اصلاح شد. ساختار `design_provenance` و مجموعه کامل اسناد/فایل‌های مرجع صریح و قابل آزمون شد.
- F-03: نسخه نمونه `mapping_registry_version` از `1.0-draft` به `1.1-draft` اصلاح شد.
- F-04: عبارت Gate A درباره «تعیین رفتار» Dry Run با الزام کنترل انطباق با تصمیم تثبیت‌شده S5.5-D جایگزین شد.
- F-05: ماتریس expected paths روشن می‌کند Rule ID ستون مربوط به مسیر حاضر است؛ مسیر غایبِ required باید از `GENERIC-MISSING-EXPECTED-001` استفاده کند.

کنترل پس از اصلاح، هم‌ترازی نسخه‌ها، شناسه‌های provenance، Gateها و Rule مسیر غایب را تأیید کرد.

## 2. فایل‌های اصلاح‌شده

| فایل | نسخه نهایی | Blob SHA |
|---|---|---|
| `schema/ADAPTER_V1_CONTRACT.md` | 1.2-draft | `bcd62013f23fb223795cd7242a5b4d6fc0968ad2` |
| `schema/MAPPING_MANIFEST_SPEC.md` | 1.2-draft | `e7bf08b6072a731d4f636041d70ed1fdc7d5886b` |
| `schema/ADAPTER_V1_TEST_PLAN.md` | 1.4-draft | `5a207b79b4867b9f02814ba50974994b3b236715` |
| `schema/PILOT_V01_EXPECTED_SOURCE_PATHS_MATRIX.md` | 1.0.1 | `7ce726e955979d8028c2cb53185a5dbfd0420d94` |

FIELD_MAPPING_REGISTRY، SECTION_MAPPING_RULES و observed-path matrix تغییر نکردند.

## 3. جزئیات اصلاحات

### F-01 — اصلاح literal newline
- سربرگ نسخه در Adapter Contract اکنون با عنوان بخش 1 در دو خط واقعی جداست.
- دو ردیف جدول در Manifest Spec به ردیف‌های Markdown مستقل تبدیل شدند.
- بررسی مجدد رشته literal `\\n` در دو فایل: موردی باقی نماند.

### F-02 — provenance کامل و قابل آزمون
Manifest Spec نسخه `1.2-draft` اکنون ساختار الزامی `design_provenance` را تعریف می‌کند. هر رکورد شامل:
- `document_id`
- `path`
- `version`
- `git_blob_sha`
- `role`

مجموعه الزامی شامل 10 مرجع است:
1. Adapter Contract
2. Field Mapping Registry
3. Section Mapping Rules
4. Mapping Manifest Spec
5. Adapter Test Plan
6. Observed Path Matrix
7. Expected Source Paths Matrix
8. Target Schema
9. Entity Registry Contract
10. Entity Registry Data

برای Schema، `schema_id` و `schema_version` نیز باید ثبت شوند. نسخه Registry Data از مقدار واقعی `registry_version` خوانده می‌شود. تصریح شد که Git Blob SHA با SHA-256 بایتی فایل یکسان نیست.

همچنین پس از ایجاد Adapter implementation، مسیر و Git Blob SHA دقیق کد اجراشده باید در Manifest ثبت شود. تا پیش از وجود implementation قابل ردیابی، اجرای واقعی Adapter مجاز نیست.

**توضیح اصلاح ممیزی:** provenance در نسخه قبلی کاملاً غایب نبود؛ الحاقیه S5.5-D ثبت نسخه‌ها و الزام Blob SHA را بیان می‌کرد. شکاف واقعی، کامل نبودن مجموعه مراجع نسبت به Contract و فقدان ساختار صریح رکوردهای provenance بود. این گزارش صورت دقیق‌تر یافته را ثبت می‌کند.

### F-03 — نمونه نسخه رجیستری
نمونه Manifest اکنون `mapping_registry_version=1.1-draft` دارد که با نسخه جاری Field Mapping Registry هم‌خوان است.

### F-04 — Gate A
عبارت «تعیین رفتار dry-run در حضور unresolvedهای blocking» حذف شد. Gate A اکنون کنترل پیاده‌سازی در برابر رفتار تثبیت‌شده S5.5-D و آزمون‌های C-49 تا C-57 را می‌خواهد.

### F-05 — Rule مسیر غایب
Expected Source Paths Matrix به نسخه `1.0.1` ارتقا یافت و تصریح می‌کند:
- ستون Rule ID برای نگاشت node حاضر است.
- مسیر غایب با status=required باید Rule مستقل `GENERIC-MISSING-EXPECTED-001` بگیرد.
- Rule مسیر حاضر جایگزین Rule مسیر غایب نمی‌شود.
- در نسخه 1.0.1 هیچ مسیر غایبی required نشده است؛ بنابراین missing جدیدی ایجاد نمی‌شود.

## 4. آزمون‌های مستندشده جدید

Test Plan به نسخه `1.4-draft` ارتقا یافت:
- C-56: کامل بودن design_provenance؛ دقیقاً 10 document_id یکتا، path/version/Git Blob SHA معتبر، و ثبت schema_id/schema_version.
- C-57: استفاده از Rule مستقل `GENERIC-MISSING-EXPECTED-001` برای مسیر غایب required.

Gate B از C-01 تا C-55 به C-01 تا C-57 گسترش یافت. این موارد فقط به Test Plan اضافه شده‌اند؛ **اجرا نشده‌اند**.

## 5. کنترل سازگاری پس از اصلاح

| کنترل | نتیجه |
|---|---|
| literal `\\n` در Contract و Manifest Spec | صفر مورد |
| Contract → Manifest Spec version | 1.2-draft، منطبق |
| Contract → Test Plan version | 1.4-draft، منطبق |
| Contract → Expected Matrix version | 1.0.1، منطبق |
| Manifest Spec self-provenance version | 1.2-draft، منطبق |
| Manifest Spec → Test Plan version | 1.4-draft، منطبق |
| Manifest Spec → Expected Matrix version | 1.0.1، منطبق |
| C-56 و C-57 | هر دو در Test Plan موجود |
| Gate B | C-01 تا C-57 |
| Rule مسیر غایب در Matrix | با FIELD_MAPPING_REGISTRY منطبق |
| مقایسه شاخه با خط مبنای S5.5-E | 4 فایل تغییرکرده، 0 فایل اضافه، 0 فایل حذف‌شده |

### فایل‌های محافظت‌شده

Blob SHA موارد زیر نسبت به خط مبنا بدون تغییر ماند:
- Schema v1: `329b1262097b5f97421adf944630ed184a1e36bf`
- Registry JSON: `019279175482d4f805a37b994b99667dfb7c22ad`
- Registry Validator: `8492415426a30788598490f1c7d923a414bcb3af`
- P13-EXP: `da75368a8c144289d3795fbc896e6bdb07fbe2f3`
- P20-MATH: `2749db357af203fe97f91429ee7d7c754764255a`
- P20-HUM: `27483397da1ad677232dd64781e60b9b2184367b`
- P20-EXP: `f2bd0fedcab33cd187d01d68adaf03a786b607a7`

## 6. موارد اجرا‌نشده و محدودیت‌ها

- Adapter نوشته یا اجرا نشد.
- C-01 تا C-57 اجرا نشدند؛ فقط Test Plan به‌روزرسانی شد.
- mapping_dry_run و schema_valid_conversion اجرا نشدند.
- هیچ JSON مقصد، Manifest اجرایی یا Conversion QA تولید نشد.
- هیچ PDF یا پاسخ‌نامه‌ای پردازش نشد.
- هیچ package نصب نشد.
- Registry candidates همچنان proposed و code=null هستند؛ schema_valid_conversion همچنان مجاز نیست.
- هیچ ربات، دیتابیس عملیاتی، VPS یا سروری لمس نشد.

## 7. نتیجه و پیشنهاد مرحله بعد

**S5.5-F: PASS برای اصلاح اسناد و کنترل سازگاری پس از اصلاح.**

پیشنهاد مرحله بعد: تهیه طرح اجرایی محدود برای `mapping_dry_run`، شامل ممیزی ریسک، allowlist چهار ورودی، مسیر staging، snapshot و حفاظت SHA-256، تست‌های Gate A/B، روش توقف و بازبینی مستقل خروجی‌ها. این طرح باید پیش از هر اجرای واقعی جداگانه به تأیید کاربر برسد.

این مرحله هیچ مجوزی برای پیاده‌سازی Adapter یا اجرای Dry Run ایجاد نمی‌کند.
