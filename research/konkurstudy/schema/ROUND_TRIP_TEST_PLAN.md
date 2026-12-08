# Stage S4 — Round-trip Preservation Test Plan

Status: design and synthetic-fixture preparation only. No round-trip implementation, adapter execution, pilot conversion, or production operation is authorized by this artifact.

## 1. Objective

Verify that a Schema v1 exam document and its separate Mapping Manifest can be serialized and parsed without losing or silently changing represented data.

The test is about preservation across serialization, not about whether source extraction, topic classification, page mapping, or adapter decisions are factually correct.

## 2. Scope and safety boundaries

In scope:
- A fully synthetic Schema v1 document fixture and a separate synthetic Mapping Manifest fixture.
- A written test contract for document and manifest round-trip behavior.
- Exact preservation checks for Persian text, evidence strings, URLs, identifiers, page ranges, arrays, numbers, and explicit nulls.
- A comparison method that distinguishes JSON data equality from byte-for-byte file equality.

Out of scope:
- Editing Schema v1 or validator.py.
- Implementing the Adapter or a round-trip runner.
- Converting any of the four real pilot JSON files.
- Reading, moving, renaming, or modifying source PDFs.
- Updating the operational bot, database, VPS, server, or main branch.
- Claiming that round-trip success proves PDF extraction or subject/topic classification is correct.

All work must remain on `research/konkurstudy-1405-1406`. Real pilot JSON files remain read-only.

## 3. Preservation contract

### 3.1 Schema v1 document

After JSON UTF-8 serialization and parsing, the resulting data structure must be deeply equal to the original parsed structure.

The following must be preserved exactly at the data-value level:
- Persian strings, including `exam_date_fa`, subject/topic labels, `page_range_source_text`, evidence `raw_text`, and QA issue text.
- String contents including punctuation and whitespace inside strings.
- URLs, identifiers, enum values, and confidence reasons.
- Integer values and page-range endpoints.
- Array membership and array order.
- Explicit `null` values; null must not become zero, an empty string, an omitted property, or a guessed value.
- Empty arrays must remain empty arrays.

JSON object key order, indentation, line endings, and equivalent escape spellings (for example a literal Persian character versus its valid Unicode escape) are not semantic data and are not required to remain byte-identical. The decoded string value must remain identical.

### 3.2 Mapping Manifest

The Mapping Manifest is separate from the Schema v1 document. It must be round-tripped independently and retain, at minimum, every field required by `ADAPTER_V1_CONTRACT.md`:
- source file identity and source SHA-256;
- source JSON Pointer and exact source value;
- target JSON Pointer and target value;
- mapping rule ID and registry version;
- mapping status and reason;
- related evidence identifier, where available;
- Adapter version and target Schema ID.

The manifest must not be silently folded into the Schema v1 document, whose objects reject undeclared properties.

The synthetic manifest fixture uses an all-zero SHA-256 sentinel explicitly marked as non-real. It is only a preservation test value and must never be treated as the digest of a source file.

### 3.3 No silent normalization

Round-trip code must not:
- normalize Persian digits, Arabic/Persian letter variants, punctuation, or whitespace during a preservation test;
- convert null to zero, empty string, or missing property;
- reorder arrays;
- recalculate or overwrite counts;
- repair mismatches or fill unknown values;
- rewrite evidence text or promote a summary to verbatim source text.

Normalization, if later required by the Adapter, is a separate explicit transformation and must be recorded in the manifest with the original value and rule.

## 4. Planned test cases

| ID | Test | Expected result |
|---|---|---|
| RT01 | Parse the synthetic Schema v1 fixture and validate it structurally and semantically | PASS |
| RT02 | Serialize, parse, serialize, and parse the document again | Final parsed object deeply equals the initial parsed object |
| RT03 | Preserve Persian evidence `raw_text`, source wording, and punctuation | Exact decoded string equality |
| RT04 | Preserve all explicit nulls, including ISO date, optional metadata, and unknown question counts | Null remains null at the same JSON Pointer |
| RT05 | Preserve page-range integers and the original page-range source text | Exact values and array order retained |
| RT06 | Preserve IDs, URLs, enums, confidence reasons, and QA issue strings | Exact value equality |
| RT07 | Preserve array ordering for sections, syllabus rows, page ranges, evidence, and evidence references | Same ordered sequences |
| RT08 | Round-trip the synthetic Mapping Manifest independently | Deep equality; every source and target value remains available |
| RT09 | Ensure object formatting differences do not cause false failures | Compare parsed data, not raw JSON bytes |
| RT10 | Inject deliberate mutations in temporary in-memory copies (for example null to 0 or a changed Persian character) | Preservation comparator detects each difference |
| RT11 | Ensure no real pilot file is an input to either round-trip test | Test inventory contains only the two synthetic fixtures |
| RT12 | Confirm protected source artifacts remain untouched | No source, pilot, Schema, validator, or operational artifact modified; only explicitly approved S4 documentation and synthetic fixtures may be committed on the research branch |

## 5. Comparison algorithm requirements

The future runner should:
1. Read each fixture as UTF-8 JSON.
2. Keep an in-memory deep copy of each parsed object as its baseline.
3. Serialize to UTF-8 JSON in a temporary test location.
4. Parse the serialized output.
5. Serialize and parse one more time.
6. Compare the final parsed object with its baseline using deep structural equality.
7. On failure, report the smallest differing JSON Pointer and show expected/actual types and values without truncating Persian text.
8. Run explicit assertions for null-preservation, raw-text equality, array ordering, and manifest preservation.
9. Never write to either fixture or any source/pilot file.

The comparison must distinguish a missing property from a property whose value is null. It must also detect a changed string code point or changed trailing whitespace.

## 6. Synthetic fixtures

Schema v1 document:
- `research/konkurstudy/tests/schema-v1/roundtrip-preservation-v1.json`

Mapping Manifest:
- `research/konkurstudy/tests/schema-v1/roundtrip-manifest.synthetic.json`

Both are synthetic. The document uses reserved `example.invalid` URLs. The manifest contains a clearly labelled all-zero SHA sentinel, not a real digest. Neither fixture is a real exam or source artifact and neither may be counted as collected exam data.

## 7. Acceptance criteria

S4 design is ready for implementation planning only when:
- the synthetic Schema v1 document validates against the existing Schema v1 and semantic validator;
- both fixtures parse as JSON and have explicit expected round-trip outcomes;
- all planned test cases have explicit expected outcomes;
- preservation semantics are unambiguous;
- no real pilot or source file is modified;
- the plan clearly states that round-trip success does not establish extraction accuracy.

Execution of the round-trip runner, Adapter implementation, and any conversion of real pilot files require a separate stage decision after this design is reviewed.

## 8. Known limitations and open decisions

- Schema v1 does not define a schema for the separate Mapping Manifest. Its formal schema may be designed in a later, separately approved task.
- These fixtures test preservation of represented values, not the correctness of mapping from legacy pilot v0.1 fields.
- A successful round-trip cannot verify that a page number refers to the correct page in a textbook or PDF.
- No PDF bytes, actual question text, or answer-key pairing are represented by these synthetic fixtures.
