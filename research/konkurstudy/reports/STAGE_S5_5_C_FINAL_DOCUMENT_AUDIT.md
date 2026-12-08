# گزارش ممیزی مستقل نهایی اسناد Adapter — S5.5-C

- وضعیت ممیزی: **PASS WITH ACTION ITEMS**
- وضعیت آمادگی Dry Run: **HOLD — نیازمند هم‌ترازسازی اسناد**
- شاخه: `research/konkurstudy-1405-1406`
- HEAD مبنای ممیزی: `57aaabd9d875c20750bdd1777cd84cb9e4eb4dea`
- دامنه: ممیزی اسناد طراحی، ماتریس پوشش، Schema و Registry؛ بدون پیاده‌سازی یا اجرای تبدیل.

## 1. خلاصه اجرایی

ممیزی مستقل نشان داد بخش مهمی از اصلاحات S5.5-B درست و قابل اتکاست: ۶۹ الگوی مسیر مشاهده‌شده در چهار JSON پایلوت با ماتریس پوشش منطبق‌اند؛ شمار حضور هر الگو در پایلوت‌ها با ستون ماتریس برابر است؛ ۳۰ Rule ID استفاده‌شده در ماتریس همگی در FIELD_MAPPING_REGISTRY تعریف شده‌اند؛ و چهار مقدار واقعی verification_status سطح آزمون دقیقاً به `independently_rechecked` نگاشت می‌شوند.

بااین‌حال، اسناد هنوز برای اجرای کنترل‌شده Dry Run به یک هم‌ترازسازی محدود اما ضروری نیاز دارند. مهم‌ترین موانع:
1. تعارض در معنای `execution.status` برای Dry Run موفق در برابر وجود unresolvedهای blocking.
2. تعارض در مقدار وضعیت اعتبارسنجی Schema مقصد در Dry Run: `not_applicable` در قرارداد در برابر `not_run` یا null در Test Plan.
3. نبود جدول نسخه‌دار و صریح `expected/missing paths` به تفکیک هر پایلوت، با وجود الزام Manifest و Test Plan به ثبت missingهای مورد انتظار.
4. ناهم‌خوانی نسخه بالای دو سند رجیستری نگاشت و Manifest با الحاقیه‌های 1.1 آن‌ها.

تا رفع این موارد، اجرای Dry Run توصیه نمی‌شود؛ اجرای `schema_valid_conversion` برای هر چهار پایلوت همچنان ممنوع/blocked است.

## 2. خط مبنا و صحت دریافت اسناد

مقایسه GitHub از HEAD مبنای S5.5-B تا شاخه پژوهشی، وضعیت `identical` با `ahead_by=0` و `behind_by=0` نشان داد؛ بنابراین در شروع ممیزی هیچ commit جدیدی نسبت به خط مبنا وجود نداشت.

Blob SHA اسناد اصلی خوانده‌شده:
- `ADAPTER_V1_CONTRACT.md`: `57fccfc5adf84aa43ae0cac583841f1d97976b7c`
- `FIELD_MAPPING_REGISTRY.md`: `45864a7f81784fdcbd6da11d5f02b7aad93908cc`
- `SECTION_MAPPING_RULES.md`: `d6ef535b9c170cc5373834355abeca99ab3563c0`
- `MAPPING_MANIFEST_SPEC.md`: `15eac063bb6f9bf02e4f9c71c7620eccf8b09e0b`
- `ADAPTER_V1_TEST_PLAN.md`: `8f289fd89fde8cb8aa70021b8355ba9fe41744ce`
- `PILOT_V01_FIELD_COVERAGE_MATRIX.md`: `6900b02db14a2f763e86c06cb4f66786c38789e9`
- `exam.schema.json`: `329b1262097b5f97421adf944630ed184a1e36bf`
- `entity-code-registry.v1.json`: `019279175482d4f805a37b994b99667dfb7c22ad`

Blob SHA چهار پایلوت با مقادیر تثبیت‌شده در Test Plan یکسان بود:
- P13-EXP: `da75368a8c144289d3795fbc896e6bdb07fbe2f3`
- P20-MATH: `2749db357af203fe97f91429ee7d7c754764255a`
- P20-HUM: `27483397da1ad677232dd64781e60b9b2184367b`
- P20-EXP: `f2bd0fedcab33cd187d01d68adaf03a786b607a7`

این مقادیر Git blob SHA هستند، نه SHA-256 بایتی فایل‌ها.

## 3. نتایج ممیزی ماتریس پوشش و Rule IDها

چهار JSON پایلوت از GitHub دوباره خوانده و با traversal بازگشتی JSON و JSON Pointer بررسی شدند.

