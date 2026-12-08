# گزارش S5.6-C — اصلاح قراردادهای اجرایی و ممیزی آمادگی Mapping Dry Run

وضعیت: PASS برای اصلاح اسناد و ممیزی پس از اصلاح؛ اجرای Adapter و Dry Run انجام نشده است.
شاخه: `research/konkurstudy-1405-1406`
مبنای ممیزی: HEAD پیش از اصلاحات `30f0dd8bdeca4ce708edf067e17fabc45fa929a5`
HEAD پس از اصلاحات اسنادی: `0fd5f295bcf1522c31c873b5e0c89416939b1be4`

## 1. دامنه مجوز و محدودیت‌ها

S5.6-C با تأیید صریح کاربر فقط برای اصلاح اسناد طراحی و ممیزی مجدد اجرا شد.

انجام‌نشده:
- Adapter نوشته یا اجرا نشد.
- هیچ mapping_dry_run یا schema_valid_conversion اجرا نشد.
- C-01 تا C-64، 31 آزمون اختصاصی و 12 Mutation اجرا نشدند؛ فقط برنامه آزمون مستند شد.
- هیچ محیط مجازی ساخته یا تغییر داده نشد و هیچ package نصب/ارتقا نیافت.
- هیچ JSON مقصد، Manifest اجرایی یا Conversion QA اجرایی تولید نشد.
- چهار JSON پایلوت، Schema v1، Registry JSON، Registry Validator و فایل‌های PDF تغییر نکردند.
- هیچ ربات، دیتابیس عملیاتی، VPS یا سروری لمس نشد.

## 2. اصلاح F-01 — unresolved category

در `MAPPING_MANIFEST_SPEC.md` نسخه 1.3-draft، مقدار `expectation_policy` به enum رسمی `unresolved_items[].category` افزوده شد.

رفتار دقیق آن تثبیت شد:
- فقط برای غیبت‌هایی با expectation status برابر `not_established`.
- عدم ایجاد `missing_expected_fields` یا source value ساختگی.
- impact برابر blocking برای ادعای completeness.
- ثبت پرسش تصمیم‌محور و حفظ resolution_status=open تا زمان ارائه مرجع معتبر.
- رد category خارج از enum.

C-55 با این تعریف سازگار شد و C-58 برای اعتبار enum اضافه شد.

## 3. اصلاح F-02 — دامنه mode-specific تست‌ها

در Test Plan نسخه 1.5-draft دامنه C-05، C-10، C-15، C-16 و C-17 تفکیک شد:
- حفظ null و نوع داده منبع در هر دو mode.
- ردیابی mapping در Dry Run در برابر destination trace در تبدیل نهایی.
- کنترل جدایی بودجه‌بندی و توزیع واقعی بدون ادعای وجود مقصد در Dry Run.
- اعتبارسنجی Manifest و QA در Dry Run.
- اعتبارسنجی Schema مقصد و Semantic QA مقصد فقط در schema_valid_conversion.

نام فیلدهای QA نیز در Manifest Spec و Test Plan تثبیت شد:
- `manifest_structural_valid`
- `source_mapping_semantic_valid`
- `manifest_reference_integrity_valid`
- `target_schema_valid`
- `target_semantic_valid`

سه مورد اول در هر دو mode آزموده می‌شوند. دو فیلد target در mapping_dry_run دقیقاً `not_applicable` هستند.

C-59 و C-64 برای کنترل این تفکیک اضافه شدند.

## 4. اصلاح F-03 — مسیر واحد staging و عدم overwrite

مسیر مرجع در Adapter Contract و Test Plan یکسان شد:

`%TEMP%\\chapalma-adapter-v1-staging\\<exam_id>\\<conversion_id>\\`

