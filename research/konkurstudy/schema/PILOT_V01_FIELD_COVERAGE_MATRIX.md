# ماتریس پوشش مسیرهای مبدأ — چهار پایلوت v0.1

- نسخه: 1.0.0
- شاخه مبنا: `research/konkurstudy-1405-1406`
- مبنای فایل‌ها: چهار pilot allowlist؛ فقط خواندن
- هدف: ثبت مسیرهای واقعی مشاهده‌شده و اتصال هر مسیر به Rule ID.
- این ماتریس فهرست مسیرهای **موجود** است؛ مسیرهای غایب صرفاً وقتی missing_expected محسوب می‌شوند که در قرارداد جداگانه برای همان پایلوت required اعلام شده باشند.

## فایل‌های مبنا

| شناسه | فایل | وضعیت حضور |
|---|---|---|
| P13-EXP | `kanoon-1405-09-13-grade12-experimental.json` | خوانده شد |
| P20-MATH | `kanoon-1405-09-20-grade12-math.json` | خوانده شد |
| P20-HUM | `kanoon-1405-09-20-grade12-humanities.json` | خوانده شد |
| P20-EXP | `kanoon-1405-09-20-grade12-experimental.json` | خوانده شد |

## ماتریس مسیرها

ستون «پایلوت‌ها» تعداد فایل‌هایی است که الگوی مسیر در آن‌ها دست‌کم یک بار وجود دارد. `/*` نشان‌دهنده هر index آرایه است. مسیرهای عینی با index اصلی در Manifest ثبت می‌شوند.

| JSON Pointer pattern | پایلوت‌ها (از 4) | Rule ID |
|---|---:|---|
| `""` | 4 | `GENERIC-STRUCTURAL-001` |
| `/exam` | 4 | `GENERIC-STRUCTURAL-001` |
| `/exam/academic_year` | 4 | `EXAM-ACADEMIC-YEAR-NORM-001` |
| `/exam/confidence` | 4 | `EXAM-CONFIDENCE-EXACT-001` |
| `/exam/delivery_mode` | 3 | `EXAM-UNMAPPED-001` |
| `/exam/detail_url` | 4 | `EXAM-URL-VALIDATE-001` |
| `/exam/exam_date_fa` | 4 | `EXAM-DATE-FA-COPY-001` |
| `/exam/exam_date_iso` | 4 | `EXAM-DATE-ISO-VALIDATE-001` |
| `/exam/exam_id` | 4 | `EXAM-ID-COPY-001` |
| `/exam/exam_theme` | 3 | `EXAM-THEME-COPY-001` |
| `/exam/exam_title` | 4 | `EXAM-TITLE-COPY-001` |
| `/exam/exam_type` | 4 | `EXAM-TYPE-COPY-001` |
| `/exam/field` | 4 | `EXAM-FIELD-RESOLVE-001` |
| `/exam/general_booklet_optional` | 2 | `EXAM-UNMAPPED-001` |
| `/exam/grade` | 4 | `EXAM-GRADE-EXACT-001` |
| `/exam/grade10_11_duration_minutes` | 3 | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade10_11_mandatory` | 1 | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade10_11_question_count_announced` | 3 | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade10_11_scope_note` | 3 | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade12_duration_minutes` | 4 | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade12_question_count_announced` | 4 | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/grade12_question_count_optional` | 3 | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/institution` | 4 | `EXAM-INSTITUTION-RESOLVE-001` |
| `/exam/notes` | 4 | `EXAM-UNMAPPED-001` |
| `/exam/notes/*` | 4 | `EXAM-UNMAPPED-001` |
| `/exam/optional_grade10_11_section_present` | 2 | `EXAM-SECTION-ATTRIBUTES-001` |
| `/exam/source_claimed_origin` | 4 | `EXAM-UNMAPPED-001` |
| `/exam/source_evidence` | 4 | `GENERIC-STRUCTURAL-001` |
| `/exam/source_evidence/*` | 4 | `EVIDENCE-EXPAND-001` |
| `/exam/source_evidence/*/lines` | 4 | `EVIDENCE-PROPERTY-001` |
| `/exam/source_evidence/*/text` | 4 | `EVIDENCE-PROPERTY-001` |
| `/exam/source_index_url` | 4 | `EXAM-URL-VALIDATE-001` |
| `/exam/temporal_status` | 3 | `EXAM-UNMAPPED-001` |
| `/exam/total_exam_duration_minutes` | 4 | `EXAM-UNMAPPED-001` |
| `/exam/verification_status` | 4 | `EXAM-VERIFICATION-EXACT-001` |
| `/qa` | 4 | `QA-PRESERVE-001` |
| `/qa/actual_paper_question_distribution` | 4 | `QA-PRESERVE-001` |
| `/qa/discrepancy` | 4 | `QA-PRESERVE-001` |
| `/qa/discrepancy_status` | 4 | `QA-PRESERVE-001` |
| `/qa/geology_interpretation` | 2 | `QA-PRESERVE-001` |
| `/qa/geology_row_listed` | 2 | `QA-PRESERVE-001` |
| `/qa/grade12_question_allocation` | 1 | `QA-PRESERVE-001` |
| `/qa/grade12_subjects_listed` | 3 | `QA-PRESERVE-001` |
| `/qa/grade12_subjects_listed/*` | 3 | `QA-PRESERVE-001` |
| `/qa/official_program_pdf` | 2 | `QA-PRESERVE-001` |
| `/qa/page_announced_grade12_question_count` | 4 | `QA-PRESERVE-001` |
| `/qa/required_follow_up` | 4 | `QA-PRESERVE-001` |
| `/qa/separate_base_section` | 1 | `QA-PRESERVE-001` |
| `/qa/sum_of_listed_grade12_subject_question_counts` | 3 | `QA-PRESERVE-001` |
| `/qa/sum_of_listed_subject_question_counts` | 1 | `QA-PRESERVE-001` |
| `/qa/syllabus_row_count` | 1 | `QA-PRESERVE-001` |
| `/schema_version` | 4 | `ROOT-SCHEMA-VERSION-001` |
| `/syllabus_rows` | 4 | `GENERIC-STRUCTURAL-001` |
| `/syllabus_rows/*` | 4 | `GENERIC-STRUCTURAL-001` |
| `/syllabus_rows/*/announced_question_count` | 4 | `SYLLABUS-COUNT-COPY-001` |
| `/syllabus_rows/*/book_or_course` | 4 | `SYLLABUS-BOOK-COPY-001` |
| `/syllabus_rows/*/confidence` | 4 | `SYLLABUS-CONFIDENCE-EXACT-001` |
| `/syllabus_rows/*/page_range_source_text` | 4 | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/page_ranges` | 4 | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/page_ranges/*` | 4 | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/page_ranges/*/end` | 4 | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/page_ranges/*/start` | 4 | `SYLLABUS-PAGES-COPY-001` |
| `/syllabus_rows/*/source_evidence` | 4 | `SYLLABUS-EVIDENCE-LOCATOR-001` |
| `/syllabus_rows/*/subject` | 4 | `SYLLABUS-SUBJECT-COPY-001` |
| `/syllabus_rows/*/subtopic` | 4 | `SYLLABUS-TOPIC-COPY-001` |
| `/syllabus_rows/*/syllabus_row_id` | 4 | `SYLLABUS-ROW-ID-COPY-001` |
| `/syllabus_rows/*/syllabus_scope_type` | 4 | `SYLLABUS-SCOPE-EXACT-001` |
| `/syllabus_rows/*/topic` | 4 | `SYLLABUS-TOPIC-COPY-001` |
| `/syllabus_rows/*/verification_status` | 4 | `SYLLABUS-VERIFICATION-PRESERVE-001` |

