"""Independent structural and semantic validator for ChapAlma Schema v1."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


def load_json(path: str | Path) -> Any:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_schema(schema: dict[str, Any]) -> None:
    Draft202012Validator.check_schema(schema)


def _duplicates(values: list[str]) -> list[str]:
    seen, duplicates = set(), []
    for value in values:
        if value in seen and value not in duplicates:
            duplicates.append(value)
        seen.add(value)
    return duplicates


def semantic_errors(document: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    sections = document.get("exam_sections", [])
    rows = document.get("syllabus_rows", [])
    evidence = document.get("evidence", [])
    actual = document.get("actual_paper_distribution", [])

    section_ids = [x.get("section_id") for x in sections if isinstance(x, dict)]
    row_ids = [x.get("syllabus_row_id") for x in rows if isinstance(x, dict)]
    evidence_ids = [x.get("evidence_id") for x in evidence if isinstance(x, dict)]
    distribution_ids = [x.get("distribution_id") for x in actual if isinstance(x, dict)]

    for label, values in (
        ("section_id", section_ids),
        ("syllabus_row_id", row_ids),
        ("evidence_id", evidence_ids),
        ("distribution_id", distribution_ids),
    ):
        for duplicate in _duplicates(values):
            errors.append(f"duplicate {label}: {duplicate}")

    section_set, evidence_set = set(section_ids), set(evidence_ids)

    def check_evidence_refs(owner: str, refs: Any) -> None:
        if isinstance(refs, list):
            for ref in refs:
                if ref not in evidence_set:
                    errors.append(f"{owner} references missing evidence_id: {ref}")

    exam = document.get("exam", {})
    if isinstance(exam, dict):
        check_evidence_refs("exam", exam.get("evidence_ids", []))

    for section in sections:
        if isinstance(section, dict):
            check_evidence_refs(
                f"exam_section:{section.get('section_id')}",
                section.get("source_evidence_ids", []),
            )

    for row in rows:
        if not isinstance(row, dict):
            continue
        row_id = row.get("syllabus_row_id")
        if row.get("section_id") not in section_set:
            errors.append(
                f"syllabus_row:{row_id} references missing section_id: {row.get('section_id')}"
            )
        check_evidence_refs(f"syllabus_row:{row_id}", row.get("evidence_ids", []))
        for index, page_range in enumerate(row.get("page_ranges", [])):
            if isinstance(page_range, dict):
                start, end = page_range.get("start"), page_range.get("end")
                if isinstance(start, int) and isinstance(end, int) and end < start:
                    errors.append(
                        f"syllabus_row:{row_id} page_ranges[{index}] has end < start"
                    )

    for item in actual:
        if not isinstance(item, dict):
            continue
        distribution_id = item.get("distribution_id")
        if item.get("section_id") not in section_set:
            errors.append(
                f"actual_distribution:{distribution_id} references missing section_id: {item.get('section_id')}"
            )
        refs = item.get("evidence_ids", [])
        if not refs:
            errors.append(
                f"actual_distribution:{distribution_id} must reference at least one evidence record"
            )
        check_evidence_refs(f"actual_distribution:{distribution_id}", refs)
        source_file = item.get("source_file")
        if isinstance(source_file, dict) and (
            not source_file.get("file_name")
            or not source_file.get("sha256")
            or not source_file.get("page_count")
        ):
            errors.append(
                f"actual_distribution:{distribution_id} has incomplete source_file metadata"
            )

    return errors


def derive_count_status(document: dict[str, Any]) -> str:
    """Derive announced syllabus count status; actual paper counts are excluded."""
    sections = document.get("exam_sections", [])
    rows = document.get("syllabus_rows", [])
    comparable = False

    for section in sections:
        if not isinstance(section, dict):
            continue
        section_id = section.get("section_id")
        section_count = section.get("announced_question_count")
        related = [
            row for row in rows
            if isinstance(row, dict) and row.get("section_id") == section_id
        ]
        if section_count is None or any(
            row.get("announced_question_count") is None for row in related
        ):
            return "incomplete"
        if related:
            comparable = True
            total = sum(row["announced_question_count"] for row in related)
            if total != section_count:
                return "mismatch"

    return "consistent" if comparable else "not_comparable"


def validate_document(schema: dict[str, Any], document: dict[str, Any]) -> dict[str, Any]:
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    schema_errors = sorted(
        validator.iter_errors(document),
        key=lambda error: (list(error.absolute_path), error.message),
    )
    semantic = semantic_errors(document)
    return {
        "schema_errors": [error.message for error in schema_errors],
        "semantic_errors": semantic,
        "derived_count_status": derive_count_status(document),
        "valid": not schema_errors and not semantic,
    }


def main() -> int:
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Validate one ChapAlma Schema v1 JSON document."
    )
    parser.add_argument(
        "--schema",
        default=str(base.parents[1] / "schema" / "exam.schema.json"),
    )
    parser.add_argument("--document", default=str(base / "valid-minimal.json"))
    args = parser.parse_args()

    try:
        schema = load_json(args.schema)
        document = load_json(args.document)
        validate_schema(schema)
        report = validate_document(schema, document)
    except Exception as exc:
        print(json.dumps({"runner_error": str(exc)}, ensure_ascii=False, indent=2))
        return 2

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