قواعد:
- staging خارج از مخزن و منابع اصلی است.
- هر اجرا پوشه جدید و از قبل ناموجود می‌خواهد.
- پوشه موجود reuse، overwrite یا پاک‌سازی نمی‌شود.
- فقط Manifest، Conversion QA، Test Report و logهای همان اجرا مجازند.
- JSON مقصد در Dry Run تولید نمی‌شود.
- هیچ خروجی به مخزن، آرشیو نهایی یا محیط عملیاتی منتقل نمی‌شود.

C-60 و C-63 این کنترل‌ها را پوشش می‌دهند.

## 5. اصلاح F-04 — محیط تکرارپذیر

محیط مرجع در Adapter Contract و Test Plan تثبیت شد:
- Python: `3.11.9`
- Adapter runtime: Python Standard Library only.
- وابستگی‌های تست از فایل `research/konkurstudy/tests/schema-v1/requirements-test.txt`:
  - `jsonschema==4.26.0`
  - `pytest==9.2.0`
  - `rfc3987==1.3.8`
  - `rfc3339-validator==0.1.4`

نصب، ارتقا، fallback به interpreter دیگر یا تغییر خودکار venv ممنوع است. اختلاف نسخه در preflight باید اجرای mode را blocked کند. این سند هیچ مجوزی برای ساخت یا تغییر محیط صادر نمی‌کند.

C-61 این کنترل را می‌آزماید.

## 6. هم‌ترازی نسخه‌ها و provenance

نسخه‌های نهایی اسناد تغییرکرده:
- Adapter Contract: `1.3-draft`
- Mapping Manifest Spec: `1.3-draft`
- Adapter Test Plan: `1.5-draft`

رکوردهای ده‌گانه design_provenance در Manifest Spec بررسی شدند؛ تعداد document_idهای الزامی دقیقاً 10 و یکتا باقی ماند. نسخه Contract، Manifest Spec و Test Plan در provenance به‌روزرسانی شد. نسخه و SHA واقعی هر مرجع باید در اجرای آینده از همان commit مبنا خوانده شود.

C-62 برای کنترل هم‌ترازی نسخه‌ها و SHAها اضافه شد.

## 7. فایل‌های تغییرکرده و Git Blob SHA

| فایل | نسخه | Blob SHA پس از اصلاح |
|---|---|---|
| `research/konkurstudy/schema/ADAPTER_V1_CONTRACT.md` | 1.3-draft | `e5382d751b8278d5131a913dd7761bf3c7032bd3` |
| `research/konkurstudy/schema/MAPPING_MANIFEST_SPEC.md` | 1.3-draft | `a53e51b2ce623f279b62383a5c7fbe3c2b947d26` |
| `research/konkurstudy/schema/ADAPTER_V1_TEST_PLAN.md` | 1.5-draft | `578e5839628e38379374968fd0f9f68015ca31df` |

Git compare از `30f0dd8bdeca4ce708edf067e17fabc45fa929a5` تا `0fd5f295bcf1522c31c873b5e0c89416939b1be4`:
- ahead_by=5
- behind_by=0
- دقیقاً سه فایل modified
- فایل اضافه/حذف‌شده در این compare وجود ندارد.

HEAD شاخه از GitHub دوباره خوانده و با `0fd5f295bcf1522c31c873b5e0c89416939b1be4` تطبیق داده شد.

## 8. حفاظت از منابع

Blob SHAهای فایل‌های محافظت‌شده در مقایسه پس از اصلاح بدون تغییر باقی ماندند:
- Schema v1: `329b1262097b5f97421adf944630ed184a1e36bf`
- Registry JSON: `019279175482d4f805a37b994b99667dfb7c22ad`
- Registry Validator: `8492415426a30788598490f1c7d923a414bcb3af`
- P13-EXP: `da75368a8c144289d3795fbc896e6bdb07fbe2f3`
- P20-MATH: `2749db357af203fe97f91429ee7d7c754764255a`
- P20-HUM: `27483397da1ad677232dd64781e60b9b2184367b`
- P20-EXP: `f2bd0fedcab33cd187d01d68adaf03a786b607a7`

