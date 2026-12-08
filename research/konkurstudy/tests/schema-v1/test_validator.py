import copy
import json
from pathlib import Path

from validator import (
    derive_count_status,
    semantic_errors,
    validate_document,
    validate_schema,
)

ROOT = Path(__file__).parent
SCHEMA = json.loads((ROOT.parents[1] / "schema" / "exam.schema.json").read_text(encoding="utf-8"))
BASE = json.loads((ROOT / "valid-minimal.json").read_text(encoding="utf-8"))


def result(document):
    return validate_document(SCHEMA, document)


def test_t01_valid_document():
    assert result(copy.deepcopy(BASE))["valid"]


def test_t02_required_field_missing():
    document = copy.deepcopy(BASE)
    del document["exam"]["exam_id"]
    assert result(document)["schema_errors"]


def test_t03_negative_count():
    document = copy.deepcopy(BASE)
    document["exam_sections"][0]["announced_question_count"] = -1
    assert result(document)["schema_errors"]


def test_t04_page_below_one():
    document = copy.deepcopy(BASE)
    document["syllabus_rows"][0]["page_ranges"][0]["start"] = 0
    assert result(document)["schema_errors"]


def test_t05_grade_wrong_type():
    document = copy.deepcopy(BASE)
    document["exam"]["grade"] = "دوازدهم"
    assert result(document)["schema_errors"]


def test_t06_unknown_confidence_enum():
    document = copy.deepcopy(BASE)
    document["exam"]["confidence"] = "زیاد"
    assert result(document)["schema_errors"]


def test_t07_null_question_count_is_incomplete_not_zero():
    document = copy.deepcopy(BASE)
    document["exam_sections"][0]["announced_question_count"] = None
    document["syllabus_rows"][0]["announced_question_count"] = None
    assert result(document)["valid"]
    assert derive_count_status(document) == "incomplete"


def test_t08_null_iso_date_is_accepted():
    document = copy.deepcopy(BASE)
    document["exam"]["exam_date_iso"] = None
    assert result(document)["valid"]


def test_t09_null_extraction_method_is_accepted():
    document = copy.deepcopy(BASE)
    document["evidence"][0]["extraction_method"] = None
    assert result(document)["valid"]


def test_t10_null_observed_at_is_accepted():
    document = copy.deepcopy(BASE)
    document["evidence"][0]["observed_at"] = None
    assert result(document)["valid"]


def test_t11_optional_section_all_selection():
    document = copy.deepcopy(BASE)
    document["exam_sections"][0]["participation_requirement"] = "optional"
    document["exam_sections"][0]["selection_rule"] = "all"
    assert result(document)["valid"]


def test_t12_two_grades_one_or_both():
    document = copy.deepcopy(BASE)
    document["exam_sections"][0]["grades"] = [10, 11]
    document["exam_sections"][0]["selection_rule"] = "one_or_both"
    assert result(document)["valid"]


def test_t13_undefined_root_property_rejected():
    document = copy.deepcopy(BASE)
    document["unexpected"] = True
    assert result(document)["schema_errors"]


def test_t14_invalid_uri_and_date_rejected_with_format_checker():
    document = copy.deepcopy(BASE)
    document["exam"]["detail_url"] = "not-a-uri"
    document["exam"]["exam_date_iso"] = "2026-02-30"
    assert len(result(document)["schema_errors"]) >= 2


def test_t15_missing_section_reference_rejected():
    document = copy.deepcopy(BASE)
    document["syllabus_rows"][0]["section_id"] = "section-does-not-exist"
    assert any("missing or invalid section_id" in item for item in result(document)["semantic_errors"])


def test_t16_missing_evidence_reference_rejected():
    document = copy.deepcopy(BASE)
    document["syllabus_rows"][0]["evidence_ids"] = ["evidence-does-not-exist"]
    assert any("missing evidence_id" in item for item in result(document)["semantic_errors"])


