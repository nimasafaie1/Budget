# رجیستری نگاشت فیلدها — Pilot v0.1 به Schema v1

وضعیت: طراحی هم‌تراز‌شده S5.5-D؛ Adapter هنوز پیاده‌سازی یا اجرا نشده است.
نسخه رجیستری: 1.1-draft
دامنه: چهار پایلوت قلم‌چی موجود در شاخه پژوهشی.
مرجع مقصد: `research/konkurstudy/schema/exam.schema.json`

## 1. اصول الزام‌آور

1. مقدار مبدأ عیناً در Mapping Manifest ثبت می‌شود؛ نرمال‌سازی هرگز مقدار اصلی را جایگزین نمی‌کند.
2. هر JSON Pointer مبدأ باید دقیقاً یک وضعیت ثبت‌شده داشته باشد: copied، normalized، mapped، unmapped، ambiguous یا not_applicable.
3. `null`، رشته خالی، صفر و نبودن کلید چهار وضعیت متفاوت‌اند و نباید یکی تلقی شوند.
4. کد مؤسسه و رشته فقط از رجیستری مصوب قابل انتخاب است. در نسخه فعلی هیچ کد مصوبی برای این پایلوت‌ها ثبت نشده؛ بنابراین تبدیل نهایی تا تصویب کدها متوقف است.
5. این سند هیچ مقدار محتوایی تازه‌ای برای آزمون‌ها تولید نمی‌کند.

## 2. رجیستری وضعیت کدها

| دامنه | نام مبدأ | وضعیت کد | قاعده |
|---|---|---|---|
| institution | قلم‌چی | unassigned | کد تا تصویب رجیستری سازمانی تعیین نشود |
| field | تجربی | unassigned | کد تا تصویب رجیستری رشته تعیین نشود |
| field | ریاضی | unassigned | کد تا تصویب رجیستری رشته تعیین نشود |
| field | انسانی | unassigned | کد تا تصویب رجیستری رشته تعیین نشود |

نام فارسی عیناً در `name` حفظ می‌شود. هیچ transliteration یا کد حدسی مجاز نیست.

## 3. نگاشت فراداده آزمون

| JSON Pointer مبدأ | مقصد v1 | قاعده | وضعیت/محدودیت |
|---|---|---|---|
| `/schema_version` | `/schema_version` | پس از تکمیل تبدیل، مقدار ثابت `1.0.0` | mapped؛ نسخه Adapter در Manifest |
| `/exam/exam_id` | `/exam/exam_id` | عیناً | copied |
| `/exam/institution` | `/exam/institution/name` | عیناً | copied؛ code تا رجیستری مصوب مانع نهایی است |
| `/exam/grade` | `/exam/grade` | واژه دقیق دهم/یازدهم/دوازدهم به 10/11/12 | mapped؛ هر مقدار دیگر توقف |
| `/exam/field` | `/exam/field/name` | عیناً | copied؛ code تا رجیستری مصوب مانع نهایی است |
| `/exam/academic_year` | `/exam/academic_year` | تبدیل رقم فارسی به ASCII و یکسان‌سازی جداکننده فقط با ثبت source_value | normalized |
| `/exam/exam_date_fa` | همان | عیناً | copied |
| `/exam/exam_date_iso` | همان | null عیناً؛ مقدار غیرnull فقط پس از اعتبارسنجی تقویمی | copied/validated |
| `/exam/exam_title` | همان | عیناً | copied |
| `/exam/exam_type` | همان | مقدار موجود؛ فقدان کلید به null | copied |
| `/exam/exam_theme` | همان | مقدار موجود؛ فقدان کلید به null | copied |
| `/exam/detail_url` | همان | عیناً و اعتبارسنجی URI | copied |
| `/exam/source_index_url` | همان | عیناً؛ فقدان به null | copied |
| `/exam/confidence` | confidence و confidence_reason | فقط نگاشت واژه قطعی؛ متن چندسطحی به unknown | mapped/ambiguous |
| `/exam/verification_status` | verification_status | فقط با قاعده صریح بخش 7 | mapped/ambiguous |
| `/exam/source_claimed_origin` | بدون مقصد در v1 | حفظ در Manifest و گزارش QA | unmapped؛ مانع حذف بی‌ردپا نیست |
| `/exam/delivery_mode` | بدون مقصد در v1 | حفظ در Manifest | unmapped |
| `/exam/grade12_question_count_announced` | section متناظر | طبق Section Mapping Rules | mapped فقط با section قطعی |
| `/exam/grade12_duration_minutes` | section متناظر | فقط به section دوازدهم | mapped فقط با section قطعی |
| `/exam/total_exam_duration_minutes` | بدون مقصد در v1 | به duration هیچ section نسبت داده نشود | unmapped |
| سایر فیلدهای اختصاصی آزمون | بدون مقصد در v1 | حفظ کامل در Manifest | unmapped یا not_applicable با دلیل |

