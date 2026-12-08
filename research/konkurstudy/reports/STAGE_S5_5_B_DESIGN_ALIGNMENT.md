# گزارش تکمیل اصلاحات اسنادی Adapter — S5.5-B

- تاریخ: 2026-12-08
- شاخه: `research/konkurstudy-1405-1406`
- مبنای ممیزی: گزارش S5.5-A، HEAD `d2ac7d9b7a808ab3f325270dae00e394d3cc3b2f`
- وضعیت: **PASS — اصلاحات اسنادی انجام و راستی‌آزمایی شدند؛ پیاده‌سازی همچنان مجاز/انجام‌شده نیست.**
- دامنه: فقط قراردادها، رجیستری نگاشت، قواعد section، Manifest spec، Test Plan و ماتریس پوشش چهار پایلوت.

## 1. خلاصه

شش موضوع مسدودکننده S5.5-A در سطح اسناد طراحی پاسخ داده شدند:
1. تفکیک `mapping_dry_run` از `schema_valid_conversion`.
2. تعریف دقیق Inventory و مسیرهای missing در Manifest.
3. تخصیص Rule ID پایدار به قواعد نگاشت و fallbackها.
4. تثبیت الگوریتم شناسه‌های evidence و section.
5. تعریف نگاشت دقیق verification_status و سیاست unresolved.
6. ایجاد ماتریس پوشش واقعی مسیرهای چهار پایلوت.

در جریان هم‌ترازسازی، دو ابهام مهم نیز صریحاً ثبت شدند:
- confidence سطح آزمون در هر چهار پایلوت متن چندسطحی دارد و نباید به high/medium تقلیل یابد.
- در P20-EXP، metadata شامل count/duration دهم‌ویازدهم است، درحالی‌که قاعده section قبلی فقط بخش دوازدهم را می‌ساخت؛ این تناقض اکنون blocking است.

## 2. اسناد به‌روزشده

| فایل | نسخه/محتوا | Blob SHA |
|---|---|---|
| `schema/ADAPTER_V1_CONTRACT.md` | قرارداد 1.1؛ دو mode اجرایی و خروجی هر mode | `57fccfc5adf84aa43ae0cac583841f1d97976b7c` |
| `schema/FIELD_MAPPING_REGISTRY.md` | رجیستری 1.1؛ Rule IDها، verification exact map، confidence و evidence IDs | `45864a7f81784fdcbd6da11d5f02b7aad93908cc` |
| `schema/SECTION_MAPPING_RULES.md` | قواعد 1.1؛ شناسه section و تعارض P20-EXP | `d6ef535b9c170cc5373834355abeca99ab3563c0` |
| `schema/MAPPING_MANIFEST_SPEC.md` | Manifest 1.1؛ traversal، inventory، missing، execution mode و evidence notes | `15eac063bb6f9bf02e4f9c71c7620eccf8b09e0b` |
| `schema/ADAPTER_V1_TEST_PLAN.md` | Test Plan 1.2؛ آزمون‌های مشترک C-01 تا C-48 و 31 آزمون اختصاصی | `8f289fd89fde8cb8aa70021b8355ba9fe41744ce` |
| `schema/PILOT_V01_FIELD_COVERAGE_MATRIX.md` | فایل جدید؛ ماتریس مسیرهای مشاهده‌شده چهار پایلوت | `6900b02db14a2f763e86c06cb4f66786c38789e9` |

## 3. تصمیم‌های تثبیت‌شده

### 3.1 دو mode اجرایی

**mapping_dry_run**
- فقط Mapping Manifest و Conversion QA تولید می‌شوند.
- JSON مقصد v1 تولید نمی‌شود.
- `target.document_status=not_generated` و `target.output_path=null`.
- QA اعتبارسنجی Schema مقصد برابر not_applicable است، نه PASS.

**schema_valid_conversion**
- فقط پس از approved بودن تمام کدهای Registry، رفع تمام blocking unresolvedها، پوشش کامل Manifest و معتبر بودن تمام روابط section/evidence.
- سه خروجی JSON v1، Manifest و Conversion QA در staging.
- با شکست هر Gate، JSON مقصد تولید نمی‌شود و اجرا blocked می‌ماند.

### 3.2 Inventory و Manifest

- ریشه با JSON Pointer خالی `""` ثبت می‌شود.
- object، array، scalar، null و container خالی هرکدام node مستقل‌اند.
- RFC 6901 و escape کلیدهای `~` و `/` الزامی است.
- مسیرهای missing در فهرست مستقل‌اند و وارد source_inventory نمی‌شوند.
- رابطه شمارش: `mapping_count = inventory_count + missing_expected_field_count`.
- کلید غایب صرفاً به دلیل نبود در یکی از پایلوت‌ها missing محسوب نمی‌شود؛ ماتریس expected باید آن را برای همان variant الزام کرده باشد.

### 3.3 Rule ID و شناسه‌های پایدار

- Rule IDهای ماتریس پوشش با رجیستری نگاشت تطبیق داده شدند؛ Rule ID تعریف‌نشده باقی نماند.
- evidence ID بر پایه exam_id و JSON Pointer دقیق node حامل شاهد و SHA-256 کامل ساخته می‌شود.
- section ID بر پایه exam_id، anchor pointerهای مرتب‌شده و role ثابت ساخته می‌شود.
- استفاده از شماره ترتیبی برای شناسه evidence ممنوع و قاعده قبلی آن صریحاً superseded شد.
- collision یا canonical-input mismatch موجب توقف blocking است.

