# گزارش ممیزی مستقل نهایی اسناد Adapter — S5.5-E

- نتیجه: **PASS WITH ACTION ITEMS**
- وضعیت آمادگی برای mapping_dry_run: **HOLD — چند ایراد قراردادی/اسنادی باید رفع شود**
- شاخه: `research/konkurstudy-1405-1406`
- خط مبنا: S5.5-D، commit `b01bf429c265cac89a7545b0cf750504d5d75c8a`
- دامنه: ممیزی مستقل اسناد و ماتریس‌ها؛ بدون تغییر کد، بدون اجرای تست و بدون اجرای تبدیل.

## 1. خلاصه اجرایی

ممیزی مستقل S5.5-E نشان داد هم‌ترازی اصلی S5.5-D در چند بخش تأیید می‌شود:
- 69 الگوی مسیر در ماتریس observed و expected یکسان‌اند.
- Rule IDهای ماتریس observed برابر 30 شناسه متمایز است و هیچ شناسه تعریف‌نشده‌ای در FIELD_MAPPING_REGISTRY پیدا نشد.
- Rule ID و مسیر متناظر در دو ماتریس با یکدیگر منطبق‌اند.
- چهار پایلوت دوباره parse شدند؛ شمار nodeهای واقعی به‌ترتیب 138، 141، 181 و 124 بود و تعداد patternهای present در ماتریس برای هر پایلوت با مشاهده واقعی مطابقت داشت.
- وضعیت مسیرهای غایب در ماتریس expected فقط `not_established` است؛ هیچ غیبت به‌صورت حدسی required یا optional نشده است.

بااین‌حال، چهار مسئله برای اجرای قابل اتکای Dry Run باقی است:
1. دو سند دارای نویسه‌های literal `\\n` هستند که ساختار Markdown را خراب می‌کند.
2. Manifest Spec هنوز نسخه/Blob SHA تمام اسناد طراحی را به‌عنوان provenance تعریف نمی‌کند، درحالی‌که Contract ثبت آن‌ها را لازم می‌داند.
3. نمونه Manifest هنوز `mapping_registry_version=1.0-draft` دارد، درحالی‌که نسخه جاری Registry برابر 1.1-draft است.
4. Gate A در Test Plan هنوز می‌خواهد رفتار Dry Run در حضور unresolvedهای blocking «تعیین» شود، درحالی‌که S5.5-D این رفتار را تثبیت کرده است.

نتیجه: S5.5-E **PASS WITH ACTION ITEMS** است؛ اجرای Dry Run تا رفع این موارد و ممیزی کوتاه پس از اصلاح توصیه نمی‌شود.

## 2. اسناد و خط مبنای دریافت

اسناد اصلی در شاخه پژوهشی دریافت و بازبینی شدند:
- `ADAPTER_V1_CONTRACT.md`: `b216d118c622a21ed1b7ee617e63dbfabeee2194`
- `FIELD_MAPPING_REGISTRY.md`: `2acee91ac90e6ae87a7421ecbdd2989609bcc97a`
- `SECTION_MAPPING_RULES.md`: `74c522a0e73c57d683389853e5f9759984e9f878`
- `MAPPING_MANIFEST_SPEC.md`: `1f8ce81f03fffa89cdbf54efdaaf94dd637cbfc6`
- `ADAPTER_V1_TEST_PLAN.md`: `9d1ff6f2329be0ff2a274ba7a179a55c7a4cbccc`
- `PILOT_V01_FIELD_COVERAGE_MATRIX.md`: `6900b02db14a2f763e86c06cb4f66786c38789e9`
- `PILOT_V01_EXPECTED_SOURCE_PATHS_MATRIX.md`: `4ebf9d15ff931893508ddbde9ceda64f552adf35`
- `exam.schema.json`: `329b1262097b5f97421adf944630ed184a1e36bf`
- `entity-code-registry.v1.json`: `019279175482d4f805a37b994b99667dfb7c22ad`

مقایسه شاخه با commit خط مبنای S5.5-D برابر identical بود؛ در شروع ممیزی commit جدیدی نسبت به آن خط مبنا وجود نداشت.

## 3. نتایج تأییدشده ماتریس‌ها و پایلوت‌ها

| پایلوت | تعداد node واقعی JSON | الگوهای present در ماتریس |
|---|---:|---:|
| P13-EXP | 138 | 53 |
| P20-MATH | 141 | 63 |
| P20-HUM | 181 | 62 |
| P20-EXP | 124 | 63 |