## 4. نگاشت ردیف‌های بودجه‌بندی

| JSON Pointer مبدأ | مقصد v1 | قاعده |
|---|---|---|
| `/syllabus_rows/i/syllabus_row_id` | همان | عیناً |
| `/syllabus_rows/i/subject` | همان | عیناً؛ نام درس نرمال‌سازی یا با رشته جایگزین نشود |
| `/syllabus_rows/i/book_or_course` | همان | عیناً؛ فقدان/null به null |
| `/syllabus_rows/i/topic` | همان | عیناً |
| `/syllabus_rows/i/subtopic` | همان | عیناً؛ حتی اگر مشکوک یا نامتناسب باشد |
| `/syllabus_rows/i/page_ranges` | همان | آرایه و ترتیب بازه‌ها عیناً؛ کنترل start/end در Semantic QA |
| `/syllabus_rows/i/page_range_source_text` | همان | عیناً |
| `/syllabus_rows/i/announced_question_count` | همان | عدد عیناً؛ null همچنان null |
| `/syllabus_rows/i/syllabus_scope_type` | `scope_type` | فقط نگاشت قطعی طبق جدول زیر |
| `/syllabus_rows/i/source_evidence` | evidence و evidence_ids | تبدیل به evidence مستقل؛ متن خلاصه، نقل‌قول لفظی تلقی نشود |
| `/syllabus_rows/i/confidence` | confidence و confidence_reason | نگاشت دقیق زیاد/متوسط/کم؛ بقیه unknown |
| `/syllabus_rows/i/verification_status` | confidence_reason یا Manifest | متن آزاد به وضعیت enum ارتقا داده نشود مگر قاعده صریح |

### نگاشت scope

| مقدار مبدأ | مقصد |
|---|---|
| «اختیاری در بخش دوازدهم» | optional |
| «در بخش دوازدهم؛ اختیاری بودن تصریح نشده» | unknown |
| هر عبارت صریح و بی‌ابهام درباره اجباری بودن همان ردیف | mandatory |
| بیان صریح انتخاب بین چند دامنه | alternative، فقط اگر معنای آن دقیقاً همین باشد |
| هر عبارت ترکیبی یا مبهم | unknown + issue |

نبود واژه «اختیاری» دلیل mandatory بودن نیست.

## 5. نگاشت شواهد

- هر عضو `exam.source_evidence[]` و هر `syllabus_rows[i].source_evidence` به یک evidence مستقل تبدیل شود.
- قاعده شناسه ترتیبی منسوخ است؛ شناسه evidence فقط با canonical input pointer-based بخش 7.3 ساخته شود.
- `source_type` برای شاهد صفحه جزئیات `detail_page` است، مگر نوع دیگری صریحاً اثبات شده باشد.
- `source_url` از URL صفحه جزئیات یا URL صریح منبع مربوط می‌آید؛ URL حدسی ممنوع.
- `locator` محدوده خط/صفحه عیناً حفظ می‌شود. اگر مبدأ locator ندارد، null.
- `raw_text` دقیقاً متن ذخیره‌شده در JSON مبدأ است. اگر آن متن خلاصه تحلیلگر است، در Manifest با `text_kind=analyst_summary` علامت‌گذاری شود؛ Schema v1 فعلی این تمایز را در خود evidence نمایش نمی‌دهد.
- `extraction_method` و `observed_at` فقط با شاهد موجود پر شوند؛ در غیر این صورت null.

## 6. QA و تفکیک بودجه‌بندی از توزیع واقعی

- `actual_paper_distribution` برای این چهار پایلوت آرایه خالی می‌ماند؛ زیرا دفترچه واقعی در داده‌های این پایلوت‌ها بررسی نشده است.
- `actual_distribution_status=not_available` فقط وقتی مستند است که منبع واقعی در دسترس نباشد؛ در غیر این صورت `not_checked`.
- `count_status` از عدد سربرگ section و مجموع ردیف‌های مرتبط محاسبه می‌شود؛ هیچ مقدار مفقودی صفر نیست.
- 80 در برابر 90 در پایلوت ۱۳ آذر باید mismatch باقی بماند.
- انسانی ۲۰ آذر با countهای ردیفی null باید incomplete باقی بماند.
- سایر وضعیت‌ها طبق شواهد و قواعد معنایی محاسبه می‌شوند؛ Adapter حق حل تعارض ندارد.

