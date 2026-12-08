# مشخصات Mapping Manifest — Adapter v1

وضعیت: مشخصات طراحی هم‌تراز‌شده S5.5-D؛ پیاده‌سازی نشده است.
نسخه: 1.3-draft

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
| target.document_status | enum | not_generated/generated/schema_valid/invalid |
| execution.mode | enum | mapping_dry_run/schema_valid_conversion؛ اجباری و بدون default |
| execution.status | enum | planned/running/completed/blocked/failed |
| execution.started_at | string/null | زمان فقط در صورت ثبت واقعی |
| execution.completed_at | string/null | زمان فقط در صورت ثبت واقعی |
| conversion_readiness | enum | blocked/eligible_for_independent_review؛ در Conversion QA |
| acceptance_status | enum | not_assessed/accepted/rejected/deferred؛ در Conversion QA |

## 3. رکوردهای field_mappings

برای هر مسیر مبدأ، دقیقاً یک رکورد mapping یا یک رکورد در فهرست صریح unmapped لازم است.

| فیلد | نوع | توضیح |
|---|---|---|
| mapping_id | string | شناسه یکتا |
| source_json_pointer | string | JSON Pointer دقیق؛ برای کلید غایب، مسیر مورد انتظار با وضعیت missing |
| source_presence | enum | present/missing |
| source_value | any | مقدار دقیق مبدأ؛ null واقعی نیز ثبت شود |
| target_json_pointer | string/null | مسیر مقصد یا null |
| target_presence | enum | present/null/omitted/not_generated |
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
- category: missing_target/ambiguous_semantics/unapproved_code/section_assignment/evidence_kind/expectation_policy/other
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
  "mapping_registry_version": "1.1-draft",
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
- target_schema_valid: pass/fail/not_applicable
- target_semantic_valid: pass/fail/not_applicable
- conversion_readiness: blocked/eligible_for_independent_review
- acceptance_status: not_assessed/accepted/rejected/deferred
- evidence_references_valid
- section_references_valid
- pilot_specific_assertions

هر تعداد باید از inventory و mappingها محاسبه شود، نه به‌صورت دستی وارد شود.

## 8. توقف و وضعیت نهایی

- وجود unresolved با impact=blocking مانع conversion_readiness=eligible_for_independent_review و مانع acceptance_status=accepted است؛ اما به‌تنهایی execution.status را از completed به blocked تغییر نمی‌دهد.
- execution.status=completed فقط به معنی پایان فنی اجرای mode انتخابی و تولید خروجی‌های الزامی آن mode است.
- execution.status=blocked زمانی است که پیش‌شرط مانع تکمیل اجرای mode شده باشد؛ failed برای خطای فنی غیرقابل‌بازیابی در اجرای آغازشده است.
- پایان Dry Run با unresolvedهای blocking می‌تواند execution.status=completed و conversion_readiness=blocked داشته باشد.
- پذیرش نیازمند بازبینی مستقل Manifest، Conversion QA و خروجی Schema است.
- اگر فایل مبدأ قبل و بعد SHA یکسان نداشته باشد، اجرای تبدیل failed تلقی می‌شود و هیچ خروجی پذیرفته نیست.

## 9. نگهداری

Manifest در کنار خروجی آزمایشی، با همان شناسه conversion_id و بدون نوشتن روی فایل مبدأ نگهداری می‌شود. مسیر دقیق و نام‌گذاری staging باید پیش از پیاده‌سازی در طرح اجرایی S5.3 تصویب شود.


---

## الحاقیه اجرایی S5.5-B — Inventory و فهرست مسیرهای غایب (نسخه 1.1)

این الحاقیه در تعارض با تعریف‌های کلی‌تر بخش‌های قبلی، مرجع شمارش و پوشش است.

### 1. تعریف node و inventory

