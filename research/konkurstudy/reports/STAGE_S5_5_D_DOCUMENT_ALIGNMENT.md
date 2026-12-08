# گزارش هم‌ترازسازی اسناد Adapter — S5.5-D

- نتیجه: **PASS WITH ACTION ITEMS**
- دامنه: فقط اسناد طراحی و قراردادها؛ بدون کدنویسی و بدون اجرای تبدیل.
- شاخه: `research/konkurstudy-1405-1406`
- خط مبنا: گزارش S5.5-C در commit `f3af6ab9584761b57017deaa389a37d2731cc72e`
- آخرین commit پیش از این گزارش: `4729ad1697da4298f708b06559f464ed831d9941`

## 1. خلاصه اجرایی

S5.5-D اصلاحات اسنادی مصوب را انجام داد:
1. معنای `execution.status` از `conversion_readiness` و `acceptance_status` جدا شد.
2. اعتبار Schema و Semantic QA در Dry Run به‌صورت یکتا `not_applicable` تعریف شد.
3. ماتریس جدید انتظار مسیرهای منبع به تفکیک چهار پایلوت ایجاد شد.
4. نسخه اسناد طراحی هم‌تراز شد.
5. قاعده قدیمی evidence ID ترتیبی صریحاً منسوخ و قاعده pointer-based به‌عنوان قاعده یگانه تثبیت شد.
6. Gate B برنامه آزمون به C-01 تا C-55 ارتقا یافت.

**Dry Run اجرا نشده و مجوز اجرای آن از این مرحله استنباط نمی‌شود.**

## 2. تغییرات ثبت‌شده

| فایل | تغییر |
|---|---|
| `schema/ADAPTER_V1_CONTRACT.md` | نسخه 1.2-draft؛ تعریف execution/readiness/acceptance؛ ارجاع به ماتریس expected paths و جدول نسخه‌ها |
| `schema/FIELD_MAPPING_REGISTRY.md` | نسخه 1.1-draft؛ حذف قاعده evidence ID ترتیبی و تثبیت pointer-based ID؛ تصریح قواعد superseded |
| `schema/SECTION_MAPPING_RULES.md` | نسخه 1.1-draft؛ ثبت تعارض‌های P13-EXP، P20-HUM و P20-EXP و تفکیک readiness از execution |
| `schema/MAPPING_MANIFEST_SPEC.md` | نسخه 1.1-draft؛ target_presence شامل not_generated؛ افزودن conversion_readiness و acceptance_status؛ اصلاح QA و completion |
| `schema/ADAPTER_V1_TEST_PLAN.md` | نسخه 1.3-draft؛ اصلاح Gate A/B؛ افزودن C-49 تا C-55؛ پوشش Gate B از C-01 تا C-55 |
| `schema/PILOT_V01_EXPECTED_SOURCE_PATHS_MATRIX.md` | فایل جدید نسخه 1.0.0؛ حضور/غیبت 69 الگوی مسیر در هر چهار پایلوت |

هیچ فایل دیگری در این مرحله تغییر نکرد.

## 3. تصمیم نهایی درباره وضعیت‌های اجرا

### mapping_dry_run

اگر Dry Run آغاز شود و تا انتها Manifest و Conversion QA کامل را تولید کند:
- `execution.status=completed`
- اگر blocker باقی باشد: `conversion_readiness=blocked`
- `acceptance_status=not_assessed`
- `target.document_status=not_generated`
- `target.output_path=null`
- تمام `target_presence=not_generated`
- `target_schema_valid=not_applicable`
- `target_semantic_valid=not_applicable`

اگر پیش‌شرط فنی مانع تکمیل بسته خروجی شود، `execution.status=blocked`. خطای فنی غیرقابل‌بازیابی در اجرای آغازشده `failed` است.

### schema_valid_conversion

وجود هر unresolved با impact=blocking مانع ورود به تبدیل نهایی است. تکمیل فنی Dry Run، readiness یا acceptance ایجاد نمی‌کند و مجوز تبدیل نیست.

## 4. ماتریس expected/missing paths

ماتریس جدید 69 الگوی مشاهده‌شده را به تفکیک چهار پایلوت فهرست می‌کند. مسیرهای حاضر با `present` و مسیرهای غایب با `not_established` مشخص شده‌اند.

نتیجه مهم: سند معتبر/مستقل Pilot v0.1 که required بودن مسیرهای غایب را تعیین کند در شواهد فعلی موجود نیست. بنابراین:
- هیچ مسیر غایبی به‌صورت حدسی required اعلام نشد.
- هیچ `missing_expected_fields` ساختگی تعریف نشد.
- هر غیبت `not_established` باید unresolved از نوع expectation_policy با impact=blocking برای ادعای completeness ایجاد کند.
- ارتقای وضعیت به required/optional/not_applicable فقط با شاهد منبع نسخه‌دار و افزایش نسخه ماتریس مجاز است.

