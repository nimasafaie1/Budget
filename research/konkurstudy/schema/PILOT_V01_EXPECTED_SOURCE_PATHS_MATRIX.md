# ماتریس انتظار مسیرهای منبع — چهار پایلوت v0.1

- نسخه: 1.0.1
- وضعیت: baseline محافظه‌کارانه؛ هیچ مسیر غایبی بدون سند منبع، required اعلام نشده است.
- دامنه: چهار JSON پایلوت allowlist؛ فقط خواندن.
- مکمل: `PILOT_V01_FIELD_COVERAGE_MATRIX.md`.

## هدف و اصل ایمنی

این ماتریس حضور هر الگوی JSON Pointer را به تفکیک پایلوت ثبت می‌کند و انتظار درباره مسیرهای غایب را از مشاهده صرف جدا نگه می‌دارد. وجود مسیر در یک پایلوت، به‌تنهایی اثبات نمی‌کند که همان مسیر در پایلوت دیگر required است؛ غیبت نیز به‌تنهایی اثبات‌کننده optional یا not_applicable بودن نیست.

## وضعیت‌ها

- `present`: الگو حداقل یک‌بار در JSON همان پایلوت مشاهده شده است؛ تمام nodeهای واقعی با pointer دقیق وارد source_inventory می‌شوند.
- `required`: قرارداد معتبر و نسخه‌دار Pilot v0.1 صریحاً وجود مسیر را برای آن پایلوت الزامی کرده است؛ فقط غیبت این مسیر missing_expected است.
- `optional`: قرارداد معتبر صریحاً می‌گوید مسیر می‌تواند غایب باشد؛ غیبت missing نیست.
- `not_applicable`: قرارداد معتبر صریحاً عدم کاربرد مسیر را برای variant مشخص کرده است؛ غیبت missing نیست.
- `not_established`: شواهد موجود برای تعیین required/optional/not_applicable کافی نیست؛ غیبت نباید به missing تبدیل شود و باید unresolved از نوع expectation_policy با impact=blocking برای ادعای completeness ثبت شود.

در این نسخه، مسیرهای مشاهده‌شده با `present` و مسیرهای غایب با `not_established` ثبت می‌شوند. هیچ مسیر غایبی به‌صورت حدسی required، optional یا not_applicable اعلام نشده است.

## تفسیر Rule ID در ماتریس

ستون `Rule ID` در جدول زیر، Rule مربوط به نگاشت node در حالت `present` است و به‌تنهایی Rule مسیر غایب را تعیین نمی‌کند. اگر در نسخه آینده و بر اساس سند معتبر، یک مسیر برای پایلوت مشخص `required` شود و در منبع غایب باشد، رکورد آن در `missing_expected_fields` باید از Rule مستقل `GENERIC-MISSING-EXPECTED-001` در `FIELD_MAPPING_REGISTRY.md` استفاده کند. Rule مسیر حاضر هرگز جایگزین Rule مسیر غایب نیست.

در نسخه 1.0.1 هیچ مسیر غایبی به `required` ارتقا داده نشده و هیچ `missing_expected_fields` جدیدی از این ماتریس نتیجه نمی‌شود.

## ماتریس حضور و انتظار