## 7. confidence و verification

### confidence
- «زیاد» یا «بالا» به high.
- «متوسط» به medium.
- «کم» به low.
- فقدان، عبارت چندسطحی، یا اطمینان غیرقابل تقلیل به یک سطح واحد به unknown.
- متن کامل دلیل/سطح‌بندی در confidence_reason و Manifest حفظ شود.
- سطح اطمینان آزمون از سطح اطمینان هر ردیف مستقل است.

### verification_status
- not_checked: هیچ بررسی منبعی ثبت نشده.
- source_observed: منبع یک بار مشاهده شده یا فقط شاهد منبع ثبت شده.
- independently_rechecked: دو بازخوانی مستقل و صریح از همان منبع ثبت شده؛ این وضعیت به معنی cross-check با منبع دوم نیست.
- cross_checked: فقط تطبیق واقعی با منبع مستقل دوم؛ بازخوانی دوباره همان صفحه کافی نیست.
- conflicting: تعارض صریح و حل‌نشده در شواهد.
- اگر متن آزاد مبدأ به یکی از این معانی با اطمینان قابل نگاشت نباشد، unknown در Manifest ثبت و مقدار مقصد محافظه‌کارانه انتخاب شود؛ ارتقای وضعیت ممنوع.

## 8. فیلدهای فاقد مقصد

فیلدهای فاقد مقصد در v1 نباید حذف شوند. آن‌ها در Manifest با JSON Pointer، مقدار دقیق، وضعیت unmapped و علت ثبت می‌شوند. اگر فیلد برای تفسیر صحیح آزمون حیاتی باشد یا نبود مقصد موجب از دست رفتن معنای لازم شود، خروجی تبدیل نهایی متوقف می‌شود تا تصمیم نسخه‌بندی یا تصمیم انسانی گرفته شود.

## 9. موارد توقف

- institution/field code در رجیستری مصوب وجود ندارد.
- section یا رابطه syllabus row با section قابل تعیین نیست.
- داده مبدأ نامعتبر یا نسخه آن خارج از allowlist است.
- یک فیلد مبدأ در Manifest حساب نشده است.
- یک تبدیل enum یا تاریخ مبهم است و مقصد فعلی قادر به حفظ معنا نیست.
- فیلد ضروری مقصد بدون شاهد قابل ساخت نیست.

## 10. معیار پذیرش

تمام فیلدهای مبدأ حسابرسی‌پذیر؛ هیچ null/تعارضی اصلاح نشده؛ تمام ارجاعات معتبر؛ خروجی Schema و Semantic QA موفق؛ هش مبدأ قبل و بعد ثابت؛ و تمام موارد unmapped/ambiguous در گزارش آشکار باشند. عبور این معیارها هنوز جایگزین بررسی PDF واقعی نیست.


---

## الحاقیه اجرایی S5.5-B — شناسه قواعد و نگاشت وضعیت راستی‌آزمایی (نسخه 1.1)

### 1. قرارداد شناسه Rule

شناسه Ruleها در این سند پایدار، یکتا و case-sensitive هستند. هر mapping باید دقیقاً یک rule ID داشته باشد. Rule IDها با تغییر توضیح، تا وقتی معنا و رفتار قاعده عوض نشده، ثابت می‌مانند؛ تغییر رفتار مستلزم شناسه جدید و ارتقای نسخه رجیستری است.

