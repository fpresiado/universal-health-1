# Migration coordination note (agent A)

Status: coordination only. No migration action has been taken. No file has been moved, merged or copied from womens-health or pediatric-health. Those branches have not been touched. Future owns the architecture.

## 1. Items for Future (future/medical-governance)

| ID | Item | Evidence | Requested decision |
|---|---|---|---|
| M-1 | Schema has no `draft_unreviewed` status | schemas/medical-record.schema.json on f65003b; status enum | Add an explicit draft status or confirm "draft" is the intended unreviewed state |
| M-2 | Schema has no AI-assisted label field | same schema; top-level additionalProperties false | Add a field, or confirm the title and limitations convention |
| M-3 | Validator refuses advanced statuses "until independent approval verification is implemented" | tools/validate_records.py | Confirm the approval path is out of scope for this branch |
| M-4 | Validator returns "Records inspected: 0 / No structured records" on a branch with no records/ directory | scratch run of f65003b | Note that a zero-record pass is not coverage |
| M-5 | jsonschema pin 4.25.1; 4.26.0 installed | requirements | Confirm the pin |
| M-6 | Main README claims ("peer-reviewed at consultant level", "medically verified") | PHASE1_FINDINGS U-1, C-8 | Approve or reject research/README_PROPOSED.md |
| M-7 | README status of pediatric-health: "Active" on pediatric-health vs "Planned" on main | PHASE1_FINDINGS C-7, D-2 | Choose one |
| M-8 | Duplicate content across branches: postpartum (D-3), translations of pediatric topics (D-4), safe sleep (D-6), EPDS thresholds (D-5) | PHASE1_FINDINGS section 1 | Decide canonical location per topic; no move until decided |
| M-9 | Translations are not mirrors of the English files (different doses and thresholds) | PHASE1_FINDINGS C-3 to C-6 | Decide whether translations are kept, retired or re-sourced |
| M-10 | GuardianNest provenance and licence | OWNER_QUESTIONS 5 | Owner to supply |
| M-11 | Legacy path for branch merge (governance/MIGRATION.md) | future/medical-governance | Decide only when owner chooses merge (OWNER_QUESTIONS 3) |
| M-12 | Evidence enum has no value for "no grade stated by the cited source" or for an authoritative agency statement. The schema and governance docs define no enum value. 308 claims therefore use `insufficient` as a fallback, which can be read as a finding that the evidence is insufficient. | schemas/medical-record.schema.json claims[].evidence (origin/future/medical-governance); research/governance/EVIDENCE_GRADING_AUDIT.md sections 1, 4, 6 | Decide: add a value for source-gives-no-grade (or agency statement), or keep `insufficient` with the mandatory grading line that agent A and B apply to every claim. Schema not changed by agent A. |

## 2. Rules for any future migration (from the brief and lead instructions)

- Do not move, merge or copy womens-health or pediatric-health content without Future's decision and the owner's answer to OWNER_QUESTIONS 3.
- Do not change those branches.
- Do not edit main or merge to main.
- A migration decision is recorded with the date and the evidence it relies on.

## 3. Agent B interface

Agent B's condition and traditional-medicine records go under research/records/ on this branch. Those records do not migrate anything. They are drafts under the draft policy (D-005 in .futureai/DECISIONS_AND_BLOCKED.md).

## 4. Blocked items for this note

- Migration execution: owner and Future decision (not started).
- Schema changes: Future (not made by the worker).