برای هر سند JSON ورودی، traversal بازگشتی از ریشه انجام می‌شود. هر مقدار JSON موجود دقیقاً یک entry دارد:
- ریشه سند با JSON Pointer برابر رشته خالی `""`.
- هر object و هر array یک node مستقل است.
- تمام مقادیر فرزند object و array نیز node مستقل‌اند.
- scalarها، boolean، number، string و null هرکدام node مستقل‌اند.
- object یا array خالی نیز node مستقل است.
- نام کلیدها طبق RFC 6901 escape می‌شوند: ابتدا `~` به `~0` و سپس `/` به `~1`.
- index آرایه به صورت عدد ده‌دهی بدون صفر پیشرو در pointer ثبت می‌شود.
- ترتیب traversal برای خروجی پایدار: کلیدهای object به ترتیب lexical بر اساس رشته Unicode خام؛ اعضای array به ترتیب index.

یک pointer موجود فقط یک بار در inventory مجاز است. container و فرزندان آن pointerهای متفاوت‌اند و دوباره‌شماری نیستند.

### 2. ساختار source_inventory

هر entry حداقل شامل:
`json_pointer`, `json_type`, `presence=present`, `value`, `mapping_id`.

مقدار null عیناً به عنوان JSON null ذخیره می‌شود. برای فایل‌های این دامنه، payload بزرگ وجود ندارد؛ بنابراین value کامل ثبت می‌شود و hash جایگزین value نیست.

### 3. missing_expected_fields

مسیر مورد انتظار اما غایب، node موجود نیست و نباید در source_inventory وارد شود. در فهرست مستقل `missing_expected_fields` ثبت شود:
`json_pointer`, `presence=missing`, `mapping_id`, `mapping_rule_id`, `reason`.

مسیرهای مورد انتظار فقط از ماتریس پوشش نسخه‌دار چهار پایلوت/قرارداد استخراج می‌شوند؛ Adapter حق ساخت مسیر مورد انتظار از حدس نام فیلد را ندارد. کلید اختیاری که در پایلوتی وجود ندارد، فقط وقتی missing محسوب می‌شود که ماتریس آن را برای همان پایلوت expected اعلام کرده باشد.

### 4. شناسه و شمارش

- `inventory_count` = تعداد entryهای source_inventory.
- `source_field_count` = تعداد nodeهای موجود غیرریشه؛ ریشه در inventory_count هست ولی source_field_count نیست.
- `missing_expected_field_count` = تعداد missing_expected_fields.
- `mapping_count` = تعداد mappingهای مسیرهای موجود به‌علاوه mappingهای missing مورد انتظار.
- باید `mapping_count = inventory_count + missing_expected_field_count` برقرار باشد.
- هر inventory entry و هر missing entry دقیقاً به یک mapping_id یکتا متصل است.
- mapping_idها در یک Manifest یکتا و تکرارناپذیرند.
- هیچ mapping اضافی بدون source inventory یا missing entry مجاز نیست.
- QA شمارش‌ها فقط از این مجموعه‌ها محاسبه می‌شود.

### 5. قواعد Mapping و وضعیت مقصد

هر node موجود باید یک mapping مستقل داشته باشد؛ برای containerها نیز mapping ثبت می‌شود، حتی اگر نقش آن صرفاً ساختاری باشد. `target_presence` فقط یکی از present/null/omitted/not_generated است؛ در mapping_dry_run تمام mappingها باید not_generated باشند. در حالت Dry Run همه targetها `not_generated` هستند و هیچ مقدار مقصدی ادعا نمی‌شود.

### 6. آزمون انطباق

Test Plan باید دست‌کم این موارد را اجرا کند:
- pointer خالی ریشه.
- object/array تو‌در‌تو و خالی.
- کلید دارای `~` و `/`.
- array با ترتیب ثابت.
- null در کنار missing.
- شمارش دقیق رابطه inventory/missing/mappings.
- عدم تولید سند مقصد در Dry Run.


### 7. نگاشت evidenceهای رشته‌ای در syllabus_rows