| پایلوت | تعداد nodeهای JSON با احتساب root | تعداد الگوهای مسیر یکتا |
|---|---:|---:|
| P13-EXP | 138 | 53 |
| P20-MATH | 141 | 63 |
| P20-HUM | 181 | 62 |
| P20-EXP | 124 | 63 |

نتیجه تجمیعی:
- تعداد الگوهای مسیر یکتای مشاهده‌شده: 69
- تعداد ردیف‌های ماتریس: 69
- الگوی مشاهده‌شده بدون ردیف ماتریس: صفر
- ردیف ماتریس بدون شاهد در چهار پایلوت: صفر
- اختلاف تعداد پایلوت‌های دارای هر الگو با ستون ماتریس: صفر
- Rule IDهای متمایز استفاده‌شده در ماتریس: 30
- Rule ID تعریف‌نشده در FIELD_MAPPING_REGISTRY: صفر
- Rule ID تکراری در ردیف‌های الگوی ماتریس: صفر

نمایش `""` برای root در ماتریس به‌عنوان نمایش رشته خالی JSON Pointer تفسیر شد و با root واقعی هر چهار JSON تطبیق داشت.

نتیجه: ماتریس پوشش برای **مسیرهای موجود و مشاهده‌شده** از نظر شمارش و ارجاع Rule ID تأیید شد.

محدودیت مهم: خود ماتریس صریحاً فهرست مسیرهای موجود است و جدول مورد انتظار مسیرهای غایب را ارائه نمی‌کند. بنابراین نتیجه بالا صحت `expected/missing paths` را اثبات نمی‌کند.

## 4. یافته‌های اصلی و اقدام لازم

### F-01 — تعارض وضعیت اجرای Dry Run
**شدت: BLOCKING برای اجرای Dry Run**

- الحاقیه S5.5-B در ADAPTER_V1_CONTRACT می‌گوید اجرای Dry Run پس از پایان فنی می‌تواند `execution.status=completed` داشته باشد؛ این فقط به معنی اتمام اجرای Dry Run است.
- MAPPING_MANIFEST_SPEC در بخش وضعیت نهایی می‌گوید وجود هر unresolved با impact=blocking مانع اعلام `completed/accepted` است.
- ADAPTER_V1_TEST_PLAN در بخش 9.1 صریحاً برای Dry Run می‌گوید `execution.status=blocked` و در Gate B نیز اجرای کلی Dry Run را blocked می‌داند.

این سه گزاره یک معنای واحد و قابل آزمون برای فیلد ندارند.

**پیشنهاد اصلاح:** وضعیت اجرای فنی از آمادگی/پذیرش تبدیل جدا شود. اگر Dry Run تا انتها اجرا و Manifest/QA تولید شد، وضعیت اجرای فنی می‌تواند `completed` باشد؛ اما readiness/acceptance باید جداگانه `blocked` بماند وقتی unresolved مسدودکننده وجود دارد. نام و محل فیلد دوم باید در Manifest و Conversion QA صریحاً تعریف شود. اگر تصمیم پروژه این است که Dry Run با هر blocker متوقف شود، باید متن قرارداد نیز همین را بگوید و امکان گزارش کامل unresolvedها تعریف شود. یکی از دو سیاست باید انتخاب و در همه اسناد یکسان شود.

### F-02 — وضعیت اعتبار Schema مقصد در Dry Run
**شدت: BLOCKING برای قرارداد QA**

- ADAPTER_V1_CONTRACT می‌گوید اعتبارسنجی مقصد در Dry Run برابر `not_applicable` است، نه PASS.
- ADAPTER_V1_TEST_PLAN بخش 9.1 مقدار `not_run` یا null را مجاز می‌داند.

این‌ها معادل قراردادی نیستند و برای تولیدکننده/مصرف‌کننده QA ابهام ایجاد می‌کنند.

**پیشنهاد اصلاح:** یک مقدار واحد و صریح انتخاب شود؛ پیشنهاد ممیزی `not_applicable` است، چون در Dry Run اساساً سند مقصد تولید نمی‌شود. enum و نمونه Conversion QA باید همین مقدار را الزام کنند. null نباید به‌عنوان وضعیت جایگزین استفاده شود.

### F-03 — نبود ماتریس نسخه‌دار expected/missing به تفکیک پایلوت
**شدت: BLOCKING برای ادعای completeness در Dry Run**

- PILOT_V01_FIELD_COVERAGE_MATRIX مسیرهای مشاهده‌شده را ثبت می‌کند و تصریح می‌کند که مسیر غایب فقط در صورت expected بودن برای همان پایلوت، missing محسوب می‌شود.
- MAPPING_MANIFEST_SPEC و ADAPTER_V1_TEST_PLAN نیز ثبت missing را به مسیرهای مورد انتظار محدود می‌کنند و ساخت missing از حدس را ممنوع می‌دانند.
- در اسناد ممیزی‌شده، جدول/فهرست نسخه‌دار و صریحی پیدا نشد که برای هر یک از P13-EXP، P20-MATH، P20-HUM و P20-EXP مشخص کند کدام مسیرهای منبع required، optional یا not_applicable هستند.

