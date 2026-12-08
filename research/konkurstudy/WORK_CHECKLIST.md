# ChapAlma — KonkurStudy 1405–1406 collection

## Project scope

- Academic year: 1405–1406
- Providers: قلم‌چی، ماز، خیلی‌سبز
- Grades: دهم، یازدهم، دوازدهم
- Fields: تجربی، ریاضی، انسانی
- Excluded fields: هنر، زبان
- Primary index: https://konkurstudy.ir/school/plan/exams
- Collection is read-only. Do not modify the source website, original PDFs, operational bot, production database, VPS, or server.

## Working rules

1. Never infer missing exam metadata or syllabus details.
2. Keep provider, grade, field, exam title/type, and subject as separate fields.
3. Keep announced syllabus separate from actual question distribution.
4. Every extracted record must include source URL, visible evidence, confidence, and verification status.
5. Preserve the Persian date exactly as displayed. Add a Gregorian/ISO date only after independently validating conversion.
6. Do not merge duplicate-looking exams until provider, grade, field, date, and exam identity have been compared.
7. Record inaccessible, missing, ambiguous, or contradictory data explicitly.
8. Work in this research branch. Do not merge to main without separate approval.

## Checklist / stage ledger

### Stage 0 — Scope and source audit
- [x] Confirm target scope from project conversation.
- [x] Open the public central index and verify that it describes the requested academic year, grades, fields, and providers.
- [x] Confirm that the index separates upcoming exams from held exams.
- [x] Create an isolated research branch.
- [ ] Count all index entries by provider × grade × field and status; independently reconcile totals.
- [ ] Build a complete URL inventory and flag index entries without detail links.
- [ ] Audit the detail-page structure and identify optional/variable fields.
- [ ] Approve the extraction schema through a documented test record.

### Stage 1 — Pilot extraction
- [x] Select one clearly linked exam detail page.
- [x] Capture all subjects and all syllabus rows in the selected grade-12 section.
- [x] Capture page-level metadata and notes/options/mandatory-vs-optional distinctions.
- [x] Store URL, evidence excerpt, confidence, and verification status per record.
- [x] Independently reopen the page and compare stored fields with the source.
- [x] Record discrepancies; schema extension deferred pending pilot review.

### Stage 2 — Grade 12 extraction
- [ ] قلم‌چی — تجربی
- [ ] قلم‌چی — ریاضی
- [ ] قلم‌چی — انسانی
- [ ] ماز — تجربی
- [ ] ماز — ریاضی
- [ ] ماز — انسانی
- [ ] خیلی‌سبز — تجربی
- [ ] خیلی‌سبز — ریاضی
- [ ] خیلی‌سبز — انسانی

### Stage 3 — Grade 11 extraction
- [ ] All 9 provider × field combinations.

### Stage 4 — Grade 10 extraction
- [ ] All 9 provider × field combinations.

### Stage 5 — Quality assurance
- [ ] Reconcile extracted detail pages against the central URL inventory.
- [ ] Check duplicate records and conflicting metadata.
- [ ] Validate subject/topic/page/question-count values against source evidence.
- [ ] Separate announced syllabus from actual exam-paper question distribution.
- [ ] Report missing pages, unavailable details, and unresolved ambiguities.

### Stage 6 — Export
- [ ] Produce UTF-8 CSV.
- [ ] Produce structured JSON.
- [ ] Produce XLSX with separate index, exam, syllabus-row, and QA sheets.
- [ ] Validate exports by re-reading them and comparing row counts and key fields.

## Data schema (initial; subject to pilot validation)

### Exam-level fields
- exam_id
- institution
- grade
- field
- academic_year
- exam_date_fa
- exam_date_iso (nullable; only when validated)
- exam_title
- exam_type
- exam_status_on_index
- detail_url
- source_index_url
- source_evidence
- confidence
- verification_status
- notes

### Syllabus-row fields
- syllabus_row_id
- exam_id
- subject
- book_or_course
- topic
- subtopic
- page_range
- announced_question_count
- syllabus_scope_type (e.g. mandatory, optional, alternative, mixed, unknown)
- source_evidence
- confidence
- verification_status

### Explicitly separate later evidence
- actual_paper_question_count
- actual_paper_source_url
- actual_paper_evidence

## Acceptance criteria

A stage is complete only when:
- every item in its inventory has a recorded outcome (extracted / no detail page / inaccessible / ambiguous);
- every extracted field has a source URL and evidence;
- a second source-page inspection has been completed for the stage;
- row counts and exceptions are reported;
- the stage report is committed to this research branch.

## Stage 0 source audit notes (2026-12-08)

The central index was opened successfully. Its heading/intro states that the collection covers قلم‌چی، ماز، خیلی‌سبز; grades 10–12; fields تجربی، ریاضی، انسانی; academic year 1405–1406. It presents separate upcoming-exam and held-exam lists. The page contains a mixture of linked and plain-text entries; plain-text entries must be tracked rather than assigned guessed detail URLs.

Observed source:
- https://konkurstudy.ir/school/plan/exams

Current limitation:
- The index has been inspected, but a reconciled complete inventory has not yet been produced.
- No claim is made that all detail pages or all syllabus rows have been extracted.


## Stage 1 pilot completion note (2026-12-08)

Pilot target: قلم‌چی، دوازدهم تجربی، جمعه ۱۳ آذر ۱۴۰۵.

Artifacts:
- `research/konkurstudy/pilot/kanoon-1405-09-13-grade12-experimental.json`
- `research/konkurstudy/reports/STAGE_1_PILOT_REPORT.md`