def test_t17_duplicate_ids_rejected():
    document = copy.deepcopy(BASE)
    document["exam_sections"].append(copy.deepcopy(document["exam_sections"][0]))
    assert any("duplicate section_id" in item for item in semantic_errors(document))


def test_t18_reversed_positive_page_range_rejected_semantically():
    document = copy.deepcopy(BASE)
    document["syllabus_rows"][0]["page_ranges"][0] = {"start": 9, "end": 2}
    assert any("end < start" in item for item in result(document)["semantic_errors"])


def test_t19_announced_count_mismatch_is_qa_not_schema_error():
    document = copy.deepcopy(BASE)
    document["exam_sections"][0]["announced_question_count"] = 2
    document["syllabus_rows"][0]["announced_question_count"] = 1
    assert not result(document)["schema_errors"]
    assert derive_count_status(document) == "mismatch"


def test_t20_null_row_count_derives_incomplete():
    document = copy.deepcopy(BASE)
    document["syllabus_rows"][0]["announced_question_count"] = None
    assert not result(document)["schema_errors"]
    assert derive_count_status(document) == "incomplete"


def test_t21_actual_distribution_remains_separate_from_syllabus():
    document = copy.deepcopy(BASE)
    document["actual_paper_distribution"] = [{
        "distribution_id": "dist-fixture-1",
        "section_id": "sec-fixture-grade12",
        "subject": "درس آزمایشی",
        "actual_question_count": 3,
        "source_file": {
            "file_name": "synthetic-paper.pdf",
            "sha256": "a" * 64,
            "page_count": 2,
        },
        "evidence_ids": ["ev-fixture-detail"],
        "confidence": "unknown",
        "verification_status": "not_checked",
    }]
    outcome = result(document)
    assert outcome["valid"]
    assert document["syllabus_rows"][0]["announced_question_count"] == 1
    assert document["actual_paper_distribution"][0]["actual_question_count"] == 3
    assert outcome["derived_count_status"] == "consistent"


def test_t22_actual_distribution_without_valid_evidence_rejected():
    document = copy.deepcopy(BASE)
    document["actual_paper_distribution"] = [{
        "distribution_id": "dist-fixture-1",
        "section_id": "sec-fixture-grade12",
        "subject": "درس آزمایشی",
        "actual_question_count": 3,
        "source_file": {
            "file_name": "synthetic-paper.pdf",
            "sha256": "a" * 64,
            "page_count": 2,
        },
        "evidence_ids": ["missing-paper-evidence"],
        "confidence": "unknown",
        "verification_status": "not_checked",
    }]
    assert any(
        "missing evidence_id" in item
        for item in result(document)["semantic_errors"]
    )


def test_schema_definition_is_valid():
    validate_schema(SCHEMA)


def test_t17_duplicate_syllabus_row_ids_rejected():
    document = copy.deepcopy(BASE)
    duplicate = copy.deepcopy(document["syllabus_rows"][0])
    document["syllabus_rows"].append(duplicate)
    assert any("duplicate syllabus_row_id" in item for item in semantic_errors(document))


def test_t17_duplicate_evidence_ids_rejected():
    document = copy.deepcopy(BASE)
    duplicate = copy.deepcopy(document["evidence"][0])
    document["evidence"].append(duplicate)
    assert any("duplicate evidence_id" in item for item in semantic_errors(document))


def test_t17_duplicate_distribution_ids_rejected():
    document = copy.deepcopy(BASE)
    distribution = {
        "distribution_id": "dist-fixture-duplicate",
        "section_id": "sec-fixture-grade12",
        "subject": "درس آزمایشی",
        "actual_question_count": 3,
        "source_file": {
            "file_name": "synthetic-paper.pdf",
            "sha256": "a" * 64,
            "page_count": 2,
        },
        "evidence_ids": ["ev-fixture-detail"],
        "confidence": "unknown",
        "verification_status": "not_checked",
    }
    document["actual_paper_distribution"] = [
        copy.deepcopy(distribution),
        copy.deepcopy(distribution),
    ]
    assert any("duplicate distribution_id" in item for item in semantic_errors(document))


