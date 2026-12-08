# قرارداد اجرایی رجیستری هویت مؤسسه و رشته — v1

وضعیت: قرارداد اجرایی S5.4-C؛ داده‌های موجود صرفاً نامزد و تأییدنشده‌اند.
نسخه قرارداد: 1.0.0
فایل داده: `research/konkurstudy/registry/entity-code-registry.v1.json`
Validator: `research/konkurstudy/registry/registry_validator.py`
دامنه: فقط `institution` و `field`.

## 1. تقدم و تصمیم‌های مصوب این نسخه

این قرارداد، تصمیم‌های تأییدشده کاربر را برای پیاده‌سازی نسخه ۱ تثبیت می‌کند:

- کد مؤسسه با پیشوند `INST_` و کد رشته با پیشوند `FIELD_` آغاز می‌شود.
- کدها در کل رجیستری یکتا هستند، نه صرفاً درون یک نوع.
- نام مقصد در صورت resolve موفق، canonical name مصوب است.
- مقدار خام مبدأ در Manifest جداگانه و بدون تغییر حفظ می‌شود.
- تطبیق فقط exact پس از normalization نسخه‌دار NFC و trim ابتدا/انتهاست؛ fuzzy matching ممنوع است.
- کد deprecated هرگز برای موجودیت دیگری بازیافت نمی‌شود.
- نام و کد واقعی تا زمان تصویب انسانی، proposed و code=null باقی می‌ماند.

این قرارداد بر بخش «تصمیم‌های باز» سند طراحی S5.4-B در موارد فوق تقدم دارد. سند طراحی حفظ می‌شود تا تاریخچه تصمیم‌ها قابل ردیابی باشد.

## 2. مدل ریشه رجیستری

ریشه دقیقاً شامل این کلیدهاست:

- `registry_schema_version`: در این نسخه `1.0`.
- `registry_version`: نسخه محتوایی رجیستری، فعلاً `1.0.0`.
- `normalization_policy`: فعلاً `NFC_TRIM_V1`.
- `code_policy`: سیاست یکتایی و پیشوندها.
- `entities`: رکوردهای موجودیت.
- `change_log`: آرایه تغییرات مصوب؛ در fixture اولیه خالی است.

کلید ناشناخته در ریشه و رکوردهای entity رد می‌شود تا تغییر مدل بدون ارتقای نسخه پنهان نماند.

## 3. رکورد entity

فیلدهای الزامی:

`entity_id`, `entity_type`, `code`, `canonical_name_fa`, `status`, `aliases`, `evidence`, `confidence`, `created_in_version`, `approved_by`, `approved_at`, `deprecated_at`, `replacement_entity_id`, `notes`.

قواعد:

1. `entity_id` در کل رجیستری یکتا و مستقل از code است.
2. `entity_type` فقط `institution` یا `field` است.
3. `status` فقط `proposed`, `approved`, `deprecated` است.
4. proposed الزاماً `code=null` و `approved_by=null` و `approved_at=null` دارد.
5. approved الزاماً code غیرخالی، پیشوند درست، `approved_by` غیرخالی و `approved_at` با قالب تاریخ ISO دارد.
6. deprecated برای resolve داده جدید ممنوع است؛ رکورد و code تاریخی حذف یا بازیافت نمی‌شوند.
7. code با الگوی `^(INST|FIELD)_[A-Z0-9_]+$` و پیشوند متناسب با entity_type بررسی می‌شود.
8. تمام codeهای غیرnull، از جمله codeهای deprecated، باید در کل فایل یکتا باشند.
9. canonical name باید غیرخالی باشد.
10. هر canonical و alias باید به evidence قابل بازگشت متصل باشد.
11. `confidence` یکی از high/medium/low/unknown است.
12. فیلدهای تاریخ و replacement در وضعیت‌های ناسازگار رد می‌شوند.

## 4. Evidence و alias

هر evidence شامل `evidence_id`, `source_type`, `source_ref`, `locator`, `observed_value`, `observed_at`, `confidence`, `supports` است.

- `evidence_id` در کل رجیستری یکتا است.
- `supports` فقط `canonical_name` یا `alias` است.
- برای هر canonical حداقل یک evidence با supports=canonical_name لازم است.
- alias یک object با `value` و `evidence_ids` است؛ در این نسخه فقط alias دارای evidence پذیرفته می‌شود.
- alias یا canonical پس از normalization نباید بین دو entity برخورد داشته باشد.
- normalization فقط Unicode NFC و trim ابتدا/انتهاست. یکسان‌سازی ي/ی، ك/ک، نیم‌فاصله، علائم و فاصله داخلی انجام نمی‌شود.
- داده خام منبع هرگز بازنویسی نمی‌شود.

