# اجرای Validator آزمایشی Schema v1

این ابزار فقط برای اعتبارسنجی مستقل Schema v1 و Fixtureهای مصنوعی است. چهار JSON پایلوت و فایل‌های اصلی را نمی‌خواند یا تغییر نمی‌دهد.

## پیش‌نیازها

- Python 3.10 یا بالاتر
- `jsonschema>=4.26,<5`
- `pytest>=9,<10`

هیچ dependency یا محیطی به‌صورت خودکار نصب نمی‌شود.

## اجرای کل تست‌ها

از ریشه مخزن:

```bash
python -m pytest research/konkurstudy/tests/schema-v1/test_validator.py -q
```

## اعتبارسنجی یک سند

از ریشه مخزن:

```bash
python research/konkurstudy/tests/schema-v1/validator.py --document research/konkurstudy/tests/schema-v1/valid-minimal.json
```

برای سند دیگر، مسیر آن را به `--document` بدهید. مسیر Schema به‌طور پیش‌فرض به `research/konkurstudy/schema/exam.schema.json` اشاره می‌کند و با `--schema` قابل تعیین است.

## خروجی و کدهای بازگشت

- `valid=true` و exit code صفر: ساختار و قواعد معنایی عبور کرده‌اند.
- `valid=false` و exit code یک: سند نامعتبر است؛ جزئیات خطا در JSON چاپ می‌شود.
- exit code دو: خطای بارگذاری فایل یا خود Schema.

`derived_count_status` فقط بودجه‌بندی اعلام‌شده را ارزیابی می‌کند؛ شمارش واقعی دفترچه را با آن جمع یا جایگزین نمی‌کند. اگر count نامعلوم باشد، نتیجه `incomplete` است.

## محدودیت

این ابزار هنوز Adapter نیست. هیچ‌یک از چهار پایلوت تبدیل نمی‌شود. عبور تست مصنوعی صحت استخراج از PDF واقعی، طبقه‌بندی مبحث یا جفت‌سازی پاسخ‌نامه را اثبات نمی‌کند. CI نیز در این مرحله اضافه نشده است.
