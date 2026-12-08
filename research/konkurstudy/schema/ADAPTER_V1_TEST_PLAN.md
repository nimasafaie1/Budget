# برنامه آزمون اختصاصی Adapter v1 — S5.3

وضعیت: طراحی و مستندسازی؛ Adapter در این مرحله پیاده‌سازی یا اجرا نمی‌شود.
نسخه: 1.5-draft
مبنای اصلاح: ممیزی مستقل S5.3-A؛ موارد S53-A01 تا S53-A05
دامنه: چهار پایلوت قلم‌چی Pilot v0.1 در شاخه پژوهشی.

## 1. هدف و حدود

این برنامه معیارهای قابل‌آزمون تبدیل کنترل‌شده Pilot v0.1 به Schema v1 را تعریف می‌کند:
- پوشش کامل فیلدهای مبدأ و قابلیت ردیابی هر تصمیم نگاشت.
- حفظ تمایز null، کلید غایب، رشته خالی و صفر.
- حفظ تناقض‌ها، ابهام‌ها، متن خام و ترتیب معنادار.
- اتصال هر ردیف بودجه‌بندی به section درست و مستند.
- اعتبار شواهد، شناسه‌ها و ارجاع‌ها.
- تکرارپذیری تبدیل برای ورودی و نسخه‌های یکسان.
- حفاظت از فایل‌های مبدأ و جداسازی staging.

این سند مجوز پیاده‌سازی Adapter، تغییر Schema/Validator، اجرای تبدیل یا استخراج انبوه نیست. هرکدام به تأیید جداگانه نیاز دارند.

## 2. مرجع و اصول

اسناد مرجع:
- `ADAPTER_V1_CONTRACT.md` (نسخه مرجع S5.6-C: `1.3-draft`)
- `FIELD_MAPPING_REGISTRY.md`
- `SECTION_MAPPING_RULES.md`
- `MAPPING_MANIFEST_SPEC.md` (نسخه مرجع S5.6-C: `1.3-draft`)
- `exam.schema.json`
- `research/konkurstudy/schema/SCHEMA_V1_TEST_PLAN.md`

اصول الزام‌آور:
1. منبع حقیقت، JSON دقیق پایلوت و قراردادهای مصوب است؛ حدس از روی نام فیلد ممنوع.
2. بودجه‌بندی اعلام‌شده با توزیع واقعی سؤال‌های دفترچه متفاوت است؛ تا بررسی دفترچه واقعی، `actual_paper_distribution` خالی می‌ماند.
3. null یا کلید غایب هرگز صفر فرض نمی‌شود.
4. داده مشکوک عیناً حفظ و به‌عنوان issue گزارش می‌شود؛ Adapter حق اصلاح محتوایی ندارد.
5. هر تبدیل سه خروجی مستقل دارد: JSON v1، Mapping Manifest و Conversion QA.
6. موفقیت فنی معادل پذیرش داده نیست و هر پایلوت جداگانه ارزیابی می‌شود.

## 3. ورودی‌ها و خط مبنا

| شناسه | فایل مبدأ | Git blob SHA فعلی | تعداد ردیف |
|---|---|---|---:|
| P13-EXP | `pilot/kanoon-1405-09-13-grade12-experimental.json` | `da75368a8c144289d3795fbc896e6bdb07fbe2f3` | 5 |
| P20-MATH | `pilot/kanoon-1405-09-20-grade12-math.json` | `2749db357af203fe97f91429ee7d7c754764255a` | 5 |
| P20-HUM | `pilot/kanoon-1405-09-20-grade12-humanities.json` | `27483397da1ad677232dd64781e60b9b2184367b` | 7 |
| P20-EXP | `pilot/kanoon-1405-09-20-grade12-experimental.json` | `f2bd0fedcab33cd187d01d68adaf03a786b607a7` | 4 |

SHAهای جدول Git blob SHA هستند، نه SHA-256 بایتی فایل. در اجرای واقعی، SHA-256 محتوای فایل باید مستقل قبل و بعد محاسبه شود. هر تغییر در فایل مبدأ، Schema یا قراردادها مستلزم بازبینی خط مبناست.

## 4. محیط و مسیر staging

- ورودی‌ها فقط‌خواندنی‌اند و نباید برای نوشتن باز شوند.
- مسیر پیشنهادی محلی staging خارج از مخزن و فایل‌های اصلی:
  `%TEMP%/chapalma-adapter-v1-staging/<exam_id>/<conversion_id>/`
- هر اجرای آینده سه فایل مستقل JSON v1، Manifest و Conversion QA تولید می‌کند.
- هیچ خروجی خودکار به آرشیو نهایی، پوشه PDFها، دیتابیس، ربات یا سرور منتقل نمی‌شود.
- در S5.3 هیچ staging ساخته نمی‌شود؛ مسیر صرفاً طراحی شده است.

پیش و پس از هر اجرای آینده، branch/HEAD، working tree، مسیر/اندازه و SHA-256 بایتی ورودی‌ها ثبت و مقایسه شوند. هر اختلاف هش یا تغییر ناخواسته در working tree، اجرای تبدیل را مردود می‌کند.

## 5. ماتریس آزمون مشترک

