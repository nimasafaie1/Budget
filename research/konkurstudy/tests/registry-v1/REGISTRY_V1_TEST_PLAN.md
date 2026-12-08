# برنامه آزمون اجرایی رجیستری هویت — v1

وضعیت: برنامه اجرایی S5.4-C
نسخه: 1.0.0
تست‌ها: `test_registry.py`
Validator: `registry_validator.py`
Fixture: `entity-code-registry.v1.json`

## 1. هدف و مرز

آزمون‌ها صحت کنترل ساختاری/معنایی و Resolver exact را روی داده‌های کنترل‌شده می‌سنجند. هیچ تستی تصویب واقعی نام یا code، صحت استخراج PDF یا آمادگی Adapter را اثبات نمی‌کند.

## 2. محیط و اجرای آزمون

- Python 3.11 یا جدیدتر
- فقط Standard Library؛ بدون نصب dependency
- از ریشه مخزن:

```powershell
python -m unittest discover -s research/konkurstudy/tests/registry-v1 -p "test_*.py" -v
python research/konkurstudy/registry/registry_validator.py research/konkurstudy/registry/entity-code-registry.v1.json
```

## 3. ماتریس تست

| ID | سناریو | انتظار |
|---|---|---|
| R01 | fixture proposed با code=null | PASS |
| R02 | schema version پشتیبانی‌نشده | FAIL |
| R03 | کلید ناشناخته ریشه | FAIL |
| R04 | entity_type نامعتبر | FAIL |
| R05 | status نامعتبر | FAIL |
| R06 | entity_id تکراری | FAIL |
| R07 | code تکراری | FAIL |
| R08 | پیشوند code ناسازگار با نوع موجودیت | FAIL |
| R09 | proposed با code=null | PASS |
| R10 | proposed با code غیرnull | FAIL |
| R11 | approved بدون code | FAIL |
| R12 | approved معتبر با metadata | PASS |
| R13 | deprecated برای ورودی جدید | BLOCK |
| R14 | استفاده مجدد از code deprecated | FAIL |
| R15 | پیشوند نادرست | FAIL |
| R16 | کاراکتر غیرمجاز code | FAIL |
| R17 | canonical exact | resolve |
| R18 | alias exact با evidence | resolve |
| R19 | alias بدون evidence | FAIL |
| R20 | collision alias/canonical بین entityها | FAIL |
| R21 | غلط تایپی/fuzzy | no match و BLOCK |
| R22 | NFC و trim ابتدا/انتها | resolve |
| R23 | collision پس از normalization | FAIL |
| R24 | نام subject به‌عنوان field | no match و BLOCK |
| R25 | entity_type اشتباه | BLOCK |
| R26 | فیلدهای لازم برای Manifest در خروجی resolve | موجود |
| R27 | resolve ناموفق و حفظ source_value خام | BLOCK و حفظ مقدار |
| R28 | تکرار resolve با ورودی/نسخه یکسان | خروجی یکسان |
| R29 | تغییر registry_version | نسخه جدید در نتیجه |
| R30 | change log با entity ناموجود | FAIL |

تست‌های تکمیلی:
- تمام نامزدهای فعلی با status=proposed باید entity_not_approved بدهند.
- aliasهای مشابه اما خارج از normalization مصوب نباید resolve شوند.
- ورودی خالی و normalization policy ناشناخته باید blocking باشند.

## 4. آزمون داده واقعی رجیستری

fixture اولیه باید دقیقاً چهار entity داشته باشد:
- institution: قلم‌چی
- field: تجربی
- field: ریاضی
- field: انسانی

هر چهار مورد proposed، code=null و دارای evidence با JSON Pointer به pilot JSON هستند. نبود نمونه ماز و خیلی‌سبز دلیل ساخت entity نیست. Alias خالی است؛ هیچ نام جایگزین حدس زده نمی‌شود.

## 5. Stop conditions

در هر یک از شرایط زیر پذیرش متوقف می‌شود:
- code برای رکورد proposed
- code تکراری یا پیشوند نامتناسب
- canonical/alias collision پس از normalization
- alias بدون evidence
- وضعیت approved بدون code یا approval metadata
- deprecated entity در resolve ورودی جدید
- resolver نتیجه چندگانه یا نوع اشتباه بدهد
- source_value خام در نتیجه ناموفق حفظ نشود
- تست‌ها روی نسخه Python تعیین‌شده اجرا نشوند.

## 6. معیار پذیرش

- تمام تست‌های unittest موفق.
- CLI Validator روی fixture خروجی VALID و exit code صفر بدهد.
- هر چهار candidate فعلی همچنان blocked و code=null بمانند.
- working tree/branch فقط شامل فایل‌های مجاز S5.4-C باشد.
- SHA چهار pilot JSON پیش و پس از مرحله برابر باشد.
- Schema v1 و Validator/Adapter قبلی بدون تغییر باقی بمانند.

## 7. محدودیت

این تست‌ها unit-level هستند. اجرای آن‌ها جایگزین بازبینی منبع رسمی، تصمیم انسانی برای canonical name و code، تست integration با Adapter یا آزمون PDF واقعی نیست.