این مقادیر Git Blob SHA هستند و نباید با SHA-256 بایتی فایل‌ها اشتباه شوند.

## 9. نتیجه ممیزی پس از اصلاح

| کنترل | نتیجه |
|---|---|
| Manifest unresolved enum شامل expectation_policy | PASS |
| تمایز not_established و missing_expected_fields | PASS |
| تفکیک mode-specific آزمون‌ها | PASS |
| نام‌گذاری مستقل QAهای Manifest/Source/Target | PASS |
| مسیر staging یکتا و یکسان | PASS |
| ممنوعیت reuse/overwrite | PASS |
| Python و dependency pins | PASS |
| هم‌ترازی نسخه‌های سه سند | PASS |
| تعداد provenance document_idها = 10 | PASS |
| protected Blob SHAها | PASS |
| Git compare و HEAD | PASS |

**نتیجه: PASS برای اصلاح F-01 تا F-04 و کنترل سازگاری اسنادی پس از اصلاح.**

این PASS به معنی اجرای موفق Adapter، قبولی C-01 تا C-64، صحت استخراج PDF یا پذیرش پایلوت‌ها نیست.

## 10. موانع محتوایی باقی‌مانده

این موارد همچنان unresolved/blocking هستند و Dry Run فقط باید آن‌ها را گزارش کند:
1. چهار candidate رجیستری institution/field هنوز proposed و code=null هستند.
2. انتظار مسیرهای غایب در Expected Source Paths برای موارد فعلی not_established است.
3. P13-EXP: ابهام flag دهم/یازدهم و دفترچه عمومی اختیاری.
4. P20-HUM: ماهیت بخش مستقل «پایه».
5. P20-EXP: تعارض metadata دهم/یازدهم با Section Rules.
6. confidence چندسطحی سطح آزمون.

این موانع مانع پذیرش و schema_valid_conversion هستند؛ به‌خودی‌خود مانع تکمیل فنی mapping_dry_run نیستند، مشروط بر اینکه بدون حدس و با unresolvedهای درست گزارش شوند.

## 11. گام بعد

پیشنهاد: S5.7-A — طرح پیاده‌سازی محدود Adapter برای mapping_dry_run؛ شامل ممیزی فایل‌های کد موجود، طرح معماری اجرایی، ریسک‌ها، تست‌ها و مجوزهای لازم. نوشتن کد یا اجرای Dry Run تا تأیید جداگانه کاربر انجام نمی‌شود.


## 12. هم‌ترازی نهایی مراجع تاریخی و Gateها

در بازبینی تکمیلی پس از گزارش اولیه، دو ارجاع تاریخی که با نسخه‌های جاری هم‌خوان نبودند اصلاح شدند:
- فهرست نسخه‌های قدیمی S5.5-D در بخش 4 قرارداد به Contract 1.3-draft، Manifest Spec 1.3-draft و Test Plan 1.5-draft هم‌تراز شد.
- Gate A و Gate B در متن اصلی Test Plan به C-49 تا C-64 و C-01 تا C-64 هم‌تراز شدند؛ موارد وابسته به مقصد در Dry Run همچنان not_applicable هستند.
- نمایش مسیر staging در هر سه سند به قالب یکسان و قابل‌خواندن `%TEMP%/chapalma-adapter-v1-staging/<exam_id>/<conversion_id>/` تبدیل شد.

Blob SHAهای نهایی پس از این هم‌ترازی:
- Adapter Contract: `3f724832b7e2efba58324a43fcee380b9c1f2857`
- Adapter Test Plan: `0dc1fc96d8216fce3288e7514072b2f4822ee08a`
- Mapping Manifest Spec: `a53e51b2ce623f279b62383a5c7fbe3c2b947d26`

این اصلاحات صرفاً حذف ابهام در متن‌های تاریخی/اجرایی‌اند و هیچ تغییری در رفتار فنی یا داده‌های پایلوت ایجاد نمی‌کنند.
