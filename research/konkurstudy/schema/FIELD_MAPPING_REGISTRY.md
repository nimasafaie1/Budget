# رجیستری نگاشت فیلدها — Pilot v0.1 به Schema v1

وضعیت: طراحی S5.2؛ قواعد زیر برای پیاده‌سازی آینده‌اند و هنوز Adapter اجرا نشده است.
نسخه رجیستری: 1.0-draft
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
- `evidence_id` پایدار و یکتا از شناسه آزمون، نوع شاهد و شماره ترتیبی ساخته شود؛ شناسه تولیدی باید در Manifest ثبت شود.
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