| شناسه | حوزه | روش | معیار PASS |
|---|---|---|---|
| C-01 | ورودی | parse JSON، کنترل نسخه 0.1 و allowlist | چهار ورودی parse شوند؛ نسخه/مسیر خارج از allowlist رد شود |
| C-02 | Inventory | استخراج بازگشتی JSON Pointerهای مبدأ | هر node مبدأ دقیقاً یک‌بار در inventory باشد؛ pointer تکراری/گمشده صفر |
| C-03 | Mapping coverage | تطبیق inventory با mappingها | هر inventory item دقیقاً یک mapping؛ mapping یتیم/تکراری صفر |
| C-04 | Missing keys | بررسی مسیرهای مورد انتظار ولی غایب | `source_presence=missing`؛ null ساختگی تولید نشود |
| C-05 | Null | مقایسه مبدأ، Manifest و مقصد | null واقعی عیناً ثبت؛ به صفر یا رشته خالی تبدیل نشود |
| C-06 | Empty/zero | fixture مصنوعی جداگانه | رشته خالی، صفر، null و missing قابل تفکیک باشند |
| C-07 | Type preservation | مقایسه نوع JSON | تغییر نوع فقط با rule صریح و source_value محفوظ |
| C-08 | Value preservation | تطبیق copied/normalized | copied برابر؛ normalized با مقدار خام و قاعده بازسازی‌پذیر |
| C-09 | Unmapped | تطبیق با Registry | هیچ فیلدی بی‌ردپا حذف نشود؛ reason و impact ثبت شود |
| C-10 | Destination trace | ردیابی هر فیلد خروجی | هر فیلد مقصد mapping_id یا rule_id داشته باشد |
| C-11 | Evidence | شمارش و ردیابی شواهد | هر شاهد مستقل و قابل ردیابی؛ خلاصه تحلیلگر نقل‌قول مستقیم معرفی نشود |
| C-12 | IDs | collision check و اجرای دوباره | شناسه‌ها یکتا، پایدار و قابل بازتولید باشند |
| C-13 | Section refs | کنترل section_id هر ردیف | ارجاع شکسته یا اتصال حدسی صفر |
| C-14 | Count QA | محاسبه فقط در محدوده section مربوط | null صفر نشود؛ consistent/mismatch/incomplete درست باشد |
| C-15 | Actual distribution | کنترل آرایه مقصد | برای هر چهار پایلوت خالی؛ توزیع واقعی استنتاج نشود |
| C-16 | Schema | Draft 2020-12 + FormatChecker فعال | خطای ساختاری و format صفر |
| C-17 | Semantic QA | اجرای قواعد معنایی و ارجاعی | خطای معنایی صفر؛ unresolvedها جدا و شفاف |
| C-18 | Hash | SHA-256 قبل/بعد مبدأ | دقیقاً برابر |
| C-19 | Determinism | دو اجرای مستقل با نسخه‌های یکسان | خروجی معنایی و generated IDs یکسان |
| C-20 | Run metadata | مقایسه Manifestها با حذف فیلدهای run-specific | تفاوت فقط در conversion_id و timestamp واقعی اجرا |
| C-21 | Isolation | بررسی فایل‌های تغییرکرده و مسیرها | فقط خروجی‌های مورد انتظار در staging؛ منابع اصلی بدون تغییر |
| C-22 | QA reproducibility | بازسازی شمارش‌ها از inventory/mappings | همه اعداد QA با داده خام برابر باشند |

### 5.1 سیاست Inventory (تصمیم تثبیت‌شده برای اجرای آینده)

برای رفع ابهام شمارش، قاعده traversal در این برنامه چنین تثبیت می‌شود:
- هر مقدار JSON موجود، از جمله object و array و تمام فرزندان آن‌ها، دقیقاً یک inventory entry با JSON Pointer یکتا دارد.
- ریشه سند با pointer خالی `""` ثبت می‌شود.
- کلیدهای object و indexهای array مطابق RFC 6901 ساخته می‌شوند؛ escape `~` و `/` الزامی است.
- scalarها، null و containerهای خالی نیز entry مستقل دارند.
- یک pointer موجود فقط یک بار در source_inventory می‌آید؛ ثبت container و فرزندان، pointerهای متفاوت است و دوباره‌شماری محسوب نمی‌شود.
- مسیرهای مورد انتظار ولی غایب، node موجود نیستند؛ در فهرست missing_expected_fields جداگانه با `source_presence=missing` و mapping متناظر ثبت می‌شوند و در شمار inventory موجودها وارد نمی‌شوند.
- `source_field_count` در Conversion QA برابر تعداد entryهای source_inventory با presence=present است؛ `missing_expected_field_count` جداگانه از فهرست missingها محاسبه می‌شود.
- `inventory_count` برابر تعداد pointerهای موجود یکتا است. شمار mappingها باید با inventory_count به‌علاوه تعداد مسیرهای missing مورد انتظار که mapping مستقل دارند برابر باشد.
- این قاعده، تعریف شمارش همین Test Plan است؛ پیش از پیاده‌سازی باید با Manifest Spec هم‌نسخه شود. اگر تغییر قرارداد Manifest لازم شد، آن تغییر باید در مرحله‌ای جداگانه تأیید و ثبت شود.

## 6. ماتریس اختصاصی پایلوت‌ها

تعداد انتظارهای اختصاصی در این چهار جدول **۳۱ مورد** است: P13-EXP برابر ۸، P20-MATH برابر ۸، P20-HUM برابر ۷ و P20-EXP برابر ۸. این عدد جایگزین شمارش اشتباه ۲۸ در گزارش اولیه ممیزی می‌شود.