در چهار پایلوت، `/syllabus_rows/*/source_evidence` یک رشته است و ممکن است هم‌زمان شناسه خطوط و توضیح شاهد را در یک مقدار ترکیب کند. تا زمانی که grammar قطعی و آزموده‌شده‌ای برای تفکیک locator از متن وجود ندارد:
- کل رشته دقیقاً در Manifest حفظ شود.
- به‌عنوان متن شاهد/یادداشت منبع با `text_kind=analyst_summary_or_locator_note` ثبت شود.
- `locator=null` بماند؛ استخراج زیررشته locator با regex یا حدس ممنوع است.
- اگر برای ساخت evidence مقصد از آن استفاده شود، `raw_text` برابر کل رشته مبدأ است و هیچ ادعایی مبنی بر نقل‌قول لفظی مطرح نمی‌شود.
- generated evidence ID از pointer همین node رشته‌ای ساخته شود؛ الگوریتم pointer-based بخش 5 در FIELD_MAPPING_REGISTRY و بردار C-40/C-45 Test Plan اعمال شود.

برای `/exam/source_evidence/*/text` نیز تا زمانی که لفظ‌به‌لفظ بودن شاهد صریحاً اثبات نشده، `text_kind=analyst_summary` است.


---

## الحاقیه هنجاری S5.5-D — وضعیت‌ها، نسخه و expected paths (نسخه 1.1)

### 1. نسخه‌های مرجع و provenance کامل

Manifest باید یک آرایه الزامی با نام `design_provenance` داشته باشد. هر رکورد این آرایه حداقل شامل فیلدهای زیر است:
- `document_id`: شناسه ثابت و یکتای سند در این قرارداد.
- `path`: مسیر دقیق فایل در مخزن.
- `version`: نسخه اعلام‌شده در سربرگ سند یا نسخه محتوایی صریح فایل.
- `git_blob_sha`: Git Blob SHA چهل‌رقمی lowercase که از همان commit/branch مبنای اجرا دریافت شده است.
- `role`: یکی از `design_contract`, `mapping_registry`, `section_rules`, `manifest_spec`, `test_plan`, `observed_matrix`, `expected_matrix`, `target_schema`, `entity_registry_contract`, `entity_registry_data`.

برای هر اجرا باید دقیقاً یک رکورد برای هر یک از اسناد زیر وجود داشته باشد؛ شناسه‌ها یکتا باشند و هیچ رکوردی با path یا version خالی پذیرفته نیست:

| document_id | path | version مبنا |
|---|---|---|
| `adapter_contract` | `research/konkurstudy/schema/ADAPTER_V1_CONTRACT.md` | `1.3-draft` |
| `field_mapping_registry` | `research/konkurstudy/schema/FIELD_MAPPING_REGISTRY.md` | `1.1-draft` |
| `section_mapping_rules` | `research/konkurstudy/schema/SECTION_MAPPING_RULES.md` | `1.1-draft` |
| `mapping_manifest_spec` | `research/konkurstudy/schema/MAPPING_MANIFEST_SPEC.md` | `1.3-draft` |
| `adapter_test_plan` | `research/konkurstudy/schema/ADAPTER_V1_TEST_PLAN.md` | `1.5-draft` |
| `observed_path_matrix` | `research/konkurstudy/schema/PILOT_V01_FIELD_COVERAGE_MATRIX.md` | `1.0.0` |
| `expected_source_paths_matrix` | `research/konkurstudy/schema/PILOT_V01_EXPECTED_SOURCE_PATHS_MATRIX.md` | `1.0.1` |
| `target_schema` | `research/konkurstudy/schema/exam.schema.json` | مقدار `schema_version` داخل Schema؛ همراه `$id` |
| `entity_registry_contract` | `research/konkurstudy/registry/ENTITY_CODE_REGISTRY_V1_CONTRACT.md` | `1.0.0` |
| `entity_registry_data` | `research/konkurstudy/registry/entity-code-registry.v1.json` | مقدار `registry_version` داخل JSON |

برای `target_schema` علاوه بر فیلدهای عمومی، `schema_id` نیز الزامی است. برای `entity_registry_data` مقدار `registry_version` باید از خود فایل خوانده شود، نه از حافظه یا مقدار hard-code شده.