**پیشنهاد اصلاح:** ماتریس مستقل expected-source-paths با نسخه مشخص تهیه شود. هر سطر باید pilot_id، JSON Pointer، expected_status (required/optional/not_applicable)، Rule ID و مبنای تصمیم را داشته باشد. تنها مسیرهای required غایب به missing_expected_fields وارد شوند. این ماتریس نباید با فهرست مسیرهای موجود ادغام یا از آن استنتاج شود.

### F-04 — ناهم‌خوانی شماره نسخه اسناد
**شدت: MAJOR؛ پیش از تثبیت نسخه اجرایی رفع شود**

- سربرگ FIELD_MAPPING_REGISTRY هنوز `1.0-draft` است، درحالی‌که الحاقیه شناسه Rule و نگاشت verification نسخه 1.1 را معرفی می‌کند.
- سربرگ MAPPING_MANIFEST_SPEC هنوز `1.0-draft` است، درحالی‌که الحاقیه Inventory و missingها نسخه 1.1 را معرفی می‌کند.
- ADAPTER_V1_CONTRACT نسخه `1.1-draft` دارد.
- ADAPTER_V1_TEST_PLAN نسخه `1.2-draft` دارد.
- SECTION_MAPPING_RULES الحاقیه 1.1 دارد، اما نسخه جاری سند در سربرگ به‌شکل یکنواخت مشخص نشده است.

**پیشنهاد اصلاح:** یک جدول نسخه‌های سازگار در قرارداد اصلی اضافه شود و سربرگ هر سند با نسخه جاری و وضعیت draft/final هماهنگ شود. Manifest باید دقیقاً نسخه همین اسناد را در هر اجرا ثبت کند؛ ارجاع صرف به نام فایل کافی نیست.

### F-05 — تعاریف قدیمی که فقط با الحاقیه supersede شده‌اند
**شدت: MAJOR؛ پاک‌سازی اسنادی توصیه می‌شود**

در FIELD_MAPPING_REGISTRY و MAPPING_MANIFEST_SPEC چند تعریف اولیه با الحاقیه‌های بعدی اصلاح شده‌اند؛ از جمله الگوریتم ترتیبی قدیمی evidence ID، enum اولیه target_presence، و نحوه ثبت verification ردیفی. الحاقیه‌ها در بخش‌هایی تقدم را مشخص می‌کنند، اما باقی ماندن متن قدیمی احتمال پیاده‌سازی بر اساس بخش اشتباه را بالا می‌برد.

**پیشنهاد اصلاح:** نسخه نهایی هر بند در متن اصلی ادغام و متن superseded یا حذف یا با برچسب صریح «منسوخ؛ فقط سابقه» نگهداری شود. به‌ویژه جدول target_presence باید `not_generated` را در همان تعریف اصلی شامل شود.

## 5. ممیزی verification و confidence

چهار مقدار واقعی `exam.verification_status` در پایلوت‌ها دقیقاً با جدول FIELD_MAPPING_REGISTRY تطبیق دارند:
- P13-EXP: `source page reopened independently; internal consistency issue remains unresolved`
- P20-MATH: بازخوانی مستقل از فهرست و URL مستقیم
- P20-HUM: بازخوانی مستقل از فهرست و URL مستقیم
- P20-EXP: `detail page opened twice independently; visible text matched`

هر چهار مورد به `independently_rechecked` می‌رسند؛ هیچ‌کدام شاهد منبع مستقل دوم نیستند و بنابراین `cross_checked` نمی‌شوند. این بخش از قرارداد تأیید شد.

confidence سطح آزمون در هر چهار پایلوت متن آزاد/چندبخشی است و به یک سطح یکتا و دقیق محدود نمی‌شود. مطابق قاعده محافظه‌کارانه الحاقیه، نباید به high یا medium تقلیل یابد؛ باید در Manifest عیناً حفظ و به‌عنوان unresolved/blocking گزارش شود تا تصمیم مدل مقصد/قرارداد گرفته شود.

## 6. ممیزی Section و وضعیت هر پایلوت

### P13-EXP — قلم‌چی دوازدهم تجربی، ۱۳ آذر
- section دوازدهم: count=80 و duration=95.
- مجموع ردیف‌ها 90 است؛ mismatch باید حفظ شود.
- flag دهم/یازدهم وجود دارد، اما معنای اختیاری بودن همان بخش باید با شاهد مستقل/صریح تأیید شود.
- «دفترچه عمومی اختیاری» نباید با section پایه‌ای ادغام شود.
- section دهم/یازدهم و ماهیت دفترچه عمومی تا تعیین تکلیف، unresolved باقی می‌مانند.