| Rule ID | دامنه مسیر/مفهوم | رفتار |
|---|---|---|
| `ROOT-SCHEMA-VERSION-001` | `/schema_version` | تولید نسخه ثابت مقصد فقط در حالت schema_valid_conversion؛ Dry Run بدون target |
| `EXAM-ID-COPY-001` | `/exam/exam_id` | کپی دقیق |
| `EXAM-INSTITUTION-RESOLVE-001` | `/exam/institution` | exact Registry resolve؛ تا approved نبودن blocking |
| `EXAM-GRADE-EXACT-001` | `/exam/grade` | فقط واژه‌های دقیق پایه مصوب به 10/11/12؛ غیر از آن blocking |
| `EXAM-FIELD-RESOLVE-001` | `/exam/field` | exact Registry resolve؛ تا approved نبودن blocking |
| `EXAM-ACADEMIC-YEAR-NORM-001` | `/exam/academic_year` | تبدیل رقم/جداکننده فقط طبق قاعده ثبت‌شده و حفظ source_value |
| `EXAM-DATE-FA-COPY-001` | `/exam/exam_date_fa` | کپی دقیق |
| `EXAM-DATE-ISO-VALIDATE-001` | `/exam/exam_date_iso` | null حفظ؛ non-null فقط با اعتبارسنجی تقویمی |
| `EXAM-TITLE-COPY-001` | `/exam/exam_title` | کپی دقیق |
| `EXAM-TYPE-COPY-001` | `/exam/exam_type` | مقدار موجود کپی؛ missing فقط طبق expected-field matrix |
| `EXAM-THEME-COPY-001` | `/exam/exam_theme` | مقدار موجود کپی؛ missing فقط طبق expected-field matrix |
| `EXAM-URL-VALIDATE-001` | `/exam/detail_url`, `/exam/source_index_url` | مقدار دقیق و اعتبارسنجی URI؛ missing/null تفکیک شود |
| `EXAM-CONFIDENCE-EXACT-001` | `/exam/confidence` | نگاشت فقط اگر کل متن دقیقاً یک سطح مصوب را نشان دهد؛ متن چندسطحی unknown در Manifest و unresolved |
| `EXAM-VERIFICATION-EXACT-001` | `/exam/verification_status` | فقط جدول تصمیم بخش 2؛ متن ناشناخته unresolved و blocking |
| `EXAM-UNMAPPED-001` | فیلدهای فراداده فاقد مقصد، مانند delivery_mode و total duration | حفظ کامل در Manifest با دلیل؛ critical بودن به unresolved جداگانه ارزیابی شود |
| `SYLLABUS-ROW-ID-COPY-001` | `/syllabus_rows/*/syllabus_row_id` | کپی دقیق |
| `SYLLABUS-SUBJECT-COPY-001` | `/syllabus_rows/*/subject` | کپی دقیق؛ درس با field اشتباه نشود |
| `SYLLABUS-BOOK-COPY-001` | `/syllabus_rows/*/book_or_course` | کپی دقیق؛ null حفظ |
| `SYLLABUS-TOPIC-COPY-001` | topic و subtopic | کپی دقیق؛ مقدار مشکوک اصلاح نشود |
| `SYLLABUS-PAGES-COPY-001` | page_ranges و page_range_source_text | کپی دقیق؛ اعتبار معنایی جداگانه |
| `SYLLABUS-COUNT-COPY-001` | announced_question_count | عدد/null عیناً؛ null صفر نیست |
| `SYLLABUS-SCOPE-EXACT-001` | syllabus_scope_type | فقط عبارت‌های دقیق جدول scope؛ سایر موارد unknown/unresolved |
| `SYLLABUS-EVIDENCE-EXPAND-001` | source_evidence در ردیف | تبدیل هر شاهد مستقل با حفظ text_kind |
| `SYLLABUS-CONFIDENCE-EXACT-001` | confidence در ردیف | فقط نگاشت قطعی؛ متن چندسطحی unresolved |
| `SYLLABUS-VERIFICATION-PRESERVE-001` | verification_status در ردیف | متن خام حفظ در Manifest؛ وضعیت ردیف از آن ارتقا داده نشود |
| `EVIDENCE-EXPAND-001` | هر عضو source_evidence | یک evidence مستقل؛ خلاصه تحلیلگر نقل‌قول نیست |
| `QA-PRESERVE-001` | `/qa` و تمام فرزندان | در Manifest حسابرسی شود؛ داده‌های QA مبدأ به‌عنوان evidence یا توزیع واقعی بازتفسیر نشوند |
| `GENERIC-STRUCTURAL-001` | object/array container | mapping ساختاری؛ در Dry Run بدون target |
| `GENERIC-UNMAPPED-001` | هر مسیر فاقد قاعده اختصاصی | unmapped با مقدار کامل و دلیل؛ در صورت اثر بر معنا unresolved |
| `GENERIC-MISSING-EXPECTED-001` | مسیر مورد انتظار غایب در ماتریس | missing مستقل، بدون source_value و بدون تبدیل به null |

Rule IDهای فوق برای اجرای ماشینی‌اند. wildcard به معنی تطبیق مسیر ساختاری مطابق الگوی ثبت‌شده است؛ رشته واقعی pointer همچنان در Manifest حفظ می‌شود.