| JSON Pointer pattern | P13-EXP | P20-MATH | P20-HUM | P20-EXP | Rule ID |
|---|---|---|---|---|---|
| `""` | present | present | present | present | `GENERIC-STRUCTURAL-001` |
| `/exam` | present | present | present | present | `GENERIC-STRUCTURAL-001` |
| `/exam/academic_year` | present | present | present | present | `EXAM-ACADEMIC-YEAR-NORM-001` |
| `/exam/confidence` | present | present | present | present | `EXAM-CONFIDENCE-EXACT-001` |
| `/exam/delivery_mode` | present | present | not_established | present | `EXAM-UNMAPPED-001` |
| `/exam/detail_url` | present | present | present | present | `EXAM-URL-VALIDATE-001` |
| `/exam/exam_date_fa` | present | present | present | present | `EXAM-DATE-FA-COPY-001` |
| `/exam/exam_date_iso` | present | present | present | present | `EXAM-DATE-ISO-VALIDATE-001` |
| `/exam/exam_id` | present | present | present | present | `EXAM-ID-COPY-001` |
| `/exam/exam_theme` | not_established | present | present | present | `EXAM-THEME-COPY-001` |
| `/exam/exam_title` | present | present | present | present | `EXAM-TITLE-COPY-001` |
| `/exam/exam_type` | present | present | present | present | `EXAM-TYPE-COPY-001` |
| `/exam/field` | present | present | present | present | `EXAM-FIELD-RESOLVE-001` |
| `/exam/general_booklet_optional` | present | not_established | not_established | present | `EXAM-UNMAPPED-001` |
| `/exam/grade` | present | present | present | present | `EXAM-GRADE-EXACT-001` |
| `/exam/grade10_11_duration_minutes` | not_established | present | present | present | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade10_11_mandatory` | not_established | present | not_established | not_established | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade10_11_question_count_announced` | not_established | present | present | present | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade10_11_scope_note` | not_established | present | present | present | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade12_duration_minutes` | present | present | present | present | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade12_question_count_announced` | present | present | present | present | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade12_question_count_optional` | not_established | present | present | present | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/institution` | present | present | present | present | `EXAM-INSTITUTION-RESOLVE-001` |
| `/exam/notes` | present | present | present | present | `EXAM-UNMAPPED-001` |
| `/exam/notes/*` | present | present | present | present | `EXAM-UNMAPPED-001` |
| `/exam/optional_grade10_11_section_present` | present | not_established | not_established | present | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/source_claimed_origin` | present | present | present | present | `EXAM-UNMAPPED-001` |
| `/exam/source_evidence` | present | present | present | present | `GENERIC-STRUCTURAL-001` |
| `/exam/source_evidence/*` | present | present | present | present | `EVIDENCE-EXPAND-001` |
| `/exam/source_evidence/*/lines` | present | present | present | present | `EVIDENCE-PROPERTY-001` |
| `/exam/source_evidence/*/text` | present | present | present | present | `EVIDENCE-PROPERTY-001` |
| `/exam/source_index_url` | present | present | present | present | `EXAM-URL-VALIDATE-001` |
| `/exam/temporal_status` | not_established | present | present | present | `EXAM-UNMAPPED-001` |
| `/exam/total_exam_duration_minutes` | present | present | present | present | `EXAM-UNMAPPED-001` |
| `/exam/verification_status` | present | present | present | present | `EXAM-VERIFICATION-EXACT-001` |
| `/qa` | present | present | present | present | `QA-PRESERVE-001` |
| `/qa/actual_paper_question_distribution` | present | present | present | present | `QA-PRESERVE-001` |
| `/qa/discrepancy` | present | present | present | present | `QA-PRESERVE-001` |
| `/qa/discrepancy_status` | present | present | present | present | `QA-PRESERVE-001` |
| `/qa/geology_interpretation` | not_established | present | not_established | present | `QA-PRESERVE-001` |
| `/qa/geology_row_listed` | not_established | present | not_established | present | `QA-PRESERVE-001` |
| `/qa/grade12_question_allocation` | not_established | not_established | present | not_established | `QA-PRESERVE-001` |
| `/qa/grade12_subjects_listed` | not_established | present | present | present | `QA-PRESERVE-001` |
| `/qa/grade12_subjects_listed/*` | not_established | present | present | present | `QA-PRESERVE-001` |
| `/qa/official_program_pdf` | not_established | present | present | not_established | `QA-PRESERVE-001` |
| `/qa/page_announced_grade12_question_count` | present | present | present | present | `QA-PRESERVE-001` |
| `/qa/required_follow_up` | present | present | present | present | `QA-PRESERVE-001` |
| `/qa/separate_base_section` | not_established | not_established | present | not_established | `QA-PRESERVE-001` |
| `/qa/sum_of_listed_grade12_subject_question_counts` | not_established | present | present | present | `QA-PRESERVE-001` |
| `/qa/sum_of_listed_subject_question_counts` | present | not_established | not_established | not_established | `QA-PRESERVE-001` |
| `/qa/syllabus_row_count` | not_established | not_established | present | not_established | `QA-PRESERVE-001` |
| `/schema_version` | present | present | present | present | `ROOT-SCHEMA-VERSION-001` |
| `/syllabus_rows` | present | present | present | present | `GENERIC-STRUCTURAL-001` |
| `/syllabus_rows/*` | present | present | present | present | `GENERIC-STRUCTURAL-001` |
| `/syllabus_rows/*/announced_question_count` | present | present | present | present | `SYLLABUS-COUNT-COPY-001` |
| `/syllabus_rows/*/book_or_course` | present | present | present | present | `SYLLABUS-BOOK-COPY-001` |
| `/syllabus_rows/*/confidence` | present | present | present | present | `SYLLABUS-CONFIDENCE-EXACT-001` |
| `/syllabus_rows/*/page_range_source_text` | present | present | present | present | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/page_ranges` | present | present | present | present | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/page_ranges/*` | present | present | present | present | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/page_ranges/*/end` | present | present | present | present | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/page_ranges/*/start` | present | present | present | present | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/source_evidence` | present | present | present | present | `SYLLABUS-EVIDENCE-LOCATOR-001` |
| `/syllabus_rows/*/subject` | present | present | present | present | `SYLLABUS-SUBJECT-COPY-001` |
| `/syllabus_rows/*/subtopic` | present | present | present | present | `SYLLABUS-TOPIC-COPY-001` |
| `/syllabus_rows/*/syllabus_row_id` | present | present | present | present | `SYLLABUS-ROW-ID-COPY-001` |
| `/syllabus_rows/*/syllabus_scope_type` | present | present | present | present | `SYLLABUS-SCOPE-EXACT-001` |
| `/syllabus_rows/*/topic` | present | present | present | present | `SYLLABUS-TOPIC-COPY-001` |
| `/syllabus_rows/*/verification_status` | present | present | present | present | `SYLLABUS-VERIFICATION-PRESERVE-001` |

## فهرست مسیرهای غایب

در نسخه 1.0.0 هیچ مسیر غایبی به‌عنوان `required` مستند نشده است؛ بنابراین این ماتریس هیچ رکوردی برای `missing_expected_fields` تجویز نمی‌کند. این به معنی اثبات نبودن مسیرهای مورد انتظار نیست؛ وضعیت انتظار آن‌ها `not_established` است.

برای هر pilot، مسیرهای حاضر و غایب از JSON واقعی دوباره استخراج و با ستون‌های بالا تطبیق داده شده‌اند. تعداد patternهای حاضر در این ماتریس:
- P13-EXP: 53
- P20-MATH: 63
- P20-HUM: 62
- P20-EXP: 63

## روش ارتقای expectation

هر تغییر وضعیت از `not_established` به `required`, `optional` یا `not_applicable` باید:
1. به سند منبع معتبر و مستقل Pilot v0.1 یا تصمیم رسمی ثبت‌شده ارجاع دهد.
2. pilot_id، JSON Pointer، Rule ID، مبنای تصمیم، تاریخ بررسی و reviewer را ثبت کند.
3. نسخه این ماتریس را افزایش دهد.
4. اثر آن بر C-53 تا C-55 و تعداد missing_expected_fields را گزارش کند.

هیچ Rule ID یا expectation از روی نام فیلد، شباهت ساختاری یا تفاوت بین چهار JSON حدس زده نمی‌شود.

## محدودیت

این ماتریس ساختار واقعی چهار JSON موجود را ثبت می‌کند؛ وجود/محتوای PDFها، صحت استخراج، معنای صفحه وب یا الزام قراردادی فیلدهای منبع را مستقلاً اثبات نمی‌کند.