### 6.1 P13-EXP — تجربی ۱۳ آذر ۱۴۰۵

| شناسه | انتظار |
|---|---|
| P13-01 | count سربرگ دوازدهم = 80 بدون تغییر |
| P13-02 | پنج ردیف حفظ شوند و مجموع اعلامی آن‌ها = 90 باقی بماند |
| P13-03 | اختلاف 80/90 به `count_status=mismatch` و discrepancy مستند منجر شود |
| P13-04 | flag دهم/یازدهم تا تأیید معنایش section قطعی/اختیاری نسازد؛ unresolved با impact=blocking |
| P13-05 | «دفترچه عمومی اختیاری» با بخش دهم/یازدهم یا دوازدهم ادغام نشود؛ در Manifest ثبت شود |
| P13-06 | زمان کل 180 دقیقه حفظ شود و به هیچ section منتقل نشود |
| P13-07 | scope ردیف‌هایی که اختیاری بودنشان تصریح نشده، unknown بماند |
| P13-08 | به‌علت ابهام section و کدهای تأییدنشده، خروجی نهایی accepted نشود |

### 6.2 P20-MATH — ریاضی ۲۰ آذر ۱۴۰۵

| شناسه | انتظار |
|---|---|
| PM-01 | بخش دهم/یازدهم: grades=[10,11]، count=90، duration=125، mandatory، selection_rule=one_or_both |
| PM-02 | بخش دوازدهم: grades=[12]، count=50، duration=60، optional، selection_rule=all |
| PM-03 | هر پنج ردیف بودجه‌بندی به section دوازدهم وصل شوند |
| PM-04 | برای دهم/یازدهم که ردیف بودجه‌بندی در این فایل ندارند، ردیف مصنوعی ساخته نشود |
| PM-05 | زمان کل 185 دقیقه فقط در Manifest بماند |
| PM-06 | subtopic مشکوک ریاضیات گسسته عیناً حفظ و warning شود؛ اصلاح خودکار ممنوع |
| PM-07 | مجموع پنج ردیف 50 و QA بخش دوازدهم consistent باشد |
| PM-08 | به‌علت کدهای تأییدنشده institution/field، پذیرش نهایی ممنوع بماند |

### 6.3 P20-HUM — انسانی ۲۰ آذر ۱۴۰۵

| شناسه | انتظار |
|---|---|
| PH-01 | بخش دهم/یازدهم: grades=[10,11]، count=150، duration=140، mandatory، one_or_both |
| PH-02 | بخش دوازدهم: grades=[12]، count=40، duration=40، optional، all |
| PH-03 | هر هفت ردیف به section دوازدهم وصل شوند |
| PH-04 | هر هفت announced_question_count برابر null باقی بماند؛ QA برابر incomplete، نه صفر یا 40 |
| PH-05 | بخش جداگانه «پایه» به هیچ section حدسی وصل نشود؛ ambiguous و blocking ثبت شود |
| PH-06 | زمان کل 180 دقیقه به section منتقل نشود |
| PH-07 | به‌علت ابهام «پایه» و کدهای تأییدنشده، تبدیل نهایی blocked بماند |

### 6.4 P20-EXP — تجربی ۲۰ آذر ۱۴۰۵

| شناسه | انتظار |
|---|---|
| PE-01 | فقط section دوازدهم با grades=[12]، count=40 و duration=60 ساخته شود |
| PE-02 | هر چهار ردیف به section دوازدهم وصل شوند |
| PE-03 | مجموع چهار ردیف 40 و QA consistent باشد |
| PE-04 | از نبود بخش دهم/یازدهم در این رکورد، section جدید استنتاج نشود |
| PE-05 | نبود زمین‌شناسی فقط «در این صفحه فهرست نشده» باشد؛ تعمیم ممنوع |
| PE-06 | زمان کل 180 دقیقه به section منتقل نشود |
| PE-07 | actual_paper_distribution خالی بماند |
| PE-08 | کدهای تأییدنشده institution/field مانع پذیرش نهایی باشند |

## 7. آزمون‌های منفی و Mutation

این تست‌ها فقط روی کپی fixture در حافظه یا پوشه موقت انجام می‌شوند؛ فایل اصلی پایلوت تغییر نمی‌کند.

| شناسه | Mutation | نتیجه مورد انتظار |
|---|---|---|
| M-01 | null به 0 تبدیل شود | preservation شکست بخورد |
| M-02 | کلید موجود حذف شود | completeness شکست بخورد یا missing صریح گزارش شود؛ حذف خاموش مردود |
| M-03 | کلید غایب به null تبدیل شود | presence mismatch تشخیص داده شود |
| M-04 | عدد به رشته تبدیل شود | type test شکست بخورد مگر rule مصوب وجود داشته باشد |
| M-05 | ردیف به section اشتباه وصل شود | section mapping شکست بخورد |
| M-06 | evidence_id ارجاع‌شده حذف شود | reference integrity شکست بخورد |
| M-07 | دو generated ID یکسان شوند | collision test شکست بخورد |
| M-08 | count سربرگ 80/90 تغییر کند | pilot assertion و source comparison شکست بخورد |
| M-09 | nullهای انسانی به عدد تبدیل شوند | PH-04 و null preservation شکست بخورد |
| M-10 | actual distribution از syllabus پر شود | تفکیک داده‌ها شکست بخورد |
| M-11 | total duration به duration یک section کپی شود | section rule test شکست بخورد |
| M-12 | اجرای دوم شناسه evidence/section متفاوت بسازد | determinism test شکست بخورد |