### 2. جدول تصمیم verification_status سطح آزمون

نگاشت فقط با تطبیق عبارت کامل و شناخته‌شده انجام می‌شود؛ جست‌وجوی کلمه‌ای یا استنباط معنایی آزاد ممنوع است.

| متن دقیق/الگوی دقیق مبدأ شناخته‌شده | مقصد |
|---|---|
| `source page reopened independently; internal consistency issue remains unresolved` | independently_rechecked |
| `صفحه از لینک فهرست مرکزی باز و سپس با URL مستقیم بار دوم بازخوانی شد؛ متن خطوط کلیدی یکسان بود.` | independently_rechecked |
| `صفحه در دو بازخوانی مستقل (بازکردن از فهرست و بازکردن مستقیم URL) بررسی شد؛ متن خطوط کلیدی یکسان بود.` | independently_rechecked |
| `صفحه از لینک فهرست مرکزی باز و سپس با URL مستقیم بار دوم بازخوانی شد؛ متن خطوط کلیدی یکسان بود.` | independently_rechecked |
| `detail page opened twice independently; visible text matched` | independently_rechecked |
| `source page observed` | source_observed |
| `not checked` | not_checked |
| `conflicting evidence` | conflicting |

این جدول فقط رشته‌های دقیق را پوشش می‌دهد. رشته‌های طولانی‌تر/دیگر پایلوت‌ها که هنوز در جدول نیستند، حتی اگر ظاهراً مشابه باشند، به‌صورت خودکار نگاشت نمی‌شوند؛ Dry Run باید آن‌ها را `unresolved` با impact=blocking گزارش کند. نگاشت ردیفی syllabus verification همچنان فقط متن خام در Manifest است و وضعیت سطح آزمون را تغییر نمی‌دهد.

### 3. قواعد عمومی فیلدهای تو‌در‌تو

- فرزندان آرایه‌های evidence با Rule ID اختصاصی `EVIDENCE-EXPAND-001` نگاشت می‌شوند؛ هر property فرزند نیز در inventory مستقل است و mapping مربوط به property از Rule IDهای `EVIDENCE-PROPERTY-001` استفاده می‌کند.
- فرزندان `qa` با `QA-PRESERVE-001` پوشش داده می‌شوند.
- فرزندان `notes` و سایر آرایه/آبجکت‌های فاقد مقصد با `GENERIC-UNMAPPED-001` ثبت می‌شوند؛ هر child node نیز entry مستقل دارد.
- هر pointer که در این جدول یا ماتریس پوشش صریحاً قابل طبقه‌بندی نباشد، باید با `GENERIC-UNMAPPED-001` ثبت و از نظر blocking بودن ارزیابی شود؛ قاعده نباید بی‌صدا حذف شود.


### 4. تکمیل Rule IDهای ارجاع‌شده در ماتریس پوشش

| Rule ID | مسیر | رفتار |
|---|---|---|
| `EVIDENCE-PROPERTY-001` | `/exam/source_evidence/*/{lines,text}` | مقدار خام property عیناً در Manifest؛ نوع text خلاصه/نقل‌قول جداگانه ثبت شود |
| `SYLLABUS-EVIDENCE-LOCATOR-001` | `/syllabus_rows/*/source_evidence` | رشته locator/متن خام حفظ؛ evidence_id فقط با قاعده pointer-based و text_kind صریح تولید شود |
| `EXAM-SECTION-ATTRIBUTES-001` | count/duration/mandatory/optional/scope مربوط به بخش‌ها | فقط طبق SECTION_MAPPING_RULES؛ اتصال مبهم unresolved و blocking |
| `EXAM-UNMAPPED-001` | فراداده فاقد مقصد، مانند notes، temporal_status و total duration | هر node در Manifest حفظ؛ فرزندان نیز inventory مستقل دارند |

Container آرایه `/exam/source_evidence` و containerهای مشابه Rule ساختاری `GENERIC-STRUCTURAL-001` می‌گیرند؛ خود عضو evidence با `EVIDENCE-EXPAND-001` و propertyهایش با `EVIDENCE-PROPERTY-001` ثبت می‌شوند.

### 5. تکمیل جدول verification_status برای چهار پایلوت

چهار مقدار واقعی سطح آزمون در ماتریس پوشش، به‌صورت دقیق و نه fuzzy، در این جدول آمده‌اند:

