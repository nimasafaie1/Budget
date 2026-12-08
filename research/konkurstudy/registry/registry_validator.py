"""Structural and semantic validation plus exact entity resolution for registry v1.

Standard-library only. This module does not assign codes or approve entities.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path
from typing import Any

ROOT_KEYS = {
    "registry_schema_version", "registry_version", "normalization_policy",
    "code_policy", "entities", "change_log",
}
ENTITY_KEYS = {
    "entity_id", "entity_type", "code", "canonical_name_fa", "status",
    "aliases", "evidence", "confidence", "created_in_version",
    "approved_by", "approved_at", "deprecated_at",
    "replacement_entity_id", "notes",
}
EVIDENCE_KEYS = {
    "evidence_id", "source_type", "source_ref", "locator",
    "observed_value", "observed_at", "confidence", "supports",
}
CODE_RE = re.compile(r"^(INST|FIELD)_[A-Z0-9_]+$")
PREFIX = {"institution": "INST_", "field": "FIELD_"}
STATUSES = {"proposed", "approved", "deprecated"}
CONFIDENCE = {"high", "medium", "low", "unknown"}


def normalize(value: str, policy: str = "NFC_TRIM_V1") -> str:
    if policy != "NFC_TRIM_V1":
        raise ValueError(f"unsupported normalization policy: {policy}")
    return unicodedata.normalize("NFC", value).strip()


def _is_nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def validate_registry(document: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(document, dict):
        return ["root must be an object"]
    if set(document) != ROOT_KEYS:
        errors.append("root keys mismatch")
    if document.get("registry_schema_version") != "1.0":
        errors.append("unsupported registry_schema_version")
    if not _is_nonempty_string(document.get("registry_version")):
        errors.append("registry_version must be non-empty")
    if document.get("normalization_policy") != "NFC_TRIM_V1":
        errors.append("unsupported normalization_policy")

    policy = document.get("code_policy")
    expected_policy = {
        "global_uniqueness": True,
        "institution_prefix": "INST_",
        "field_prefix": "FIELD_",
        "pattern": "^(INST|FIELD)_[A-Z0-9_]+$",
        "reuse_deprecated_codes": False,
    }
    if policy != expected_policy:
        errors.append("code_policy mismatch")

    entities = document.get("entities")
    if not isinstance(entities, list):
        return errors + ["entities must be an array"]

    entity_ids: set[str] = set()
    evidence_ids: set[str] = set()
    codes: set[str] = set()
    names: dict[str, str] = {}
    entity_by_id: dict[str, dict[str, Any]] = {}

    for index, entity in enumerate(entities):
        where = f"entities[{index}]"
        if not isinstance(entity, dict):
            errors.append(f"{where} must be an object")
            continue
        if set(entity) != ENTITY_KEYS:
            errors.append(f"{where} keys mismatch")
        entity_id = entity.get("entity_id")
        if not _is_nonempty_string(entity_id):
            errors.append(f"{where} entity_id invalid")
        elif entity_id in entity_ids:
            errors.append(f"duplicate entity_id: {entity_id}")
        else:
            entity_ids.add(entity_id)
            entity_by_id[entity_id] = entity

        kind = entity.get("entity_type")
        if not isinstance(kind, str) or kind not in PREFIX:
            errors.append(f"{where} entity_type invalid")
        status = entity.get("status")
        if not isinstance(status, str) or status not in STATUSES:
            errors.append(f"{where} status invalid")
        if not _is_nonempty_string(entity.get("canonical_name_fa")):
            errors.append(f"{where} canonical_name_fa invalid")
        if not isinstance(entity.get("confidence"), str) or entity.get("confidence") not in CONFIDENCE:
            errors.append(f"{where} confidence invalid")
        if not _is_nonempty_string(entity.get("created_in_version")):
            errors.append(f"{where} created_in_version invalid")
        if not isinstance(entity.get("notes"), list) or not all(
            isinstance(note, str) for note in entity.get("notes", [])
        ):
            errors.append(f"{where} notes must be an array of strings")

        code = entity.get("code")
        if status == "proposed":
            if code is not None:
                errors.append(f"{where} proposed entity must have code=null")
            if entity.get("approved_by") is not None or entity.get("approved_at") is not None:
                errors.append(f"{where} proposed entity cannot have approval metadata")
        elif status == "approved":
            if not _is_nonempty_string(code):
                errors.append(f"{where} approved entity requires code")
            if not _is_nonempty_string(entity.get("approved_by")):
                errors.append(f"{where} approved entity requires approved_by")
            try:
                date.fromisoformat(entity.get("approved_at", ""))
            except (TypeError, ValueError):
                errors.append(f"{where} approved_at must be ISO date")
        elif status == "deprecated":
            if entity.get("deprecated_at") is None:
                errors.append(f"{where} deprecated entity requires deprecated_at")
            else:
                try:
                    date.fromisoformat(entity["deprecated_at"])
                except (TypeError, ValueError):
                    errors.append(f"{where} deprecated_at must be ISO date")

        if code is not None:
            if not _is_nonempty_string(code) or not CODE_RE.fullmatch(code):
                errors.append(f"{where} code format invalid")
            else:
                if isinstance(kind, str) and kind in PREFIX and not code.startswith(PREFIX[kind]):
                    errors.append(f"{where} code prefix mismatch")
                if code in codes:
                    errors.append(f"duplicate global code: {code}")
                codes.add(code)

        canonical = entity.get("canonical_name_fa")
        if _is_nonempty_string(canonical):
            key = normalize(canonical)
            if key in names:
                errors.append(f"canonical/alias collision: {key}")
            names[key] = entity_id

        evidence = entity.get("evidence")
        if not isinstance(evidence, list) or not evidence:
            errors.append(f"{where} evidence must be a non-empty array")
            evidence = []
        local_evidence: dict[str, dict[str, Any]] = {}
        for e_index, item in enumerate(evidence):
            ewhere = f"{where}.evidence[{e_index}]"
            if not isinstance(item, dict):
                errors.append(f"{ewhere} must be an object")
                continue
            if set(item) != EVIDENCE_KEYS:
                errors.append(f"{ewhere} keys mismatch")
            eid = item.get("evidence_id")
            if not _is_nonempty_string(eid):
                errors.append(f"{ewhere} evidence_id invalid")
            elif eid in evidence_ids:
                errors.append(f"duplicate evidence_id: {eid}")
            else:
                evidence_ids.add(eid)
                local_evidence[eid] = item
            for key in ("source_type", "source_ref", "locator", "observed_value"):
                if not _is_nonempty_string(item.get(key)):
                    errors.append(f"{ewhere} {key} invalid")
            if not isinstance(item.get("confidence"), str) or item.get("confidence") not in CONFIDENCE:
                errors.append(f"{ewhere} confidence invalid")
            if not isinstance(item.get("supports"), str) or item.get("supports") not in {"canonical_name", "alias"}:
                errors.append(f"{ewhere} supports invalid")
        canonical_evidence = [item for item in local_evidence.values() if item.get("supports") == "canonical_name"]
        if not canonical_evidence:
            errors.append(f"{where} canonical name lacks evidence")
        elif _is_nonempty_string(canonical):
            if not any(isinstance(item.get("observed_value"), str) and normalize(item["observed_value"]) == normalize(canonical) for item in canonical_evidence):
                errors.append(f"{where} canonical evidence value mismatch")

        aliases = entity.get("aliases")
        if not isinstance(aliases, list):
            errors.append(f"{where} aliases must be an array")
            aliases = []
        for a_index, alias in enumerate(aliases):
            awhere = f"{where}.aliases[{a_index}]"
            if not isinstance(alias, dict) or set(alias) != {"value", "evidence_ids"}:
                errors.append(f"{awhere} shape invalid")
                continue
            value = alias.get("value")
            refs = alias.get("evidence_ids")
            if not _is_nonempty_string(value):
                errors.append(f"{awhere} value invalid")
                continue
            if not isinstance(refs, list) or not refs:
                errors.append(f"{awhere} evidence_ids must be non-empty")
            elif any(not isinstance(ref, str) or ref not in local_evidence or local_evidence[ref].get("supports") != "alias" or not isinstance(local_evidence[ref].get("observed_value"), str) or normalize(local_evidence[ref]["observed_value"]) != normalize(value) for ref in refs):
                errors.append(f"{awhere} evidence reference invalid")
            key = normalize(value)
            if key in names:
                errors.append(f"canonical/alias collision: {key}")
            names[key] = entity_id

    # Cross-record checks after all entity IDs are known.
    for index, entity in enumerate(entities):
        if not isinstance(entity, dict):
            continue
        replacement = entity.get("replacement_entity_id")
        if replacement is not None:
            target = entity_by_id.get(replacement) if isinstance(replacement, str) else None
            if target is None:
                errors.append(f"entities[{index}] replacement_entity_id missing")
            elif target.get("entity_type") != entity.get("entity_type"):
                errors.append(f"entities[{index}] replacement entity_type mismatch")
        if entity.get("status") != "deprecated" and entity.get("deprecated_at") is not None:
            errors.append(f"entities[{index}] non-deprecated entity has deprecated_at")

    change_log = document.get("change_log")
    if not isinstance(change_log, list):
        errors.append("change_log must be an array")
    else:
        for index, entry in enumerate(change_log):
            if not isinstance(entry, dict):
                errors.append(f"change_log[{index}] must be an object")
                continue
            required = {"change_id", "registry_version", "changed_at", "approved_by", "reason", "entity_ids"}
            if set(entry) != required:
                errors.append(f"change_log[{index}] keys mismatch")
            referenced_ids = entry.get("entity_ids", [])
            if not isinstance(referenced_ids, list) or any(not isinstance(entity_id, str) or entity_id not in entity_ids for entity_id in referenced_ids):
                errors.append(f"change_log[{index}] references unknown entity")
    return errors


def resolve_entity(
    document: dict[str, Any], entity_type: str, source_value: str
) -> dict[str, Any]:
    """Resolve exact canonical/alias only; every non-resolved result is blocking."""
    base = {"source_value": source_value, "registry_version": document.get("registry_version")}
    if not isinstance(entity_type, str) or entity_type not in PREFIX:
        return {**base, "status": "invalid_entity_type", "blocking": True}
    if not isinstance(source_value, str) or not source_value.strip():
        return {**base, "status": "invalid_source_value", "blocking": True}
    try:
        key = normalize(source_value, document.get("normalization_policy", ""))
    except ValueError:
        return {**base, "status": "unsupported_normalization_policy", "blocking": True}

    matches: list[tuple[dict[str, Any], str]] = []
    for entity in document.get("entities", []):
        if not isinstance(entity, dict):
            continue
        if normalize(str(entity.get("canonical_name_fa", ""))) == key:
            matches.append((entity, "canonical"))
            continue
        for alias in entity.get("aliases", []):
            if isinstance(alias, dict) and normalize(str(alias.get("value", ""))) == key:
                matches.append((entity, "alias"))
                break

    if not matches:
        return {**base, "status": "unknown_entity", "blocking": True}
    if len(matches) > 1:
        return {**base, "status": "ambiguous_entity", "blocking": True}

    entity, matched_by = matches[0]
    if entity.get("entity_type") != entity_type:
        return {**base, "status": "entity_type_mismatch", "blocking": True}
    if entity.get("status") == "deprecated":
        return {**base, "status": "deprecated_entity", "blocking": True, "entity_id": entity.get("entity_id")}
    if entity.get("status") != "approved":
        return {**base, "status": "entity_not_approved", "blocking": True, "entity_id": entity.get("entity_id")}

    return {
        **base,
        "status": "resolved",
        "blocking": False,
        "entity_id": entity["entity_id"],
        "entity_type": entity_type,
        "code": entity["code"],
        "canonical_name_fa": entity["canonical_name_fa"],
        "matched_by": matched_by,
    }


def load_registry(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if len(args) != 1:
        print("usage: python registry_validator.py PATH_TO_REGISTRY.json", file=sys.stderr)
        return 2
    try:
        document = load_registry(args[0])
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate_registry(document)
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        return 1
    print("VALID")
    print(f"registry_version={document['registry_version']}")
    print(f"entity_count={len(document['entities'])}")
    blocked = sum(
        resolve_entity(document, entity["entity_type"], entity["canonical_name_fa"])["blocking"]
        for entity in document["entities"]
    )
    print(f"proposed_or_blocked_entity_count={blocked}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