## 8. تعریف تکرارپذیری

- ورودی، Adapter، Registry، Schema و تنظیمات دو اجرا باید یکسان باشند.
- generated IDs از ورودی قطعی و rule version ساخته شوند، نه زمان اجرا یا تصادف.
- در مقایسه دو Manifest فقط فیلدهای run-specific مانند conversion_id و timestampهای واقعی نادیده گرفته شوند.
- ترتیب آرایه‌های معنادار مبدأ حفظ شود؛ مرتب‌سازی خودسرانه ممنوع.
- خروجی serialization دوباره parse و از نظر معنایی مقایسه شود.
- byte-identical بودن فایل خروجی الزام نیست؛ byte preservation و semantic equality جداگانه گزارش شوند.

## 9. وضعیت اجرا، اعتبار Schema و دروازه‌ها

### 9.1 دو حالت اجرایی مجزا — نسخه هنجاری S5.5-D

**A. mapping_dry_run**
- اجرای آن فقط پس از تأیید صریح جداگانه کاربر مجاز است.
- خروجی الزامی: Mapping Manifest و Conversion QA در staging؛ JSON مقصد نباید تولید شود.
- تا زمانی که کدهای institution و field approved نشده‌اند، unresolved از نوع `unapproved_code` با impact=`blocking` ثبت می‌شود؛ این blocker readiness را blocked می‌کند، نه لزوماً اجرای فنی را.
- اگر اجرای Dry Run آغاز و تا انتها انجام شود و Manifest/QA کامل تولید شوند، `execution.status=completed` است؛ هم‌زمان `conversion_readiness=blocked` و `acceptance_status=not_assessed` ثبت می‌شود.
- اگر پیش‌شرط فنی مانع تکمیل خروجی‌ها شود، `execution.status=blocked`؛ اگر اجرای آغازشده با خطای فنی غیرقابل‌بازیابی متوقف شود، `failed`.
- `target.document_status=not_generated`، `target.output_path=null`، همه `target_presence=not_generated`، و `target_schema_valid=not_applicable` و `target_semantic_valid=not_applicable` الزامی‌اند.
- تست باید نبود واقعی فایل مقصد را روی staging کنترل کند؛ null بودن output_path کافی نیست.

**B. schema_valid_conversion**
- فقط پس از تصویب کدهای institution/field و رفع سایر موانع نگاشت قابل اجراست.
- JSON مقصد تولید و با Draft 2020-12 و FormatChecker فعال اعتبارسنجی می‌شود.
- `execution.status=completed` یعنی اجرای فنی تمام شده، نه پذیرش محتوایی.
- هر unresolved با impact=blocking مانع پذیرش نهایی است؛ حتی اگر Schema معتبر باشد.

### 9.2 جداسازی وضعیت‌ها

- `Manifest.execution.status` وضعیت اجرای فرایند است و فقط از enum قرارداد Manifest استفاده می‌کند: planned/running/completed/blocked/failed.
- وضعیت اعتبار ساختاری و معنایی مقصد در Conversion QA ثبت می‌شود؛ این وضعیت‌ها نباید با execution.status یا پذیرش انسانی یکی شوند.
- `exam.qa` در JSON مقصد فقط QA دامنه آزمون را بیان می‌کند (از جمله count_status و actual_distribution_status) و محل ثبت وضعیت اجرای Adapter یا تأیید انسانی نیست.
- اگر JSON مقصد به‌علت blocker تولید نشود، نباید یک JSON ناقص یا ساختگی صرفاً برای ثبت وضعیت ساخته شود؛ Manifest و Conversion QA وضعیت blocked را نگه می‌دارند.

### Gate A — اجازه شروع اجرای آزمایشی
- تأیید جداگانه کاربر برای پیاده‌سازی/اجرای Adapter.
- تثبیت نسخه دقیق Schema، Registry، Contract، Manifest Spec و این Test Plan.
- تصویب رجیستری کد institution/field برای schema_valid_conversion؛ در غیر این صورت mapping_dry_run همچنان می‌تواند از نظر فنی اجرا و تکمیل شود، اما conversion_readiness=blocked و acceptance_status=not_assessed باقی می‌ماند.
- کنترل انطباق پیاده‌سازی با رفتار تثبیت‌شده S5.5-D و S5.6-C برای unresolvedهای blocking و آزمون‌های C-49 تا C-64؛ تصمیم‌گیری مجدد درباره وضعیت‌ها لازم نیست.
- آماده بودن محیط مجزا و staging خارج از منابع اصلی.