| مقدار دقیق | مقصد |
|---|---|
| `source page reopened independently; internal consistency issue remains unresolved` | independently_rechecked |
| `صفحه در دو بازخوانی مستقل (بازکردن از فهرست و بازکردن مستقیم URL) بررسی شد؛ متن خطوط کلیدی یکسان بود.` | independently_rechecked |
| `صفحه از لینک فهرست مرکزی باز و سپس با URL مستقیم بار دوم بازخوانی شد؛ متن خطوط کلیدی یکسان بود.` | independently_rechecked |
| `detail page opened twice independently; visible text matched` | independently_rechecked |

این‌ها بازخوانی مستقل همان صفحه/منبع‌اند؛ هیچ‌کدام cross_checked نیستند. متن‌های verification_status در syllabus rowها فقط در Manifest حفظ می‌شوند و enum سطح آزمون را تعیین نمی‌کنند.

### 6. قاعده نگاشت confidence سطح آزمون

در چهار پایلوت، confidence سطح آزمون متن چندسطحی دارد (مثلاً اطمینان زیاد به فراداده و متوسط به تجزیه صفحه). این متن‌ها به high یا medium تقلیل داده نمی‌شوند. مقصد confidence برابر unknown فقط در صورت وجود دلیل صریح و غیرمبهم؛ تا زمانی که قرارداد مقصد اجازه حفظ چندسطحی ندهد، این مسیر در Dry Run unresolved با impact=blocking است. confidence_reason و متن خام کامل در Manifest حفظ شوند.


### 7. تقدم الگوریتم شناسه evidence

قاعده قدیمی بخش 5 که شناسه را بر اساس شماره ترتیبی توصیف می‌کرد، با این بند جایگزین می‌شود: شناسه evidence فقط از pointer دقیق عضو آرایه evidence ساخته می‌شود؛ ترتیب پیمایش یا شماره ترتیبی مستقل ورودی الگوریتم نیست.

`canonical_input = ["chapalma-adapter-id-v1","evidence",exam_id,source_json_pointer]`

Serialization برابر JSON compact با UTF-8، بدون BOM و رشته‌های Unicode NFC است. Hash کامل SHA-256 و شناسه `ev1_<64 lowercase hex>` خواهد بود. source_json_pointer به عضو evidence اشاره می‌کند، نه propertyهای آن. الگوریتم و canonical input در generated_identifiers ذخیره می‌شوند. collision یا canonical-input mismatch موجب توقف blocking است.


---

## الحاقیه هنجاری S5.5-D — رفع قواعد منسوخ و نسخه 1.1

این الحاقیه متن‌های متعارض قدیمی‌تر را supersede می‌کند.

### 1. قاعده نهایی evidence ID

هر عبارت قدیمی این سند که شناسه evidence را با شماره ترتیبی، ترتیب پیمایش یا نوع شاهد تولید می‌کند، **منسوخ و فاقد اعتبار اجرایی** است.

قاعده یگانه:
`canonical_input = ["chapalma-adapter-id-v1","evidence",exam_id,source_json_pointer]`

- JSON serialization فشرده، UTF-8، بدون BOM و رشته‌های Unicode NFC.
- SHA-256 کامل lowercase.
- قالب ID: `ev1_<64 lowercase hex>`.
- pointer به node حامل evidence اشاره می‌کند، نه propertyهای آن.
- ورودی canonical و الگوریتم در generated_identifiers ثبت می‌شود.
- collision یا canonical-input mismatch برابر blocker است.

### 2. تقدم نگاشت confidence و verification

هر قاعده قدیمی که confidence چندسطحی سطح آزمون را به high یا medium تقلیل می‌دهد، برای این چهار پایلوت superseded است. confidence چندسطحی سطح آزمون در Manifest عیناً حفظ و unresolved/blocking می‌شود تا تصمیم مقصد تصویب شود.

هر نگاشت verification فقط مطابق جدول exact-match بخش 2 الحاقیه S5.5-B و تکمیل آن در همین سند مجاز است. بازخوانی مستقل همان صفحه هرگز cross_checked نیست. verification سطح syllabus row فقط raw text در Manifest می‌ماند و enum سطح آزمون را تعیین نمی‌کند.

### 3. نسخه و تقدم

نسخه جاری این سند `1.1-draft` است. در صورت تعارض با متن‌های قبلی، این الحاقیه و جدول Rule IDهای بخش 1 الحاقیه S5.5-B مرجع‌اند. Rule behavior بدون ارتقای نسخه و ثبت Rule ID جدید تغییر نمی‌کند.