کنترل‌های ساختاری:
- observed patterns = 69
- expected matrix patterns = 69
- مجموعه مسیرها برابر: بله
- اختلاف Rule ID میان دو ماتریس: صفر
- Rule IDهای متمایز observed: 30
- Rule ID تعریف‌نشده در FIELD_MAPPING_REGISTRY: صفر
- مسیر ریشه با pointer خالی `""` ثبت شده است.
- مسیر غایب در expected matrix فقط `not_established` است؛ هیچ مورد required/optional/not_applicable بدون سند منبع ثبت نشده است.

محدودیت: شمار nodeها و الگوهای مسیر فقط ساختار JSONهای پایلوت را تأیید می‌کند؛ صحت معنایی استخراج، الزامات قرارداد مبدأ یا صحت PDF را اثبات نمی‌کند.

## 4. یافته‌ها و اقدامات لازم

### F-01 — نویسه‌های literal newline در اسناد
**شدت: MAJOR؛ پیش از تثبیت قرارداد اجرایی رفع شود**

در `ADAPTER_V1_CONTRACT.md` خط نسخه شامل متن literal `\\n\\n## 1...` است؛ بنابراین عنوان بخش 1 در همان خط نسخه قرار گرفته و ساختار سند به‌درستی Markdown نیست.

در `MAPPING_MANIFEST_SPEC.md` دو ردیف جدول به‌جای newline واقعی دارای `\\n` هستند:
- ردیف `target.output_path` به `target.document_status` چسبیده است.
- ردیف `execution.mode` به `execution.status` چسبیده است.

**اقدام:** تبدیل literal `\\n` به newline واقعی در این سه محل، سپس دریافت مجدد و بررسی ساختار جدول/عنوان. هیچ محتوای معنایی نباید تغییر کند.

### F-02 — شکاف provenance در Manifest
**شدت: BLOCKING برای قابلیت ممیزی نسخه دقیق Dry Run**

Contract نسخه و Blob SHA اسناد مورد استفاده را لازم می‌داند؛ اما Mapping Manifest Spec ساختار/فیلدهای لازم برای ثبت کامل آن‌ها را تعریف نکرده است. سربرگ فعلی فقط target schema، adapter و mapping_registry_version را پوشش می‌دهد و مشخصات صریحی برای این موارد ندارد:
- Adapter Contract version + Blob SHA
- Field Mapping Registry version + Blob SHA
- Section Mapping Rules version + Blob SHA
- Mapping Manifest Spec version + Blob SHA
- Adapter Test Plan version + Blob SHA
- observed-path matrix version + Blob SHA
- expected-source-paths matrix version + Blob SHA
- Entity Code Registry version + Blob SHA

**اقدام:** افزودن بخش `design_provenance` یا ساختار معادل نسخه‌دار به Manifest Spec. برای هر سند path، version و Git blob SHA ثبت شود. Schema و Registry JSON نیز با نسخه و hash جداگانه ثبت شوند. Test Plan و گزارش اجرای آینده باید همین مجموعه را کنترل کنند.

### F-03 — نسخه قدیمی در نمونه Manifest
**شدت: MAJOR؛ اصلاح نمونه و آزمون‌های نمونه‌ای**

در نمونه مفهومی بخش 6 از `MAPPING_MANIFEST_SPEC.md` مقدار `mapping_registry_version=1.0-draft` آمده است، اما سربرگ نسخه جاری FIELD_MAPPING_REGISTRY برابر `1.1-draft` است. نمونه صریحاً توضیحی است، اما اگر بدون اصلاح به‌عنوان fixture استفاده شود نسخه اشتباه را عادی‌سازی می‌کند.

**اقدام:** نمونه را به نسخه 1.1-draft به‌روزرسانی کن یا آن را به‌وضوح به‌عنوان نمونه تاریخی/غیرقابل‌اجرا برچسب بزن. برای جلوگیری از تکرار، در Test Plan یک assertion تطبیق نسخه نمونه با baseline اسناد اضافه شود.

### F-04 — عبارت منسوخ در Gate A
**شدت: MAJOR؛ رفع ناسازگاری متنی**

Gate A در `ADAPTER_V1_TEST_PLAN.md` هنوز می‌گوید «تعیین رفتار dry-run در حضور unresolvedهای blocking». اما بخش 9.1 و الحاقیه S5.5-D قبلاً رفتار را تعیین کرده‌اند: Dry Run می‌تواند از نظر فنی completed باشد، درحالی‌که conversion_readiness=blocked و acceptance_status=not_assessed است.