def test_evidence_references_checked_at_exam_and_section_levels():
    document = copy.deepcopy(BASE)
    document["exam"]["evidence_ids"] = ["missing-exam-evidence"]
    document["exam_sections"][0]["source_evidence_ids"] = ["missing-section-evidence"]
    errors = semantic_errors(document)
    assert any("missing-exam-evidence" in item for item in errors)
    assert any("missing-section-evidence" in item for item in errors)


def test_evidence_references_checked_at_actual_distribution_level():
    document = copy.deepcopy(BASE)
    document["actual_paper_distribution"] = [{
        "distribution_id": "dist-fixture-ref-check",
        "section_id": "sec-fixture-grade12",
        "subject": "درس آزمایشی",
        "actual_question_count": 3,
        "source_file": {
            "file_name": "synthetic-paper.pdf",
            "sha256": "a" * 64,
            "page_count": 2,
        },
        "evidence_ids": ["missing-actual-evidence"],
        "confidence": "unknown",
        "verification_status": "not_checked",
    }]
    assert any(
        "missing-actual-evidence" in item
        for item in semantic_errors(document)
    )


def test_t22_incomplete_source_file_metadata_rejected_semantically():
    document = copy.deepcopy(BASE)
    document["actual_paper_distribution"] = [{
        "distribution_id": "dist-fixture-incomplete-file",
        "section_id": "sec-fixture-grade12",
        "subject": "درس آزمایشی",
        "actual_question_count": 3,
        "source_file": {
            "file_name": "",
            "sha256": "",
            "page_count": 0,
        },
        "evidence_ids": ["ev-fixture-detail"],
        "confidence": "unknown",
        "verification_status": "not_checked",
    }]
    assert any(
        "incomplete source_file metadata" in item
        for item in semantic_errors(document)
    )



def test_semantic_validator_handles_unhashable_entity_ids():
    document = copy.deepcopy(BASE)
    document["exam_sections"][0]["section_id"] = ["not", "hashable"]
    document["syllabus_rows"][0]["section_id"] = ["not", "hashable"]
    errors = semantic_errors(document)
    assert any("invalid section_id" in item for item in errors)
    assert any("missing or invalid section_id" in item for item in errors)


def test_semantic_validator_handles_unhashable_evidence_ids_and_references():
    document = copy.deepcopy(BASE)
    document["evidence"][0]["evidence_id"] = {"not": "hashable"}
    document["exam"]["evidence_ids"] = [{"not": "hashable"}]
    errors = semantic_errors(document)
    assert any("invalid evidence_id" in item for item in errors)
    assert any("invalid evidence_id reference" in item for item in errors)


def test_semantic_validator_handles_unhashable_duplicate_id_candidates():
    document = copy.deepcopy(BASE)
    document["exam_sections"].append({
        **copy.deepcopy(document["exam_sections"][0]),
        "section_id": ["unhashable"],
    })
    errors = semantic_errors(document)
    assert any("invalid section_id" in item for item in errors)


def test_count_status_handles_non_integer_counts_without_crashing():
    document = copy.deepcopy(BASE)
    document["exam_sections"][0]["announced_question_count"] = "one"
    document["syllabus_rows"][0]["announced_question_count"] = "one"
    outcome = result(document)
    assert outcome["schema_errors"]
    assert outcome["derived_count_status"] == "not_comparable"


def test_validate_document_returns_schema_and_semantic_diagnostics_for_bad_ids():
    document = copy.deepcopy(BASE)
    document["exam_sections"][0]["section_id"] = {"bad": "id"}
    document["syllabus_rows"][0]["section_id"] = {"bad": "id"}
    outcome = result(document)
    assert outcome["schema_errors"]
    assert outcome["semantic_errors"]
    assert outcome["valid"] is False