کنترل تطبیق:
- ماتریس مسیرهای مشاهده‌شده: 69 الگو.
- ماتریس expected paths: 69 الگو.
- Rule IDهای متمایز: 30.
- Rule ID تعریف‌نشده: صفر.
- Root pointer خالی `""` با Rule ID ساختاری `GENERIC-STRUCTURAL-001` ثبت شد.

این ماتریس انتظارهای قراردادی را حدس نمی‌زند؛ محدودیت منبع را صریح ثبت می‌کند.

## 5. نسخه‌های هنجاری هم‌تراز‌شده

| سند | نسخه |
|---|---|
| Adapter Contract | 1.2-draft |
| Field Mapping Registry | 1.1-draft |
| Section Mapping Rules | 1.1-draft |
| Mapping Manifest Spec | 1.1-draft |
| Adapter Test Plan | 1.3-draft |
| Observed Path Matrix | 1.0.0 |
| Expected Source Paths Matrix | 1.0.0 |

Manifest آینده باید نسخه و Blob SHA تمام اسناد مورد استفاده را ثبت کند.

## 6. کنترل حفاظت از فایل‌های مرجع

Blob SHA موارد زیر نسبت به خط مبنا بدون تغییر ماند:
- Schema v1: `329b1262097b5f97421adf944630ed184a1e36bf`
- Registry JSON: `019279175482d4f805a37b994b99667dfb7c22ad`
- P13-EXP: `da75368a8c144289d3795fbc896e6bdb07fbe2f3`
- P20-MATH: `2749db357af203fe97f91429ee7d7c754764255a`
- P20-HUM: `27483397da1ad677232dd64781e60b9b2184367b`
- P20-EXP: `f2bd0fedcab33cd187d01d68adaf03a786b607a7`

این مقادیر Git blob SHA هستند، نه SHA-256 بایتی فایل‌ها.

مقایسه GitHub از خط مبنا تا شاخه پس از اصلاحات:
- ahead_by=10
- behind_by=0
- دقیقاً 6 فایل: 5 فایل modified و 1 فایل added.
- فایل‌های تغییرکرده فقط همان اسناد طراحی جدول بخش 2 هستند.

## 7. موانع باقیمانده

1. **Expected path policy:** وضعیت not_established برای مسیرهای غایب هنوز مانع ادعای completeness کامل است؛ باید سند معتبر Pilot v0.1 یا تصمیم رسمی منبع‌محور فراهم شود.
2. **Registry codes:** چهار candidate فعلی همچنان proposed و code=null هستند؛ schema_valid_conversion برای هر چهار پایلوت blocked است.
3. **P13-EXP:** ماهیت flag دهم/یازدهم و دفترچه عمومی اختیاری unresolved است.
4. **P20-HUM:** بخش مستقل «پایه» unresolved است.
5. **P20-EXP:** metadata دهم/یازدهم در برابر قاعده section دوازدهم‌محور همچنان تعارض blocking است.
6. **Confidence چندسطحی:** به یک سطح high/medium تقلیل داده نمی‌شود و blocker باقی می‌ماند.

## 8. کارهای انجام‌نشده

- Adapter نوشته یا اجرا نشد.
- mapping_dry_run و schema_valid_conversion اجرا نشدند.
- JSON مقصد، Manifest اجرایی یا Conversion QA تولید نشد.
- تست‌های C-01 تا C-55 اجرا نشدند؛ فقط به Test Plan اضافه/هم‌تراز شدند.
- Schema، Registry JSON، Validator و چهار JSON پایلوت تغییر نکردند.
- هیچ PDF یا پاسخ‌نامه‌ای پردازش نشد.
- هیچ package نصب نشد.
- هیچ ربات، دیتابیس عملیاتی، VPS یا سروری لمس نشد.

## 9. نتیجه و پیشنهاد مرحله بعد

**S5.5-D: PASS برای هم‌ترازسازی اسناد؛ WITH ACTION ITEMS برای آمادگی عملیاتی.**

پیشنهاد بعدی: **S5.5-E — ممیزی مستقل نهایی اسناد پس از هم‌ترازسازی**؛ بررسی consistency کامل بین قرارداد، Manifest، Test Plan، Rule Registry و هر دو ماتریس، همراه کنترل دقیق expected-path policy. پس از آن می‌توان طرح اجرای Dry Run را جداگانه برای تأیید کاربر ارائه کرد.

این گزارش مجوز پیاده‌سازی Adapter، اجرای Dry Run یا تبدیل نهایی نیست.