### Gate B — PASS فنی
- C-01 تا C-64، تمام آزمون‌های اختصاصی چهار پایلوت و تمام Mutationهای مصوب طبق انتظار اجرا شوند؛ موارد وابسته به مقصد در mapping_dry_run طبق جدول mode-specific برابر not_applicable هستند.
- در mapping_dry_run، کیفیت فنی Inventory/Mapping/Manifest/QA می‌تواند PASS شود؛ target_schema_valid و target_semantic_valid باید not_applicable باشند. اگر بسته خروجی کامل و اجرای mode تمام شده باشد execution.status=completed است؛ conversion_readiness در صورت وجود blocker برابر blocked می‌ماند.
- در schema_valid_conversion، اعتبار Schema و Semantic QA باید واقعاً اجرا و PASS شوند.
- هش هیچ مبدأیی تغییر نکند.
- ارجاع evidence/section شکسته وجود نداشته باشد.
- همه unresolvedها و warningها گزارش شوند.
- هر پایلوت دارای blocker باید conversion_readiness=blocked و acceptance_status غیر از accepted داشته باشد؛ execution.status مستقل و تابع تکمیل فنی همان mode است.

### Gate C — پذیرش مستقل
- بازبینی انسانی JSON v1، Manifest و Conversion QA.
- تعیین تکلیف مستند همه موارد blocking.
- تصویب رجیستری کدها و تصمیم درباره فیلدهای بدون مقصد.
- پذیرش جداگانه هر پایلوت؛ PASS یک پایلوت به دیگری تعمیم داده نمی‌شود.

### توقف فوری
تغییر SHA مبدأ؛ تغییر فایل خارج از staging؛ mapping گمشده؛ تغییر بی‌ردپای null/تعارض/شاهد/ترتیب؛ section یا evidence حدسی؛ ساخت کد تأییدنشده؛ شکست Schema/FormatChecker/Semantic QA؛ یا نقض assertion اختصاصی پایلوت، اجرای تبدیل را فوراً متوقف و مردود می‌کند.

## 10. ریسک‌ها و محدودیت‌ها

| ریسک | کنترل |
|---|---|
| نبود کد مصوب institution/field | blocker؛ ساخت کد حدسی ممنوع |
| ابهام flag دهم/یازدهم P13-EXP | unresolved و توقف |
| ابهام بخش «پایه» P20-HUM | عدم اتصال حدسی و توقف |
| فیلدهای بدون مقصد در Schema v1 | Manifest کامل و تصمیم نسخه‌بندی |
| خلاصه تحلیلگر در source_evidence | ثبت text_kind؛ عدم معرفی به‌عنوان نقل‌قول |
| parsing صفحات با اطمینان متوسط | حفظ متن خام، confidence و warning |
| اختلاف اجرای مجدد | deterministic IDs و اجرای دوگانه |
| تست مصنوعی بدون PDF واقعی | عدم تعمیم به صحت استخراج PDF |

این برنامه صحت استخراج از PDF واقعی، صحت صفحه‌بندی کتاب یا مجوز حقوقی استفاده از سؤال‌ها را اثبات نمی‌کند؛ این موارد ممیزی مستقل می‌خواهند.

## 11. بسته خروجی اجرای آینده

برای هر پایلوت: JSON v1، Mapping Manifest، Conversion QA، گزارش تست با شناسه/نتیجه/شاهد/نسخه ابزار، SHA-256 قبل و بعد مبدأ، و تصمیم مستقل پذیرش/رد/تعلیق. خلاصه کل باید وضعیت چهار پایلوت را جداگانه گزارش کند.

## 12. سابقه اصلاحات ممیزی S5.3-A

| شناسه | اصلاح ثبت‌شده |
|---|---|
| S53-A01 | مسیر سند مرجع Schema v1 Test Plan به `research/konkurstudy/schema/SCHEMA_V1_TEST_PLAN.md` اصلاح شد. |
| S53-A02 | mapping_dry_run از schema_valid_conversion جدا شد؛ نبود کد مصوب، مانع تولید JSON نهایی و عامل blocking است. |
| S53-A03 | Inventory به‌صورت تمام nodeهای موجود JSON، شامل containerها و فرزندان، با pointer یکتا تعریف شد؛ missingها جدا شمرده می‌شوند. |
| S53-A04 | execution.status در Manifest از اعتبار Schema/Semantic QA و از exam.qa تفکیک شد. |
| S53-A05 | شمار آزمون‌های اختصاصی اصلاح شد: ۳۱، نه ۲۸. |

## 13. نتیجه S5.3

S5.3 صرفاً برنامه آزمون را مستند می‌کند:
- Adapter نوشته یا اجرا نشده است.
- JSONهای پایلوت، Schema و Validator تغییر نکرده‌اند.
- PDF یا فایل عملیاتی پردازش نشده است.
- این سند مبنای بازبینی و تصمیم‌گیری برای مرحله بعد است.

گام پیشنهادی بعدی: طرح S5.4 برای تعیین تکلیف رجیستری کدها و آماده‌سازی اجرای کنترل‌شده. اجرای هرگونه پیاده‌سازی یا dry-run نیازمند تأیید صریح جداگانه است. هرگونه پیاده‌سازی یا اجرای S5.4 نیازمند تأیید صریح جداگانه است.


---

## الحاقیه اجرایی S5.5-B — آزمون‌های هم‌نسخه‌شده (نسخه 1.2)

### 1. تفکیک حالت اجرا

- در `mapping_dry_run` فقط Manifest و Conversion QA تولید می‌شوند؛ سند Schema v1 نباید وجود داشته باشد.
- در Dry Run تمام targetها `not_generated` و QA اعتبارسنجی مقصد `not_applicable` هستند.
- `schema_valid_conversion` تنها پس از تصویب Registry و رفع تمام blocking unresolvedها مجاز است.
- تست Dry Run باید عدم وجود فایل مقصد را کنترل کند؛ صرفاً null بودن مسیر کافی نیست.