## 5. قرارداد Resolver

تابع resolve ورودی‌های `registry`, `entity_type`, `source_value` را می‌گیرد.

نتیجه موفق شامل این فیلدهاست:

- `status=resolved`
- `entity_id`
- `entity_type`
- `code`
- `canonical_name_fa`
- `registry_version`
- `matched_by` برابر canonical یا alias
- `source_value` عین مقدار ورودی

نتیجه ناموفق باید blocking باشد و source_value را حفظ کند. کدهای وضعیت:

- `unknown_entity`: هیچ canonical/alias منطبق نیست.
- `entity_not_approved`: فقط رکورد proposed منطبق است.
- `deprecated_entity`: رکورد deprecated منطبق است.
- `entity_type_mismatch`: عبارت دقیق در نوع دیگری از موجودیت وجود دارد.
- `ambiguous_entity`: بیش از یک موجودیت واجد شرایط منطبق است.

Resolver فقط canonical یا alias exact را پس از NFC_TRIM_V1 بررسی می‌کند. هیچ فاصله داخلی، حروف عربی/فارسی یا غلط تایپی را اصلاح نمی‌کند.

## 6. Change log و نسخه‌بندی

- تغییر شکل داده: افزایش `registry_schema_version`.
- تغییر محتوای موجودیت‌ها یا aliasها: افزایش `registry_version`.
- تغییر هر code تصویب‌شده ممنوع است.
- حذف فیزیکی موجودیت approved ممنوع؛ برای توقف استفاده، deprecated شود.
- code منسوخ قابل تخصیص مجدد نیست.
- هر تغییر باید change log با شناسه، نسخه، تاریخ، عامل تصویب، دلیل و entityهای مرتبط داشته باشد.
- تغییرات آینده فقط با تأیید صریح و commit مستقل انجام می‌شوند.

## 7. مرزهای ایمنی داده و وضعیت fixture

رجیستری اولیه شامل چهار نامزد مستندشده از چهار JSON پایلوت است: یک مؤسسه و سه رشته. همه رکوردها proposed و code=null هستند. evidence به JSONهای پایلوت و JSON Pointer دقیق ارجاع می‌دهد؛ این evidence به‌تنهایی تصویب رسمی نام یا کد نیست.

در این نسخه:
- برای ماز و خیلی‌سبز موجودیت ساختگی ساخته نشده، چون در چهار پایلوت نمونه‌ای ندارند.
- هیچ alias حدس زده نشده.
- هیچ subject به‌عنوان field ثبت نشده.
- هیچ code واقعی یا رزروشده تخصیص داده نشده.
- هیچ پایلوت، Schema v1، Adapter یا PDF تغییر نمی‌کند.

## 8. اجرای Validator و معیار پذیرش

از Python 3.11+ و Standard Library استفاده می‌شود؛ وابستگی ثالث لازم نیست.

از ریشه مخزن:

```powershell
python -m unittest discover -s research/konkurstudy/tests/registry-v1 -p "test_*.py" -v
python research/konkurstudy/registry/registry_validator.py research/konkurstudy/registry/entity-code-registry.v1.json
```

معیار پذیرش:
- همه تست‌های واحد PASS.
- رجیستری fixture از کنترل‌های ساختاری و معنایی عبور کند.
- تمام چهار نامزد فعلی به دلیل proposed بودن resolve نشوند.
- هیچ code در fixture تخصیص داده نشده باشد.
- تست‌های منفی code/alias/status/collision/normalization را رد یا block کنند.
- فایل‌های منبع پایلوت فقط خوانده شوند و SHA آن‌ها تغییر نکند.

PASS این مرحله فقط صحت قرارداد و رفتار Validator روی fixtureها را نشان می‌دهد؛ تصویب موجودیت‌ها، صحت استخراج PDF واقعی یا آماده‌بودن Adapter را اثبات نمی‌کند.

## 9. محدودیت‌های صریح

این پیاده‌سازی یک Validator مستقل Python است و در این مرحله JSON Schema جداگانه برای رجیستری تولید نمی‌کند. کنترل‌های ساختاری و معنایی در Validator انجام می‌شوند. اتصال به Adapter، تبدیل پایلوت‌ها، تصویب نام‌ها، تولید کد و پردازش PDF خارج از دامنه S5.4-C است.
