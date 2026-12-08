# کاتالوگ Fixtureهای مصنوعی برای تست Schema v1

وضعیت: طراحی تست؛ هنوز هیچ تستی اجرا نشده است.  
محدوده: داده‌های مصنوعی؛ هیچ Fixture این سند نماینده آزمون واقعی نیست.

## 1. Fixture پایه

فایل `valid-minimal.json` یک سند مصنوعی حداقلی و از نظر ساختار مورد انتظار معتبر است. این Fixture برای ساخت نسخه‌های تغییریافته در تست‌ها استفاده می‌شود. هیچ داده‌ای از چهار پایلوت در آن کپی نشده است.

## 2. ماتریس تست‌ها

| شناسه | Fixture/تغییر نسبت به پایه | لایه | انتظار |
|---|---|---|---|
| T01 | بدون تغییر: valid-minimal | JSON Schema | PASS |
| T02 | حذف `exam.exam_id` | JSON Schema | FAIL |
| T03 | قرار دادن `announced_question_count=-1` | JSON Schema | FAIL |
| T04 | قرار دادن `page_ranges[0].start=0` | JSON Schema | FAIL |
| T05 | قرار دادن `exam.grade="دوازدهم"` | JSON Schema | FAIL |
| T06 | قرار دادن `confidence="زیاد"` | JSON Schema | FAIL |
| T07 | قرار دادن count ردیف و section برابر null | JSON Schema + QA | پذیرش؛ null صفر نیست |
| T08 | قرار دادن `exam_date_iso=null` | JSON Schema | PASS |
| T09 | قرار دادن `extraction_method=null` | JSON Schema | PASS |
| T10 | قرار دادن `observed_at=null` | JSON Schema | PASS |
| T11 | حفظ participation=optional و selection_rule=all | JSON Schema | PASS |
| T12 | grades=[10,11] و selection_rule=one_or_both | JSON Schema | PASS |
| T13 | افزودن فیلد تعریف‌نشده در ریشه | JSON Schema | FAIL |
| T14 | URI نامعتبر یا date/date-time نامعتبر با FormatChecker روشن | JSON Schema | FAIL |
| T15 | section_id ردیف به شناسه ناموجود تغییر کند | Semantic validator | FAIL ارجاعی |
| T16 | evidence_ids به شناسه شاهد ناموجود تغییر کند | Semantic validator | FAIL ارجاعی |
| T17 | تکرار section_id یا evidence_id در مجموعه مربوط | Semantic validator | FAIL یکتایی |
| T18 | page range با start=9 و end=2 | Semantic validator | FAIL معنایی؛ ساختار پایه ممکن است بپذیرد |
| T19 | section count=2 ولی مجموع row count=1 | QA rule | پذیرش ساختاری + mismatch |
| T20 | یکی از countهای لازم null باشد | QA rule | پذیرش ساختاری + incomplete |
| T21 | actual distribution دارای count مستقل و متفاوت از syllabus باشد | Separation/QA | هر دو حفظ؛ جایگزینی ممنوع |
| T22 | actual distribution بدون evidence معتبر یا بدون مشخصات فایل | Semantic validator | FAIL معنایی |

## 3. نکات دقیق برای جلوگیری از تست نادرست

- T04 و T18 دو سناریوی متفاوت‌اند: T04 نقض minimum در خود JSON Schema است؛ T18 بازه مثبت اما وارونه است و باید در Semantic QA رد شود.
- T14 فقط وقتی انتظار FAIL دارد که FormatChecker واقعاً به validator متصل شده باشد. JSON Schema به‌تنهایی الزاماً format را assert نمی‌کند.
- T19 و T20 نباید به خطای ساختاری تبدیل شوند؛ این‌ها وضعیت‌های QA هستند.
- T21 باید ثابت کند که بودجه‌بندی اعلامی و توزیع واقعی دو مجموعه مستقل‌اند.
- T22 باید با validator تکمیلی اجرا شود؛ Schema ساختاری فعلی وجود رابطه واقعی و معتبر را به‌تنهایی اثبات نمی‌کند.
- هر تست باید یک تغییر مستقل نسبت به Fixture پایه داشته باشد تا علت شکست مشخص باشد.

## 4. خروجی مورد انتظار Runner در آینده

برای هر تست:
- شناسه تست
- شناسه Fixture و hash آن
- لایه اجرا: schema / format / semantic / QA / preservation
- انتظار
- نتیجه واقعی
- پیام خطا یا issue
- PASS/FAIL
- نسخه Python، jsonschema، pytest و Schema
- زمان اجرا

## 5. وضعیت اجرا

تمام ۲۲ مورد در این مرحله فقط طراحی شده‌اند. هیچ‌کدام PASS اعلام نمی‌شوند تا Runner واقعی اجرا و گزارش آن در شاخه پژوهشی ثبت شود.