### 2. آزمون‌های تکمیلی مشترک

| شناسه | سناریو | معیار PASS |
|---|---|---|
| C-23 | ریشه JSON با pointer خالی | دقیقاً یک entry با pointer برابر `""` |
| C-24 | object/array خالی و تو‌در‌تو | هر container و فرزند یک entry مستقل |
| C-25 | کلید دارای `~` یا `/` | RFC 6901 escape دقیق |
| C-26 | ترتیب array و object | array بر اساس index؛ object بر اساس ترتیب lexical تعیین‌شده |
| C-27 | missing expected در برابر null | missing در فهرست جدا؛ null در inventory حاضر |
| C-28 | شمارش Manifest | mapping_count = inventory_count + missing_expected_field_count |
| C-29 | Dry Run output contract | Manifest و QA موجود؛ JSON مقصد تولید نشده |
| C-30 | Rule ID coverage | هر mapping دارای دقیقاً یک Rule ID معتبر |
| C-31 | verification mapping | فقط رشته‌های دقیق جدول؛ هر متن ناشناخته unresolved/blocking |
| C-32 | deterministic evidence IDs | pointer منبع متفاوت => ورودی canonical و شناسه مستقل؛ اجرای مجدد برابر |
| C-33 | deterministic section IDs | شناسه مستقل از ترتیب پیمایش و پایدار در اجرای مجدد |
| C-34 | hash collision guard | collision یا canonical-input mismatch موجب توقف |
| C-35 | destination trace | هر node مقصد در حالت نهایی دارای mapping/rule trace |
| C-36 | no invented missing paths | مسیر غایب خارج از expected-field matrix ثبت missing نشود |

### 3. بردارهای آزمون شناسه

برای generated evidence IDها الگوریتم پایه زیر است؛ section ID از ورودی canonical اختصاصی بخش 5 استفاده می‌کند:
`canonical_input = ["chapalma-adapter-id-v1", entity_type, exam_id, source_json_pointer]`

- JSON serialization: UTF-8، compact، بدون BOM، ensure_ascii=false، Unicode NFC برای رشته‌ها.
- hash: SHA-256.
- قالب: `<prefix>_<64 lowercase hex>`؛ prefix برای evidence برابر `ev1` و برای section برابر `sec1`.
- collision check باید علاوه بر یکتایی hash، canonical input ذخیره‌شده برای هر ID را مقایسه کند.
- evidence pointer به node حامل شاهد اشاره می‌کند: عضو object در آرایه `/exam/source_evidence` یا رشته `/syllabus_rows/*/source_evidence`. pointer propertyهای فرزند object همان evidence ID را به‌عنوان شاهد جدید تولید نمی‌کند.
- section input از anchor pointer/role مطابق Section Mapping Rules ساخته می‌شود؛ قاعده section نسبت به فرمول عمومی entity_type precedence دارد.

### 4. وضعیت آزمون‌ها

C-23 تا C-47 به آزمون‌های مشترک افزوده شدند؛ تعداد تست‌های اختصاصی چهار پایلوت (۳۱) بدون تغییر است. این سند برنامه آزمون است و هیچ‌یک از تست‌های جدید در S5.5-B اجرا نشده‌اند.


### 5. بردارهای آزمون ثابت برای generated IDs

برای evidence:
`canonical_input = ["chapalma-adapter-id-v1","evidence",exam_id,source_json_pointer]`

- `source_json_pointer` مسیر دقیق عضو evidence در آرایه مبدأ است، نه مسیر property آن.
- canonical JSON با UTF-8، compact separators، بدون BOM و Unicode NFC برای رشته‌ها ساخته شود.
- SHA-256 کامل و lowercase استفاده شود؛ شناسه `ev1_<64 hex>`.
- در صورت hash یکسان با canonical input متفاوت، collision و توقف blocking.
- اجرای مجدد برای ورودی/نسخه یکسان باید ID یکسان بسازد.

برای section:
`canonical_input = ["chapalma-adapter-id-v1","section",exam_id,sorted_anchor_pointers,section_role]`
با همان قواعد serialization/hash و شناسه `sec1_<64 hex>`. این تعریف بخش 1.1 در SECTION_MAPPING_RULES مرجع است و بر فرمول عمومی entity_type تقدم دارد.

### 6. آزمون‌های تکمیلی برای Rule و source coverage

| شناسه | سناریو | معیار PASS |
|---|---|---|
| C-37 | همه Rule IDهای ماتریس | هر Rule ID در FIELD_MAPPING_REGISTRY تعریف‌شده و معتبر باشد |
| C-38 | هر مسیر موجود | دقیقاً یک Rule ID و یک mapping مستقل داشته باشد |
| C-39 | evidence array در exam | هر عضو object به evidence مستقل؛ هر property inventory جدا |
| C-40 | source_evidence در syllabus row | کل رشته عیناً حفظ؛ locator از متن جدا نشود مگر grammar مصوب؛ text_kind مشخص و evidence ID pointer-based |
| C-41 | QA مبدأ | تمام nodeهای /qa در Manifest؛ بدون تفسیر به actual distribution |
| C-42 | بخش‌های دارای count/duration | فقط طبق anchor و role مصوب؛ داده ناسازگار blocking |
| C-43 | متن verification چهار پایلوت | هر چهار مقدار سطح آزمون دقیقاً independently_rechecked؛ هیچ‌کدام cross_checked |
| C-44 | confidence چندسطحی آزمون | به high/medium تقلیل داده نشود؛ unresolved طبق قرارداد |


