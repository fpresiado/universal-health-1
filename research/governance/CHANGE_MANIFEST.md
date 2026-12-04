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
| research/COVERAGE_CHECKLIST.md | A | updated | Section D counts; B output | current |
| research/OWNER_QUESTIONS.md | A | updated | Items 10-16 added; status of 1-9 | current |
| research/audit/PHASE1_STRUCTURE_SCAN_READ.md | A | created | Line-by-line read of 18 files (sections 1-18) | current |
| state.json | A | updated | Phase status, counts, last commit | current |
| research/CHECKPOINT_LATEST.md | A | updated | Checkpoint with counts and commit reference | current (see file) |

| research/governance/CORRECTION_NOTES.md | A | created | IC-01 to IC-35 and XC-01 to XC-17: contradictions, no correction made | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | updated | CRQ-022 to CRQ-047 added | current |
| research/safety/SAFETY_AUDIT.md | A | updated | Section 2: proposed S-18 to S-33 (S-30 unused) | current |
| research/governance/UNRESOLVED_REGISTER.md | A | updated | UR-18 closed; UR-19 to UR-23 added | current |
| research/INDEX.md | A | created (phase 7 index) | Index of research files and owners | current |

| research/sources/CITATION_VALIDATION.md | A | created | Per-URL fetch results 2026-12-04: 47 A URLs (20 fetched, 1 attempt failed, 26 not fetched), 19 B URLs, other pages | current |
| research/sources/SOURCE_REGISTER.md | A | updated | Section 5 (2026-12-04 retrieval status), section 6 (agent B sources) | current |
| research/safety/SAFETY_AUDIT.md | A | updated | Section 3: source check S-1 to S-17 (CONFLICT 6, PARTIAL 3, NOT RESOLVED 4, NOT SUPPORTED 2, CONSISTENT 1, BLOCKED 1) | current |
| research/COVERAGE_CHECKLIST.md | A | updated | Section E: ICD-11 attempt (no rows replaced), agent B counts | current |
| research/governance/UNRESOLVED_REGISTER.md | A | updated | UR-24 to UR-28 (agent B contradictions) | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | updated | Evidence pointers per CRQ (2026-12-04); entries still open, reviewers 0 | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | updated | D-017 to D-020; [!] D-021 to D-023 | current |

## Validation

- tools/validate_records.py: run on a scratch copy (records/ directory). Result recorded in CHECKPOINT_LATEST.md. Zero records is a vacuous pass and is labelled as such.
- Link and field checks: pending for each commit.

## Files in the research branch not owned by agent A

- research/records/ and research/batches/B_*.md: agent B. Not edited by agent A.