نسخه Adapter نیز در `adapter.version` ثبت می‌شود. پس از ایجاد پیاده‌سازی، `adapter.source_path` و `adapter.source_git_blob_sha` باید به سربرگ Manifest افزوده شوند تا کد دقیق اجراشده قابل ردیابی باشد. پیش از وجود فایل پیاده‌سازی، اجرای واقعی Adapter مجاز نیست.

Git Blob SHA با SHA-256 بایتی فایل مبدأ یا فایل خروجی یکسان فرض نمی‌شود؛ هر دو نوع hash، در صورت نیاز، با نام فیلد مستقل ثبت شوند. Test Report باید همین مجموعه provenance را با Manifest تطبیق دهد.

این فهرست baseline اسناد S5.5-F است و هر تغییر سند، Schema یا Registry مستلزم به‌روزرسانی version و Git Blob SHA در اجرای بعدی است.

### 2. source inventory و missing expected

- مسیرهای حاضر فقط در source_inventory ثبت می‌شوند؛ هر JSON Pointer موجود دقیقاً یک node و یک mapping مستقل دارد.
- مسیر غایب فقط وقتی در `missing_expected_fields` ثبت می‌شود که ماتریس `PILOT_V01_EXPECTED_SOURCE_PATHS_MATRIX.md` برای همان pilot_id و pointer وضعیت `required` داشته باشد.
- `optional` یا `not_applicable` غایب، missing محسوب نمی‌شود.
- `not_established` یعنی شواهد کافی برای required/optional/not_applicable وجود ندارد؛ در این وضعیت missing تولید نمی‌شود و unresolved از نوع expectation_policy با impact=blocking برای completeness ادعایی ثبت می‌شود.
- مقدار null در مسیر حاضر همچنان inventory present است و missing نیست.

### 3. مدل نهایی statusها

در سربرگ Manifest:
- `execution.status`: planned/running/completed/blocked/failed.
- `conversion_readiness`: blocked/eligible_for_independent_review.
- `acceptance_status`: not_assessed/accepted/rejected/deferred.

در Conversion QA:
- `target_schema_valid` و `target_semantic_valid`: pass/fail/not_applicable.
- برای mapping_dry_run هر دو باید `not_applicable` باشند.
- برای schema_valid_conversion فقط پس از اجرای واقعی validator مقدار pass یا fail مجاز است.
- در پایان mapping_dry_run مقدار `acceptance_status=not_assessed` است.

### 4. target_presence

enum نهایی `target_presence` برابر `present/null/omitted/not_generated` است. در mapping_dry_run تمام mappingها `not_generated` هستند؛ target_value و target_json_pointer باید مطابق این وضعیت null/خالی بمانند و نباید وانمود شود که مقصدی ساخته شده است.

### 5. کنترل نهایی completion

Dry Run فقط وقتی execution.status=completed می‌گیرد که Manifest و Conversion QA کامل تولید شده باشند، source hash قبل/بعد کنترل شده باشد و همه assertions فنی mode اجرا شده باشند. وجود blocker در محتوا readiness را blocked می‌کند، نه اینکه نتیجه اجرای فنی را بازنویسی کند.


---

## الحاقیه هنجاری S5.6-C — دسته‌بندی expectation policy و قرارداد unresolved (نسخه 1.3)

این الحاقیه در هر تعارض بر متن قدیمی‌تر همین سند تقدم دارد.

### 1. دسته‌بندی مجاز unresolved

enum نهایی `unresolved_items[].category`:

- `missing_target`
- `ambiguous_semantics`
- `unapproved_code`
- `section_assignment`
- `evidence_kind`
- `expectation_policy`
- `other`