### P20-MATH — قلم‌چی دوازدهم ریاضی، ۲۰ آذر
- section دهم/یازدهم: 90 سؤال، 125 دقیقه، mandatory، selection_rule=one_or_both.
- section دوازدهم: 50 سؤال، 60 دقیقه، optional، selection_rule=all.
- پنج ردیف به section دوازدهم مربوط‌اند؛ برای دهم/یازدهم ردیف مصنوعی ساخته نمی‌شود.
- subtopic مشکوک ریاضیات گسسته عیناً حفظ می‌شود.
- از نظر قواعد section، نگاشت مستند است؛ اما codeهای تأییدنشده و confidence چندبخشی همچنان مانع تبدیل نهایی‌اند.

### P20-HUM — قلم‌چی دوازدهم انسانی، ۲۰ آذر
- section دهم/یازدهم: 150 سؤال، 140 دقیقه، mandatory، one_or_both.
- section دوازدهم: 40 سؤال، 40 دقیقه، optional، all.
- count هر هفت ردیف null باقی می‌ماند؛ QA باید incomplete باشد.
- بخش جداگانه «پایه» به هیچ section حدسی وصل نمی‌شود و blocker باقی می‌ماند.

### P20-EXP — قلم‌چی دوازدهم تجربی، ۲۰ آذر
- section دوازدهم: 40 سؤال، 60 دقیقه، چهار ردیف با مجموع 40.
- metadata پایلوت هم‌زمان count=100 و duration=120 برای دهم/یازدهم دارد.
- قاعده فقط-دوازدهم و وجود metadata دهم/یازدهم در تعارض‌اند.
- C-48 و الحاقیه بخش 9 از SECTION_MAPPING_RULES به‌درستی مقرر می‌کنند که فیلدها در Manifest حفظ، unresolved/blocking ثبت و section دهم/یازدهم تا رفع تعارض ساخته نشود.

## 7. رجیستری کدها و Gate تبدیل

Registry JSON فعلی چهار candidate دارد:
- institution.kanoon
- field.experimental
- field.mathematics
- field.humanities

هر چهار مورد `status=proposed` و `code=null` دارند. هیچ کد approved برای institution یا field موجود نیست. این وضعیت صحیح و محافظه‌کارانه است؛ نباید در Dry Run به کد ساختگی یا resolve نهایی تبدیل شود.

نتیجه Gateها:
- `mapping_dry_run`: از نظر هدف طراحی برای بررسی inventory، mapping و ثبت unresolved قابل استفاده است، اما اجرای آن باید تا رفع F-01 تا F-03 و تثبیت نسخه‌ها متوقف بماند.
- `schema_valid_conversion`: برای هر چهار پایلوت blocked است؛ Registry approved وجود ندارد و unresolvedهای محتوایی/ساختاری نیز باقی‌اند.
- تولید JSON v1، پرکردن actual_paper_distribution از بودجه‌بندی، ساخت section حدسی، تصویب کد از روی نام فارسی و تبدیل confidence چندبخشی به یک سطح ممنوع است.

## 8. موارد خارج از دامنه و عدم اجرا

در S5.5-C:
- هیچ Adapter یا کد اجرایی نوشته یا تغییر داده نشد.
- هیچ mapping_dry_run یا schema_valid_conversion اجرا نشد.
- هیچ JSON مقصد، Manifest اجرایی یا Conversion QA تولید نشد.
- هیچ PDF یا پاسخ‌نامه‌ای پردازش نشد.
- هیچ پایلوت، Schema، Registry JSON یا Validator تغییر نکرد.
- هیچ فایل اصلی، ربات، دیتابیس، VPS یا سروری لمس نشد.
- هیچ نصب بسته یا تست اجرایی انجام نشد.

## 9. نتیجه و پیشنهاد مرحله بعد

**نتیجه S5.5-C: PASS WITH ACTION ITEMS؛ اسناد هنوز برای اجرای Dry Run آماده نیستند.**

مرحله پیشنهادی بعدی: **S5.5-D — هم‌ترازسازی محدود اسناد بر اساس F-01 تا F-05**؛ شامل تعیین یک معنای قطعی برای execution status و target validation status در Dry Run، افزودن expected-source-paths matrix به تفکیک چهار پایلوت، و هماهنگ‌سازی نسخه اسناد و حذف/علامت‌گذاری تعاریف superseded.

پس از S5.5-D، ممیزی کوتاه سازگاری و سپس ارائه طرح اجرای Dry Run برای تأیید جداگانه لازم است. این گزارش هیچ مجوزی برای کدنویسی Adapter یا اجرای تبدیل ایجاد نمی‌کند.
