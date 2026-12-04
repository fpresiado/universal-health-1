# Change manifest (agent A, branch ccr-8ffb3a5e-1spkyk)

Lists every file this worker created or changed on the research branch, with the owner and the status. Commit hashes are in research/CHECKPOINT_LATEST.md, which names the commit for each batch.

No change has been made to main, future/medical-governance, womens-health or pediatric-health. No existing content file has been edited.

| File | Owner | Action | Purpose | Status |
|---|---|---|---|---|
| .futureai/DECISIONS_AND_BLOCKED.md | A | created | Decisions and [!] owner items | current |
| .futureai/work_queue.md | A | created, updated | Queue with [ ], [x] proof, [!] | current |
| research/safety/SAFETY_AUDIT.md | A | created | S-1 to S-17 register | current |
| research/sources/SOURCE_REGISTER.md | A | created | Source register and access attempts | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | created | CRQ-001 to CRQ-021; reviewers none | current |
| research/governance/UNRESOLVED_REGISTER.md | A | created | UR-01 to UR-18 | current |
| research/governance/KIT_EVALUATION.md | A | created | Kit licence UNKNOWN; components | current |
| research/governance/MIGRATION_COORDINATION.md | A | created | Items for Future; no migration | current |
| research/README_PROPOSED.md | A | created | Replacement README text; main not edited | current |
| research/governance/CHANGE_MANIFEST.md | A | created | This file | current |
| research/COVERAGE_CHECKLIST.md | A | updated (planned) | Real counts; B output | pending |
| research/OWNER_QUESTIONS.md | A | updated (planned) | New items; answered items | pending |
| research/audit/PHASE1_STRUCTURE_SCAN_READ.md | A | created (planned) | Line-by-line read of 18 files | pending |
| state.json | A | updated (planned) | Phase status, last commit | pending |
| research/CHECKPOINT_LATEST.md | A | created (planned) | Checkpoint | pending |

## Validation

- tools/validate_records.py: run on a scratch copy (records/ directory). Result recorded in CHECKPOINT_LATEST.md. Zero records is a vacuous pass and is labelled as such.
- Link and field checks: pending for each commit.

## Files in the research branch not owned by agent A

- research/records/ and research/batches/B_*.md: agent B. Not edited by agent A.
