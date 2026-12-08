# مشخصات Mapping Manifest — Adapter v1

وضعیت: طراحی S5.2؛ این سند مشخصات خروجی است، نه پیاده‌سازی.
نسخه: 1.0-draft

## 1. هدف

Mapping Manifest دفتر ثبت کامل تبدیل یک فایل Pilot v0.1 به Schema v1 است. سند v1 به‌تنهایی تاریخچه تبدیل و فیلدهای خارج از مدل مقصد را نگه نمی‌دارد؛ Manifest این شکاف را جبران می‌کند.

Manifest باید برای هر ورودی مستقل تولید شود و همراه خروجی v1 و Conversion QA در staging نگهداری شود.

## 2. سربرگ Manifest

حداقل فیلدهای سطح بالا:

| فیلد | نوع | الزام |
|---|---|---|
| manifest_version | string | ثابت برابر نسخه این قرارداد |
| conversion_id | string | شناسه یکتا برای یک اجرای تبدیل |
| source_file.path | string | مسیر دقیق فایل مبدأ در مخزن |
| source_file.sha256_before | string | SHA-256 فایل قبل از تبدیل |
| source_file.sha256_after | string | SHA-256 پس از تبدیل/کنترل؛ باید برابر before باشد |
| source_file.schema_version | string | نسخه واقعی مبدأ |
| adapter.version | string | نسخه دقیق Adapter |
| target.schema_id | string | شناسه Schema مقصد |
| target.schema_version | string | نسخه مقصد |
| target.output_path | string/null | مسیر staging یا null پیش از تولید |
| execution.status | enum | planned/running/completed/blocked/failed |
| execution.started_at | string/null | زمان فقط در صورت ثبت واقعی |
| execution.completed_at | string/null | زمان فقط در صورت ثبت واقعی |

## 3. رکوردهای field_mappings

برای هر مسیر مبدأ، دقیقاً یک رکورد mapping یا یک رکورد در فهرست صریح unmapped لازم است.

| فیلد | نوع | توضیح |
|---|---|---|
| mapping_id | string | شناسه یکتا |
| source_json_pointer | string | JSON Pointer دقیق؛ برای کلید غایب، مسیر مورد انتظار با وضعیت missing |
| source_presence | enum | present/missing |
| source_value | any | مقدار دقیق مبدأ؛ null واقعی نیز ثبت شود |
| target_json_pointer | string/null | مسیر مقصد یا null |
| target_presence | enum | present/null/omitted |
| target_value | any | مقدار واقعی مقصد؛ در صورت نبود مقصد null همراه target_presence |
| mapping_rule_id | string | شناسه قاعده از رجیستری نگاشت |
| mapping_registry_version | string | نسخه رجیستری |
| mapping_status | enum | copied/normalized/mapped/unmapped/ambiguous/not_applicable |
| reason | string | دلیل تصمیم؛ برای unmapped/ambiguous اجباری |
| evidence_ids | array[string] | شناسه شواهد مرتبط؛ ممکن است خالی باشد اگر شاهدی وجود ندارد |

### نکات source_value

- مقدار باید نوع JSON خود را حفظ کند: string، number، boolean، array، object یا null.
- نبودن کلید با `source_presence=missing` نمایش داده می‌شود؛ آن را به null تبدیل نکن.
- برای object/array، کل مقدار و مسیر دقیق ثبت شود؛ در صورت نیاز رکوردهای فرزند نیز ثبت شوند تا حسابرسی فیلدمحور ممکن باشد.
- Manifest نباید اطلاعات حساس یا خارج از فایل مبدأ را به‌عنوان source_value وارد کند.

## 4. فهرست‌های تکمیلی

### source_inventory
فهرست تمام JSON Pointerهای ورودی، شامل:
- مسیر
- نوع JSON
- وجود/عدم وجود
- مقدار یا hash مقدار برای payloadهای بزرگ
- mapping_id متناظر

هر فیلد مبدأ باید دقیقاً یک‌بار در inventory پوشش داده شود.

### unresolved_items
موارد نیازمند تصمیم انسانی:
- item_id
- source_json_pointer
- category: missing_target/ambiguous_semantics/unapproved_code/section_assignment/evidence_kind/other
- exact_source_value
- impact: blocking/warning
- question
- evidence_ids
- resolution_status: open/resolved/deferred
- resolution_reference

### generated_identifiers
تمام شناسه‌های تولیدی Adapter، مانند evidence_id یا section_id:
- generated_id
- entity_type
- deterministic_input
- generation_rule
- collision_check

شناسه تولیدی نباید به‌گونه‌ای ساخته شود که با اجرای مجدد برای ورودی یکسان تغییر کند.

## 5. پوشش کامل (Completeness)

Manifest معتبر باید این کنترل‌ها را پاس کند:

1. هر کلید و مقدار موجود در مبدأ در source_inventory دیده شود.
2. هر inventory item دقیقاً به یک mapping_id متصل باشد.
3. هر فیلد مقصد تولیدشده به mapping_id یا rule_id قابل ردیابی باشد.
4. هر unmapped یا ambiguous دلیل و impact داشته باشد.
5. هر کلید غایب اما مورد انتظار، با source_presence=missing ثبت شود؛ null جعل نشود.
6. مجموع mappingها، inventory و unresolved_items با یکدیگر تناقض نداشته باشند.
7. هیچ داده مبدأ به‌صورت خام در خروجی مقصد کپی نشود مگر قاعده آن صریحاً copied باشد.

## 6. نمونه مفهومی یک mapping

این نمونه فقط توضیح قرارداد است و داده واقعی پایلوت محسوب نمی‌شود:

```json
{
  "mapping_id": "map-example-001",
  "source_json_pointer": "/exam/exam_date_iso",
  "source_presence": "present",
  "source_value": null,
  "target_json_pointer": "/exam/exam_date_iso",
  "target_presence": "null",
  "target_value": null,
  "mapping_rule_id": "EXAM-DATE-ISO-001",
  "mapping_registry_version": "1.0-draft",
  "mapping_status": "copied",
  "reason": "مقدار null مبدأ عیناً حفظ شد؛ تاریخ ISO استنتاج نشد.",
  "evidence_ids": []
}
```

## 7. ارتباط با Conversion QA

Conversion QA باید حداقل این خلاصه‌ها را از Manifest استخراج کند:
- source_field_count
- mapped_field_count
- copied_field_count
- normalized_field_count
- unmapped_field_count
- ambiguous_field_count
- missing_expected_field_count
- blocking_unresolved_count
- warning_count
- source_hash_preserved
- target_schema_valid
- target_semantic_valid
- evidence_references_valid
- section_references_valid
- pilot_specific_assertions

هر تعداد باید از inventory و mappingها محاسبه شود، نه به‌صورت دستی وارد شود.

## 8. توقف و وضعیت نهایی

- وجود هر unresolved با impact=blocking مانع اعلام completed/accepted است.
- وضعیت completed فقط به معنی پایان اجرای فنی است؛ به معنی پذیرش داده نیست.
- پذیرش نیازمند بازبینی مستقل Manifest، Conversion QA و خروجی Schema است.
- اگر فایل مبدأ قبل و بعد SHA یکسان نداشته باشد، اجرای تبدیل failed تلقی می‌شود و هیچ خروجی پذیرفته نیست.

## 9. نگهداری

Manifest در کنار خروجی آزمایشی، با همان شناسه conversion_id و بدون نوشتن روی فایل مبدأ نگهداری می‌شود. مسیر دقیق و نام‌گذاری staging باید پیش از پیاده‌سازی در طرح اجرایی S5.3 تصویب شود.