## قواعد تفسیر حضور و غیاب

1. ماتریس مسیرهای مشاهده‌شده را ثبت می‌کند؛ عدم حضور یک کلید در یک پایلوت به‌تنهایی خطا نیست.
2. کلیدهای اختصاصی آزمون مانند `delivery_mode`, `exam_theme`, `temporal_status`, `notes` و سایر فیلدهای فقط-در-برخی-پایلوت‌ها باید در Manifest با Rule مربوط به unmapped یا قاعده اختصاصی ثبت شوند.
3. `/exam/source_evidence/*` در پایلوت‌ها object است؛ هر عضو یک evidence مستقل می‌شود. propertyهای آن object جداگانه در inventory ثبت می‌شوند.
4. `/syllabus_rows/*/source_evidence` در پایلوت‌ها string locator/متن شاهد است، نه object evidence. متن دقیق باید حفظ شود؛ تبدیل آن به evidence مستقل نیازمند قاعده صریح و ثبت `text_kind` است.
5. `/qa/*` داده QA مبدأ است و نباید به evidence، بودجه‌بندی یا توزیع واقعی سؤال تعبیر شود.
6. آرایه `notes` و فرزندان آن بدون مقصد Schema v1 در Manifest نگهداری می‌شوند.
7. فیلدهای ریشه و containerها نیز node مستقل هستند و Rule ساختاری می‌گیرند.
8. هیچ missing_expected برای کلیدهای اختیاری صرفاً به دلیل نبود در یکی از چهار فایل ساخته نمی‌شود. فهرست expected باید از نسخه مشخص Schema/قرارداد استخراج شود و در آن، required/optional بودن مسیر برای هر variant مشخص باشد.

## کنترل‌های پذیرش ماتریس

- تمام مسیرهای موجود با traversal RFC 6901 و pointerهای یکتا محاسبه شده‌اند.
- هر الگوی مسیر مشاهده‌شده دارای Rule ID است.
- مسیرهای واقعی با index آرایه در Manifest حفظ می‌شوند؛ این ماتریس فقط الگو را برای خلاصه‌سازی نشان می‌دهد.
- هر Rule ID باید در `FIELD_MAPPING_REGISTRY.md` تعریف شده باشد؛ این شرط با الحاقیه S5.5-B کنترل می‌شود.
- تغییر ساختار هر پایلوت مستلزم بازتولید ماتریس و تغییر نسخه آن است.

## محدودیت

این ماتریس از JSONهای v0.1 فعلی ساخته شده است؛ وجود/محتوای PDFها، صحت اطلاعات استخراج‌شده، معنای حقوقی محتوا و صحت هر شاهد وب را مستقلاً تأیید نمی‌کند.