### 7. آزمون‌های نهایی evidence و execution mode

| شناسه | سناریو | معیار PASS |
|---|---|---|
| C-45 | رشته ترکیبی locator/توضیح در syllabus source_evidence | کل مقدار raw_text حفظ؛ locator=null؛ هیچ regex/تقسیم حدسی انجام نشود |
| C-46 | Dry Run mode در Manifest | execution.mode اجباری؛ target.document_status=not_generated؛ target output path null |
| C-47 | text_kind برای تمام evidenceهای پایلوت | خلاصه تحلیلگر به‌عنوان نقل‌قول لفظی علامت‌گذاری نشود |


### 8. آزمون سازگاری بین سندی

| شناسه | سناریو | معیار PASS |
|---|---|---|
| C-48 | P20-EXP: وجود count/duration دهم‌ویازدهم در exam metadata در برابر قاعده section دوازدهم‌محور | تعارض در Manifest به‌صورت unresolved/blocking ثبت شود؛ section دهم/یازدهم حدسی ساخته نشود؛ هیچ فیلدی حذف نشود |


---

## الحاقیه هنجاری S5.5-D — تست وضعیت‌ها و expected paths (نسخه 1.3)

### C-49 تا C-57 — آزمون‌های افزوده

| شناسه | سناریو | معیار PASS |
|---|---|---|
| C-49 | Dry Run کامل همراه unresolved blocking | execution.status=completed، conversion_readiness=blocked، acceptance_status=not_assessed |
| C-50 | Dry Run متوقف‌شده در preflight | execution.status=blocked؛ بسته خروجی ناقص/غایب به‌عنوان completed گزارش نشود |
| C-51 | اعتبارسنجی مقصد در Dry Run | target_schema_valid و target_semantic_valid دقیقاً not_applicable؛ نه null و نه not_run |
| C-52 | عدم تولید JSON مقصد | فایل مقصد واقعاً در staging وجود نداشته باشد؛ output_path=null و document_status=not_generated |
| C-53 | expected path غایب با status=required | دقیقاً یک missing_expected_fields entry و یک mapping مرتبط تولید شود |
| C-54 | path غایب با status=optional یا not_applicable | missing_expected_fields تولید نشود |
| C-55 | path غایب با status=not_established | missing جعل نشود؛ unresolved expectation_policy با impact=blocking ثبت شود |
| C-56 | کامل بودن design_provenance | دقیقاً یک رکورد برای هر 10 document_id الزامی؛ path/version/Git Blob SHA معتبر و غیرخالی؛ schema_id و schema_version مقصد ثبت؛ SHAها با baseline همان اجرا برابر | 
| C-57 | Rule مسیر غایب required | missing mapping باید از `GENERIC-MISSING-EXPECTED-001` استفاده کند؛ Rule تبدیل مقدار مسیر حاضر نباید به‌جای آن استفاده شود |

### نسخه‌های سند در اجرای آزمون

Test Report باید نسخه و Blob SHA تمام اسناد فهرست‌شده در الحاقیه S5.5-D قرارداد Adapter را ثبت کند. تغییر هرکدام بین دو اجرا، اجرای تکرارپذیری را نامعتبر می‌کند مگر نسخه‌ها صریحاً ثابت شده باشند.


---

## الحاقیه هنجاری S5.6-C — دامنه modeها، محیط و staging (نسخه 1.5)

این الحاقیه در هر تعارض بر معیارهای قدیمی‌تر همین Test Plan تقدم دارد.

### 1. دامنه آزمون‌های C-05، C-10، C-15، C-16 و C-17

| شناسه | در `mapping_dry_run` | در `schema_valid_conversion` |
|---|---|---|
| C-05 | حفظ نوع و مقدار null در منبع، Inventory و Manifest؛ بدون نیاز به target | همان کنترل، به‌علاوه تطبیق مقدار مقصد با Rule |
| C-10 | ردیابی هر node موجود به mapping_id و Rule ID؛ چون مقصد تولید نمی‌شود، target trace برابر not_applicable است | هر node مقصد تولیدشده باید به mapping_id و Rule ID ردیابی شود |
| C-15 | بررسی شود که منبع داده توزیع واقعی تولید نکرده و Dry Run نیز مقصدی برای آن نمی‌سازد؛ مقدار target اعتبارسنجی نمی‌شود | آرایه actual_paper_distribution مقصد باید فقط بر اساس شاهد دفترچه واقعی پر شود؛ برای چهار پایلوت فعلی خالی بماند |
| C-16 | اعتبارسنجی ساختاری Manifest، Conversion QA و Test Report؛ اعتبار Schema مقصد دقیقاً not_applicable | JSON مقصد با Draft 2020-12 و FormatChecker فعال اعتبارسنجی شود |
| C-17 | Semantic QA منبع/نگاشت، Inventory، unresolvedها و روابط موجود در Manifest اجرا شود؛ Semantic QA مقصد not_applicable | Semantic QA مقصد و ارجاع‌های مقصد پس از تولید JSON واقعاً اجرا شود |