### 3.4 verification و confidence

- چهار مقدار واقعی verification سطح آزمون دقیقاً به `independently_rechecked` نگاشت می‌شوند؛ هیچ‌کدام cross_checked نیستند.
- verificationهای سطح syllabus row متن خام در Manifest باقی می‌مانند.
- confidence چندسطحی به high یا medium تقلیل داده نمی‌شود؛ تا رفع ابهام unresolved/blocking باقی می‌ماند.

### 3.5 Evidence رشته‌ای

- `exam.source_evidence[]` objectهای شاهد مستقل‌اند.
- `syllabus_rows[*].source_evidence` در پایلوت‌ها string است و ممکن است locator و توضیح را ترکیب کند.
- کل رشته بدون تقسیم حدسی حفظ می‌شود؛ locator برابر null می‌ماند مگر grammar مصوبی بعداً تعریف شود.
- متن خلاصه تحلیلگر نقل‌قول لفظی معرفی نمی‌شود.

## 4. موارد blocking باقی‌مانده

| مورد | وضعیت | اثر |
|---|---|---|
| Registry institution/field | همه نامزدها proposed و code=null | schema_valid_conversion برای هر چهار پایلوت blocked |
| P13-EXP: flag دهم/یازدهم و دفترچه عمومی اختیاری | unresolved | section assignment قطعی ممنوع |
| P20-HUM: بخش مستقل «پایه» | unresolved | تبدیل نهایی انسانی blocked |
| P20-EXP: count/duration دهم/یازدهم در metadata در برابر قاعده فقط-دوازدهم | تعارض قراردادی ثبت‌شده در C-48 | section دهم/یازدهم ساخته نمی‌شود؛ conversion blocked |
| confidence چندسطحی سطح آزمون | unresolved | تبدیل enum قطعی ممنوع |

این موانع با اصلاح سند پنهان یا رفع نشده‌اند؛ به‌صورت صریح حفظ شده‌اند.

## 5. راستی‌آزمایی مستقل پس از ثبت

- ماتریس پوشش از چهار JSON واقعی پایلوت در GitHub ساخته شد.
- تمام Rule IDهای ارجاع‌شده در ماتریس در FIELD_MAPPING_REGISTRY تعریف شده‌اند؛ تعداد Rule ID تعریف‌نشده: صفر.
- هر چهار مقدار واقعی verification سطح آزمون در جدول exact mapping وجود دارند.
- canonical input شناسه evidence و section در اسناد مربوطه با Test Plan تطبیق داده شد.
- فیلدهای mode در Manifest و Adapter Contract کنترل شدند.
- C-48 برای تعارض P20-EXP ثبت شد.
- Blob SHA فایل‌های زیر بدون تغییر ماندند:
  - Schema v1: `329b1262097b5f97421adf944630ed184a1e36bf`
  - Registry JSON: `019279175482d4f805a37b994b99667dfb7c22ad`
  - Registry Validator: `8492415426a30788598490f1c7d923a414bcb3af`
  - چهار JSON پایلوت: مطابق SHAهای تثبیت‌شده S5.4-D.

مقایسه GitHub از HEAD مبنای S5.5-A تا HEAD نهایی:
- ahead_by=23
- behind_by=0
- دقیقاً 6 فایل: پنج فایل modified و یک فایل added.
- هیچ فایل دیگری در compare دیده نشد.

## 6. موارد اجرا‌نشده و محدودیت‌ها

- Adapter نوشته یا اجرا نشد.
- هیچ mapping_dry_run اجرا نشد.
- هیچ JSON مقصد ساخته نشد.
- هیچ تست اجرایی جدیدی اجرا نشد؛ C-23 تا C-48 برنامه آزمون مستندشده‌اند، نه نتیجه PASS اجرایی.
- هیچ PDF یا دفترچه سؤال/پاسخ‌نامه پردازش نشد.
- Schema، Registry JSON، Validator و چهار پایلوت تغییر نکردند.
- هیچ دسترسی به ربات، دیتابیس عملیاتی، VPS یا سرور انجام نشد.

## 7. نتیجه و پیشنهاد مرحله بعد

**S5.5-B: PASS برای تکمیل اصلاحات اسنادی و کنترل سازگاری اولیه.**

این PASS به معنی آماده بودن Adapter برای تبدیل نهایی یا اثبات صحت داده‌ها نیست.

مرحله بعد پیشنهادی: **S5.5-C — ممیزی مستقل نهایی اسناد پس از اصلاح**؛ تمرکز بر:
1. بازبینی تعارض‌های section، خصوصاً P20-EXP.
2. بازبینی تطبیق هر مسیر ماتریس با Rule ID و target behavior.
3. بررسی دقیق expected/missing paths و رفتار Dry Run.
4. بررسی سازگاری schema_valid_conversion با Registry و تمام blocking gates.
5. صدور فهرست نهایی مواردی که برای mapping_dry_run مجاز/غیرمجازند.

پس از S5.5-C، طرح اجرای Dry Run جداگانه برای تأیید کاربر ارائه می‌شود. هیچ مجوزی برای پیاده‌سازی یا تبدیل از این گزارش استنباط نمی‌شود.