مقدار `expectation_policy` برای وضعیتی الزامی است که ماتریس Expected Source Paths برای یک مسیر غایب، `not_established` اعلام می‌کند. در این وضعیت:
- مسیر غایب به `missing_expected_fields` تبدیل نمی‌شود.
- `source_json_pointer` همان pointer مورد بررسی است.
- `exact_source_value` وجود ندارد و نباید ساخته شود؛ فیلد در صورت استفاده باید صریحاً null باشد.
- `impact=blocking` برای هر ادعای completeness الزامی است.
- `question` باید تعیین کند چه سند معتبر یا تصمیم منبع‌محوری برای تعیین required/optional/not_applicable لازم است.
- `evidence_ids` فقط شواهد واقعی مرتبط را فهرست می‌کند؛ آرایه خالی در نبود شاهد مجاز است.
- `resolution_status=open` تا زمان وجود مرجع معتبر باقی می‌ماند.
- `resolution_reference` تا زمان حل، null است.

هیچ دسته unresolved دیگری نباید برای پوشاندن نبود سیاست expectation استفاده شود. مقدار category خارج از enum فوق، خطای ساختاری Manifest است.

### 2. تمایز unresolved از missing mapping

- `missing_expected_fields` فقط برای مسیر غایب با expectation status برابر `required` ساخته می‌شود.
- `expectation_policy` unresolved برای مسیر غایب با status برابر `not_established` ساخته می‌شود و به‌هیچ‌وجه missing mapping تولید نمی‌کند.
- مسیر غایب با status برابر `optional` یا `not_applicable` نه missing mapping می‌سازد و نه expectation_policy unresolved.
- مسیر موجود با مقدار null همچنان source_inventory با `presence=present` است و missing محسوب نمی‌شود.

### 3. نسخه و provenance

نسخه جاری این سند `1.3-draft` است. رکورد self-provenance در `design_provenance` باید همین نسخه و Git Blob SHA واقعی همین فایل را از commit مبنای همان اجرا ثبت کند. نسخه‌های Contract و Test Plan در جدول provenance باید به‌ترتیب `1.3-draft` و `1.5-draft` باشند.


### 4. وضعیت‌های مستقل اعتبار Manifest و نگاشت در Conversion QA

برای جلوگیری از اشتباه گرفتن اعتبار Manifest با اعتبار JSON مقصد، Conversion QA باید فیلدهای مستقل زیر را داشته باشد:

- `manifest_structural_valid`: نتیجه بررسی ساختار Conversion QA و Mapping Manifest بر اساس قرارداد نسخه‌دار؛ مقدار `pass` یا `fail`.
- `source_mapping_semantic_valid`: نتیجه Semantic QA روی داده مبدأ، قواعد نگاشت، پوشش Inventory، وضعیت expected paths و unresolvedها؛ مقدار `pass` یا `fail`. وجود blocker محتوایی لزوماً خطای معنایی نیست، مشروط بر اینکه بدون حدس و با impact درست ثبت شده باشد.
- `manifest_reference_integrity_valid`: نتیجه کنترل ارجاعات mapping_id، evidence_id، section_id، Rule ID و provenance؛ مقدار `pass` یا `fail`.
- `target_schema_valid`: فقط `pass/fail/not_applicable`.
- `target_semantic_valid`: فقط `pass/fail/not_applicable`.

در `mapping_dry_run` سه فیلد اول واقعاً آزموده می‌شوند و باید pass/fail واقعی داشته باشند؛ دو فیلد target دقیقاً `not_applicable` هستند. در `schema_valid_conversion` نیز سه کنترل Manifest/مبدأ اجرا می‌شوند و دو کنترل target فقط پس از تولید مقصد و اجرای واقعی validator مقدار pass/fail می‌گیرند.

فقدان هرکدام از این فیلدها در Conversion QA خطای ساختاری است. نام این فیلدها در Test Report و Test Plan باید دقیقاً یکسان باشد.

### 5. تقدم مسیر staging

هر عبارت قدیمی این سند که تعیین مسیر staging را به S5.3 موکول می‌کند، با مسیر یکتای مصوب در الحاقیه S5.6-C قرارداد Adapter جایگزین شده است:
`%TEMP%\\chapalma-adapter-v1-staging\\<exam_id>\\<conversion_id>\\`.