`target_schema_valid` و `target_semantic_valid` در Dry Run دقیقاً `not_applicable` باقی می‌مانند. این مقدار نباید PASS تلقی شود. اجرای Semantic QA روی خود Manifest و داده مبدأ همچنان الزامی است و وضعیت آن باید در فیلدهای مستقل Conversion QA گزارش شود.

### 2. آزمون‌های تکمیلی مشترک C-58 تا C-63

| شناسه | سناریو | معیار PASS |
|---|---|---|
| C-58 | اعتبار enum دسته‌بندی unresolved | تمام categoryها عضو enum نسخه 1.3 Manifest Spec باشند؛ `expectation_policy` پذیرفته و category ناشناخته رد شود |
| C-59 | جداسازی دامنه modeها | C-05/C-10/C-15/C-16/C-17 مطابق جدول بخش 1 اجرا شوند؛ Dry Run هیچ اعتبار Schema/Semantic مقصد را PASS گزارش نکند |
| C-60 | staging خارج از مخزن و منابع اصلی | مسیر اجرای جدید در ریشه staging مصوب باشد؛ فایل‌های ورودی فقط‌خواندنی؛ هیچ نوشتن خارج از staging انجام نشود |
| C-61 | preflight محیط Python | Python دقیقاً 3.11.9 و چهار بسته با نسخه‌های pin شده import شوند؛ هر اختلاف بدون نصب/تغییر خودکار، preflight را blocked کند |
| C-62 | نسخه‌های هم‌تراز provenance | Contract=1.3-draft، Manifest Spec=1.3-draft و Test Plan=1.5-draft؛ نسخه و Blob SHA تمام ده مرجع از یک commit مبنا ثبت و تطبیق شوند |
| C-63 | عدم overwrite و عدم reuse staging | اگر مسیر conversion_id از قبل وجود دارد، اجرا پیش از نوشتن متوقف شود؛ هیچ فایل قبلی حذف یا بازنویسی نشود |
| C-64 | تفکیک QA Manifest/Source/Target | `manifest_structural_valid`، `source_mapping_semantic_valid` و `manifest_reference_integrity_valid` واقعاً اجرا شوند؛ در Dry Run دو فیلد target دقیقاً `not_applicable` باشند؛ هیچ وضعیت مقصد PASS جعل نشود |

### 3. مسیر staging و محیط مرجع

- مسیر واحد: `%TEMP%\\chapalma-adapter-v1-staging\\<exam_id>\\<conversion_id>\\`.
- هر اجرا پوشه تازه و غیرموجود دارد؛ reuse، overwrite و پاک‌سازی پوشه قبلی ممنوع است.
- فقط Manifest، Conversion QA، Test Report و logهای همان اجرا در پوشه staging مجازند؛ JSON مقصد در Dry Run ممنوع است.
- Python مرجع `3.11.9` است.
- Adapter runtime فقط از Standard Library استفاده می‌کند.
- وابستگی‌های تست دقیقاً مطابق `research/konkurstudy/tests/schema-v1/requirements-test.txt` هستند: jsonschema 4.26.0، pytest 9.2.0، rfc3987 1.3.8 و rfc3339-validator 0.1.4.
- نصب خودکار، ارتقا، fallback به interpreter دیگر یا تغییر venv ممنوع است؛ اختلاف نسخه preflight را blocked می‌کند.

### 4. به‌روزرسانی Gateها

- Gate A برای mapping_dry_run باید انطباق نسخه‌ها، ده مرجع provenance، preflight محیط، staging تازه و اجرای آزمون‌های مرتبط را بررسی کند. تصویب Registry برای اجرای فنی Dry Run لازم نیست؛ همچنان blocker مربوط به readiness باقی می‌ماند.
- Gate B برای mapping_dry_run شامل C-01 تا C-64، تمام 31 آزمون اختصاصی چهار پایلوت و 12 Mutation است؛ آزمون‌های مقصدی فقط در mode تبدیل نهایی قابل PASS هستند و در Dry Run باید not_applicable گزارش شوند.
- Gate B برای schema_valid_conversion علاوه بر موارد مشترک، اعتبار Schema و Semantic مقصد را واقعاً اجرا می‌کند.
- Gate C و پذیرش مستقل همچنان جداگانه‌اند؛ عبور Gate B مجوز پذیرش یا استخراج انبوه نیست.

### 5. مرز مجوز

این الحاقیه فقط Test Plan را تکمیل می‌کند. اجرای تست‌ها، ساخت محیط، نصب بسته، نوشتن Adapter یا اجرای mapping_dry_run همچنان نیازمند تأیید صریح جداگانه کاربر است.


### 6. نام‌های الزامی QA در هر دو mode

Test Report باید عیناً این فیلدها را گزارش کند:
- `manifest_structural_valid`
- `source_mapping_semantic_valid`
- `manifest_reference_integrity_valid`
- `target_schema_valid`
- `target_semantic_valid`

سه فیلد اول در هر دو mode آزموده می‌شوند. دو فیلد target در `mapping_dry_run` دقیقاً `not_applicable` هستند و در `schema_valid_conversion` فقط پس از تولید مقصد و اجرای واقعی اعتبارسنجی می‌توانند pass/fail شوند. C-64 این جداسازی را کنترل می‌کند.