The detail page was opened twice independently. Five grade-12 syllabus rows were recorded with source evidence and confidence. The report flags an unresolved discrepancy: the page header states 80 grade-12 questions, while the five listed row counts sum to 90. Page-range parsing is marked medium confidence because rendered text concatenates the final page number and question count. No actual exam paper or official Kanoon program was independently checked in this pilot.

Stage 1 status: pilot extraction and repository recording completed; data model is demonstrated but not yet approved for bulk rollout. The unresolved count discrepancy and medium-confidence page parsing must be reviewed before schema approval and broad extraction.


### Stage 1 — Official-source follow-up (2026-12-08)
- [x] Follow the detail page's official Kanoon program link.
- [x] Verify the official strategic-program landing page and locate the grade-12 experimental download entry (dated 1 Aban on the listing).
- [x] Record the direct PDF URL and the access limitation.
- [ ] Inspect the PDF contents and match them to the 13 Azar 1405 exam.
- [ ] Resolve the 80-versus-90 question-count discrepancy.
- [ ] Establish whether geology is included, optional, or a page/extraction issue.
- [ ] Compare with the actual exam paper, if a legitimate accessible copy is available.

Follow-up result: the official landing page is accessible, but the linked PDF itself could not be opened or downloaded in this review. The official page therefore does not currently resolve the discrepancy. The pilot remains not approved for bulk extraction.


### Stage 2 — Comparative pilot (Kanoon, grade 12 experimental, 20 Azar 1405)
- [x] Select a second detail page from the same provider × grade × field.
- [x] Open the detail page twice independently and compare key text.
- [x] Extract exam-level metadata, including the optional grade-12 section and separate grade 10/11 count/time.
- [x] Extract all four grade-12 syllabus rows.
- [x] Compare the sum of listed row counts (40) with the announced grade-12 count (40).
- [x] Record that geology is not listed on this page without inferring a general exclusion.
- [x] Store the structured JSON and comparative report.
- [ ] Inspect the official PDF program.
- [ ] After the scheduled exam, compare with the actual paper if available and permitted.
- [ ] Resolve the 13 Azar pilot discrepancy (80 vs 90).
- [ ] Approve the schema for bulk extraction.

Comparative pilot result: the second page is internally consistent (40 listed vs 40 announced), and its grade-12 section is explicitly optional. It is a future scheduled exam relative to 2026-12-08, so no actual-paper distribution is claimed. Page-range parsing remains medium confidence. Bulk extraction remains on hold pending further controlled validation.


### Stage 2B — Controlled grade-12 mathematics pilot (Kanoon, 20 Azar 1405)
- [x] Select the grade-12 mathematics detail page from the central index.
- [x] Open the detail page twice independently (index link and direct URL).
- [x] Extract exam-level metadata and keep mandatory grade 10/11 separate from optional grade 12.
- [x] Extract all five grade-12 syllabus rows.
- [x] Reconcile the five row counts (50) with the announced optional grade-12 count (50).
- [x] Record page-level evidence, confidence, and future-exam status.
- [x] Store JSON and report in the research branch.
- [ ] Inspect the official program PDF.
- [ ] After the scheduled exam, compare with the actual paper if available and permitted.
- [ ] Resolve the 13 Azar experimental pilot discrepancy (80 vs 90).
- [ ] Approve the schema for bulk extraction.

Controlled pilot result: the 20 Azar 1405 grade-12 mathematics page is internally consistent (50 listed vs 50 announced optional). It lists حسابان ۲، هندسه ۳، ریاضیات گسسته، فیزیک ۳، شیمی ۳. Grade 10/11 are separately described as 90 mandatory questions. Page-range parsing remains medium confidence because page endpoints and question counts are concatenated in extracted text. This sample does not resolve the 13 Azar experimental discrepancy and does not authorize bulk extraction.

Artifacts:
- `research/konkurstudy/pilot/kanoon-1405-09-20-grade12-math.json`
- `research/konkurstudy/reports/STAGE_2B_KANOON_GRADE12_MATH_PILOT.md`


### Stage 2C — Controlled grade-12 humanities pilot (Kanoon, 20 Azar 1405)
- [x] Select the grade-12 humanities detail page from the central index.
- [x] Open the detail page twice independently (index link and direct URL).
- [x] Extract exam-level metadata, including 150 mandatory questions and 40 optional grade-12 questions.
- [x] Extract all seven grade-12 syllabus rows.
- [x] Preserve per-subject question counts as null because the source page does not provide an allocation.
- [x] Keep grade 10, grade 11, and the separate "پایه" section distinct from grade 12.
- [x] Store JSON and report in the research branch.
- [ ] Inspect the official program PDF.
- [ ] After the scheduled exam, compare with the actual paper if available and permitted.
- [ ] Resolve the 13 Azar experimental pilot discrepancy (80 vs 90).
- [ ] Approve the schema for bulk extraction.

Controlled pilot result: seven grade-12 humanities rows were captured. The page announces 40 optional grade-12 questions overall but does not state question counts per subject; these remain null and no allocation is inferred. The separate "پایه" section is not merged into grade 12. This demonstrates explicit handling of missing row-level values but does not resolve the 13 Azar discrepancy or authorize bulk extraction.

Artifacts:
- `research/konkurstudy/pilot/kanoon-1405-09-20-grade12-humanities.json`
- `research/konkurstudy/reports/STAGE_2C_KANOON_GRADE12_HUMANITIES_PILOT.md`
