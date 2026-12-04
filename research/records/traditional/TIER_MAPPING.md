# TIER_MAPPING - owner evidence tiers to schema values (agent B, proposed)

Status: PROPOSED by agent B. It adds no schema key. It uses only values that already exist in schemas/medical-record.schema.json on future/medical-governance (head f65003b). Future decides whether the mapping is adopted; the question is queued in MIGRATION_COORDINATION.md through a B- line (see .futureai/work_queue.md).

## Why a mapping is needed

The owner's Phase 5 brief names six tiers. The schema's `claims[].evidence` enum is: high, moderate, low, very_low, traditional_only, mechanistic, conflicting, insufficient, known_harm. The enum does not match the six tiers one-to-one. "Preliminary research" and "unsupported claims" have no direct value. So the owner tier is carried in a mandatory text line inside each claim's `limitations` string, and the enum value is the closest fit.

## The six tiers

| # | Owner tier (brief Phase 5, verbatim) | Mandatory tier line in `limitations` | Schema `evidence` value | Rule for assigning it |
|---|---|---|---|---|
| 1 | established clinical evidence | `TIER 1: established clinical evidence.` | `high` | Only when a retrieved systematic review, guideline or pooled trial data supports the claim and the source is named in the record. Otherwise not assignable. |
| 2 | moderate or limited evidence | `TIER 2: moderate or limited evidence.` | `moderate` when the retrieved source grades it moderate; `low` or `very_low` when it grades it limited or very low | Use the grading the retrieved source itself gives. Do not re-grade. |
| 3 | preliminary research | `TIER 3: preliminary research.` | `mechanistic` when the only retrieved evidence is laboratory, cell or animal work; `insufficient` when the retrieved evidence is early or small human work with no conclusion | Assign only from a retrieved source. |
| 4 | historical or traditional use | `TIER 4: historical or traditional use.` | `traditional_only` | Use when the claim rests on traditional use with no controlled evidence. Never presented as proven. |
| 5 | unsupported claims | `TIER 5: unsupported claim, not endorsed.` | `insufficient` | A tier 5 claim is not written as a claim in the record body. It may be named in the `limitations` line only, labelled as not endorsed, so readers can see it was reviewed. |
| 6 | known harmful practices | `TIER 6: known harmful practice.` | `known_harm` | Use when a retrieved source documents harm. The harm and its source go in the claim text. |

## Rules that apply to every record

1. The tier line is the first sentence of every claim's `limitations` string. It is mandatory. A claim without a tier line is not valid under this mapping.
2. If retrieved sources disagree, set `evidence` to `conflicting`. The tier line then gives the most conservative tier that the retrieved sources support, followed by `CONFLICT:` and one sentence naming the disagreement (Governance README: "Preserve conflicting guidance").
3. Tiers are assigned from retrieved sources only. With no retrieved source, the tier is `UNVERIFIED` and the claim is left out of the record body.
4. Safety fields go in the same `limitations` string, after the tier line, as labelled segments: `TOXICITY:`, `CONTRAINDICATIONS:`, `INTERACTIONS:`. Each segment is either source-backed text with its source id, or `UNVERIFIED (no source retrieved)`. A segment is written as `NOT APPLICABLE: <reason>` only when a source says so.
5. No schema key is added. The schema defines no toxicity, contraindication or interaction field; the text-segment convention above is the only carrier. Whether extra claim keys would validate was not tested (the claim item schema does not set additionalProperties false), so no extra keys are used.
6. A record never carries a review object, a reviewed or approved status, or any reviewer field. Every record title is prefixed `[AI-assisted draft]`, with status `draft` (decision D-005 in .futureai/DECISIONS_AND_BLOCKED.md).

## Open questions for Future and the owner

- Whether `preliminary research` should have its own enum value (schema change: needs a PR).
- Whether `unsupported claim` should have its own enum value.
- Whether the tier line should become a schema field instead of text.

These are queued in MIGRATION_COORDINATION.md through a B- line. They are not decided here.