**اقدام:** عبارت Gate A به «تأیید سازگاری پیاده‌سازی با رفتار تثبیت‌شده S5.5-D و آزمون‌های C-49 تا C-55» تغییر کند. تصمیم باز جدید ایجاد نشود.

### F-05 — تفکیک Rule مسیر حاضر و مسیر غایب
**شدت: MINOR/MAJOR؛ پیش از کدنویسی Adapter شفاف شود**

Expected Source Paths Matrix ستون Rule ID مسیر را از observed coverage matrix کپی می‌کند. این برای مسیر حاضر روشن است؛ اما وقتی path غایب باشد و در آینده status آن به required ارتقا یابد، Rule مربوط به mapping مسیر غایب باید `GENERIC-MISSING-EXPECTED-001` باشد، نه لزوماً Rule تبدیل مقدار مسیر حاضر.

**اقدام:** در قرارداد ماتریس مشخص شود Rule ID ستون، Rule مسیر حاضر است؛ و برای غیبت required، Rule ID مربوط به missing mapping جداگانه از رجیستری نگاشت گرفته می‌شود. در نسخه فعلی هیچ مسیر غایبی required نیست، پس این مورد فعلاً باعث تولید missing نمی‌شود.

## 5. بررسی سایر سازگاری‌ها

### وضعیت اجرا و readiness
بخش 9.1 Test Plan و الحاقیه S5.5-D در Manifest Spec درباره تفکیک execution.status، conversion_readiness و acceptance_status هم‌جهت‌اند. C-49 تا C-55 با این مدل هم‌خوانی دارند. عبارت قدیمی Gate A در F-04 تنها باقیمانده متنی یافت‌شده در این زمینه است.

### اعتبارسنجی مقصد در Dry Run
Test Plan و Manifest Spec هر دو `target_schema_valid=not_applicable` و `target_semantic_valid=not_applicable` را الزام می‌کنند. نبود واقعی فایل مقصد نیز باید با filesystem assertion آزموده شود.

### Registry و تبدیل نهایی
Registry JSON همچنان چهار candidate با status=proposed و code=null دارد. بنابراین schema_valid_conversion برای چهار پایلوت blocked است؛ هیچ code یا نام canonical نباید از روی حدس ساخته شود.

### قواعد section و evidence
قواعد unresolved مربوط به P13-EXP، P20-HUM و P20-EXP در Section Mapping Rules حفظ شده‌اند. evidence ID pointer-based با شناسه ترتیبی قدیمی supersede شده است. verification بازخوانی مستقل همان منبع به cross_checked ارتقا داده نمی‌شود.

### محدودیت محتوایی
هیچ‌یک از اسناد، بررسی PDF واقعی، توزیع واقعی سؤال‌ها یا مجوز حقوقی استفاده از محتوای آزمون‌ها را اثبات نمی‌کند.

## 6. موارد اجرا‌نشده

- هیچ فایل یا سندی در S5.5-E تغییر نکرد.
- Adapter نوشته یا اجرا نشد.
- mapping_dry_run و schema_valid_conversion اجرا نشدند.
- هیچ JSON مقصد، Manifest اجرایی یا Conversion QA تولید نشد.
- هیچ تست اجرایی C-01 تا C-55 اجرا نشد.
- هیچ PDF یا پاسخ‌نامه‌ای پردازش نشد.
- Schema، Registry JSON، Validator و چهار پایلوت تغییر نکردند.
- هیچ package نصب نشد.
- هیچ ربات، دیتابیس عملیاتی، VPS یا سروری لمس نشد.

## 7. نتیجه و پیشنهاد مرحله بعد

**S5.5-E: PASS WITH ACTION ITEMS؛ اسناد از نظر ماتریس‌ها و قواعد اصلی هم‌راستا هستند، اما برای اجرای Dry Run هنوز آماده نیستند.**

مرحله پیشنهادی: **S5.5-F — اصلاح محدود F-01 تا F-05 در اسناد طراحی و Manifest Spec**؛ بدون کدنویسی و بدون اجرای تبدیل. پس از آن ممیزی کوتاه نسخه‌ها، provenance و Gateها انجام و سپس طرح Dry Run برای تأیید جداگانه کاربر ارائه شود.

این گزارش هیچ مجوزی برای پیاده‌سازی Adapter، اجرای Dry Run یا schema_valid_conversion ایجاد نمی‌کند.
