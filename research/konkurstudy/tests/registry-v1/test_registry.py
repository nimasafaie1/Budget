import copy
import json
import sys
import unittest
from pathlib import Path

REGISTRY_DIR = Path(__file__).resolve().parents[2] / "registry"
sys.path.insert(0, str(REGISTRY_DIR))
from registry_validator import normalize, resolve_entity, validate_registry  # noqa: E402

FIXTURE_PATH = REGISTRY_DIR / "entity-code-registry.v1.json"


def load_fixture():
    return json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))


def approved_fixture():
    doc = load_fixture()
    for entity in doc["entities"]:
        entity["status"] = "approved"
        entity["code"] = ("INST_KANOON" if entity["entity_type"] == "institution" else
                          {"field.experimental": "FIELD_EXPERIMENTAL",
                           "field.mathematics": "FIELD_MATHEMATICS",
                           "field.humanities": "FIELD_HUMANITIES"}[entity["entity_id"]])
        entity["approved_by"] = "test-approver"
        entity["approved_at"] = "2026-12-08"
    return doc


class RegistryV1Tests(unittest.TestCase):
    def test_r01_proposed_fixture_is_valid(self):
        self.assertEqual(validate_registry(load_fixture()), [])

    def test_r02_unsupported_schema_version_fails(self):
        doc = load_fixture()
        doc["registry_schema_version"] = "9.0"
        self.assertTrue(any("unsupported registry_schema_version" in e for e in validate_registry(doc)))

    def test_r03_unknown_root_key_fails(self):
        doc = load_fixture()
        doc["surprise"] = True
        self.assertIn("root keys mismatch", validate_registry(doc))

    def test_r04_invalid_entity_type_fails(self):
        doc = load_fixture()
        doc["entities"][0]["entity_type"] = "subject"
        self.assertTrue(any("entity_type invalid" in e for e in validate_registry(doc)))

    def test_r05_invalid_status_fails(self):
        doc = load_fixture()
        doc["entities"][0]["status"] = "active"
        self.assertTrue(any("status invalid" in e for e in validate_registry(doc)))

    def test_r06_duplicate_entity_id_fails(self):
        doc = load_fixture()
        doc["entities"][1]["entity_id"] = doc["entities"][0]["entity_id"]
        self.assertTrue(any("duplicate entity_id" in e for e in validate_registry(doc)))

    def test_r07_duplicate_code_within_same_entity_type_fails(self):
        doc = approved_fixture()
        doc["entities"][2]["code"] = doc["entities"][1]["code"]
        self.assertTrue(any("duplicate global code" in e for e in validate_registry(doc)))

    def test_r08_global_code_uniqueness_cross_types(self):
        doc = approved_fixture()
        doc["entities"][1]["code"] = doc["entities"][0]["code"]
        errors = validate_registry(doc)
        self.assertTrue(any("duplicate global code" in e for e in errors))
        self.assertTrue(any("code prefix mismatch" in e for e in errors))

    def test_r09_proposed_null_code_passes(self):
        self.assertEqual(validate_registry(load_fixture()), [])

    def test_r10_proposed_non_null_code_fails(self):
        doc = load_fixture()
        doc["entities"][0]["code"] = "INST_KANOON"
        self.assertTrue(any("proposed entity must have code=null" in e for e in validate_registry(doc)))

    def test_r11_approved_missing_code_fails(self):
        doc = approved_fixture()
        doc["entities"][0]["code"] = None
        self.assertTrue(any("approved entity requires code" in e for e in validate_registry(doc)))

    def test_r12_approved_valid_record_passes(self):
        self.assertEqual(validate_registry(approved_fixture()), [])

    def test_r13_deprecated_entity_is_blocked(self):
        doc = approved_fixture()
        entity = doc["entities"][0]
        entity["status"] = "deprecated"
        entity["deprecated_at"] = "2026-12-08"
        result = resolve_entity(doc, "institution", "قلم‌چی")
        self.assertEqual(result["status"], "deprecated_entity")
        self.assertTrue(result["blocking"])

    def test_r14_deprecated_code_cannot_be_reused(self):
        doc = approved_fixture()
        doc["entities"][0]["status"] = "deprecated"
        doc["entities"][0]["deprecated_at"] = "2026-12-08"
        doc["entities"][1]["code"] = doc["entities"][0]["code"]
        self.assertTrue(any("duplicate global code" in e for e in validate_registry(doc)))

    def test_r15_wrong_prefix_fails(self):
        doc = approved_fixture()
        doc["entities"][1]["code"] = "INST_EXPERIMENTAL"
        self.assertTrue(any("code prefix mismatch" in e for e in validate_registry(doc)))

    def test_r16_invalid_code_characters_fail(self):
        doc = approved_fixture()
        doc["entities"][0]["code"] = "INST_kanoon-1"
        self.assertTrue(any("code format invalid" in e for e in validate_registry(doc)))

    def test_r17_exact_canonical_resolves(self):
        result = resolve_entity(approved_fixture(), "institution", "قلم‌چی")
        self.assertEqual(result["status"], "resolved")
        self.assertEqual(result["matched_by"], "canonical")
        self.assertEqual(result["code"], "INST_KANOON")

    def test_r18_exact_approved_alias_resolves(self):
        doc = approved_fixture()
        entity = doc["entities"][0]
        entity["evidence"].append({
            "evidence_id": "ev-alias-kanoon", "source_type": "official_document",
            "source_ref": "https://example.invalid/official", "locator": "title",
            "observed_value": "نام جایگزین", "observed_at": None,
            "confidence": "medium", "supports": "alias"
        })
        entity["aliases"].append({"value": "نام جایگزین", "evidence_ids": ["ev-alias-kanoon"]})
        self.assertEqual(validate_registry(doc), [])
        result = resolve_entity(doc, "institution", "نام جایگزین")
        self.assertEqual(result["matched_by"], "alias")

    def test_r19_alias_without_evidence_fails(self):
        doc = approved_fixture()
        doc["entities"][0]["aliases"].append({"value": "بی‌شاهد", "evidence_ids": []})
        self.assertTrue(any("evidence_ids must be non-empty" in e for e in validate_registry(doc)))

    def test_r20_duplicate_alias_across_entities_fails(self):
        doc = approved_fixture()
        field_entity = doc["entities"][1]
        field_entity["evidence"].append({
            "evidence_id": "ev-field-exp-alias-collision",
            "source_type": "test_fixture",
            "source_ref": "test://registry/alias-collision",
            "locator": "aliases[0]",
            "observed_value": "قلم‌چی",
            "observed_at": None,
            "confidence": "medium",
            "supports": "alias"
        })
        field_entity["aliases"].append({
            "value": "قلم‌چی",
            "evidence_ids": ["ev-field-exp-alias-collision"]
        })
        errors = validate_registry(doc)
        self.assertTrue(any("canonical/alias collision" in e for e in errors))
        self.assertFalse(any("evidence reference invalid" in e for e in errors))

    def test_r21_fuzzy_typo_does_not_match(self):
        result = resolve_entity(approved_fixture(), "institution", "قلم چی")
        self.assertEqual(result["status"], "unknown_entity")

    def test_r22_nfc_and_trim_normalization(self):
        self.assertEqual(normalize("  قلم‌چی  "), normalize("قلم‌چی"))
        result = resolve_entity(approved_fixture(), "institution", "  قلم‌چی  ")
        self.assertEqual(result["status"], "resolved")

    def test_r23_normalized_collision_is_rejected(self):
        doc = approved_fixture()
        doc["entities"][1]["canonical_name_fa"] = "  قلم‌چی "
        self.assertTrue(any("canonical/alias collision" in e for e in validate_registry(doc)))

    def test_r24_subject_is_not_a_field(self):
        result = resolve_entity(approved_fixture(), "field", "شیمی")
        self.assertEqual(result["status"], "unknown_entity")

    def test_r25_entity_type_mismatch_blocks(self):
        result = resolve_entity(approved_fixture(), "field", "قلم‌چی")
        self.assertEqual(result["status"], "entity_type_mismatch")
        self.assertTrue(result["blocking"])

    def test_r26_resolve_output_contains_manifest_fields(self):
        result = resolve_entity(approved_fixture(), "field", "تجربی")
        for key in ("entity_id", "registry_version", "matched_by", "source_value", "code"):
            self.assertIn(key, result)

    def test_r27_failed_resolution_preserves_raw_value(self):
        raw = "  رشته ناشناخته "
        result = resolve_entity(approved_fixture(), "field", raw)
        self.assertEqual(result["source_value"], raw)
        self.assertTrue(result["blocking"])

    def test_r28_repeat_resolution_is_deterministic(self):
        doc = approved_fixture()
        self.assertEqual(resolve_entity(doc, "field", "تجربی"), resolve_entity(doc, "field", "تجربی"))

    def test_r29_registry_version_is_returned(self):
        doc = approved_fixture()
        doc["registry_version"] = "1.0.1"
        self.assertEqual(resolve_entity(doc, "field", "تجربی")["registry_version"], "1.0.1")

    def test_r30_change_log_unknown_entity_is_rejected(self):
        doc = load_fixture()
        doc["change_log"] = [{
            "change_id": "chg-1", "registry_version": "1.0.1",
            "changed_at": "2026-12-08", "approved_by": "approver",
            "reason": "test", "entity_ids": ["missing.entity"]
        }]
        self.assertTrue(any("references unknown entity" in e for e in validate_registry(doc)))

    def test_all_current_pilot_candidates_remain_blocked(self):
        doc = load_fixture()
        for entity in doc["entities"]:
            result = resolve_entity(doc, entity["entity_type"], entity["canonical_name_fa"])
            self.assertEqual(result["status"], "entity_not_approved")
            self.assertTrue(result["blocking"])
            self.assertIsNone(entity["code"])

    def test_unknown_alias_does_not_resolve(self):
        result = resolve_entity(approved_fixture(), "institution", "قلمچی")
        self.assertEqual(result["status"], "unknown_entity")

    def test_empty_source_is_blocked(self):
        result = resolve_entity(approved_fixture(), "institution", " ")
        self.assertEqual(result["status"], "invalid_source_value")

    def test_unsupported_normalization_policy_is_blocked(self):
        doc = approved_fixture()
        doc["normalization_policy"] = "FUZZY"
        result = resolve_entity(doc, "institution", "قلم‌چی")
        self.assertEqual(result["status"], "unsupported_normalization_policy")


if __name__ == "__main__":
    unittest.main()
