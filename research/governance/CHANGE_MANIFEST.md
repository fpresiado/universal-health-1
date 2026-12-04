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

| research/sources/CITATION_VALIDATION.md | A | created, updated | Sections 1 to 5 (first pass); 6 (second pass, replacements, ICD-11 log); 7 (104 agent B URLs) | current |
| research/sources/SOURCE_REGISTER.md | A | updated | Sections 5, 6, 7 (retrieval status; agent B sources; second pass) | current |
| research/safety/SAFETY_AUDIT.md | A | updated | Section 3: source check S-1 to S-17 (CONFLICT 6, PARTIAL 3, NOT RESOLVED 4, NOT SUPPORTED 2, CONSISTENT 1, BLOCKED 1) | current |
| research/COVERAGE_CHECKLIST.md | A | updated | Sections E and F: ICD-11 attempts (no rows replaced), agent B counts | current |
| research/governance/UNRESOLVED_REGISTER.md | A | updated | UR-24 to UR-28 (agent B contradictions) | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | updated | Evidence pointers per CRQ; CRQ-048 to CRQ-050 added; all open, reviewers 0 | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | updated | D-017 to D-027; [!] D-021 to D-023 | current |

## Validation

- tools/validate_records.py: run on a scratch copy (records/ directory). Result recorded in CHECKPOINT_LATEST.md. Zero records is a vacuous pass and is labelled as such.
- Link and field checks: pending for each commit.

## Files in the research branch not owned by agent A

- research/records/ and research/batches/B_*.md: agent B. Not edited by agent A.

## Second pass additions, 2026-12-04 (agent A)

- research/governance/EVIDENCE_GRADING_AUDIT.md: new. Claim-by-claim grading audit, enum meaning, mandatory grading line template.
- research/governance/EVIDENCE_GRADING_PROPOSALS.json: new. Per-claim proposed value and grading_line for the 323 claims (for agent B to apply).
- research/governance/UNRESOLVED_REGISTER.md (UR-32), research/governance/CLINICAL_REVIEW_QUEUE.md (CRQ-051, CRQ-052), research/governance/MIGRATION_COORDINATION.md (M-12), research/COVERAGE_CHECKLIST.md (section B name status; section G), research/sources/CITATION_VALIDATION.md (section 8), research/sources/SOURCE_REGISTER.md (SR-18), research/CHECKPOINT_LATEST.md, state.json, .futureai/work_queue.md, .futureai/DECISIONS_AND_BLOCKED.md (D-028 to D-030).
- Not changed by agent A: research/records/** (agent B owns; A-B.3 assigns the application) and research/batches/**.

## Preservation check (agent A, 2026-12-04; commands and output)

Command: git ls-remote / git rev-parse origin/<branch> and comparison with recorded tips.
- main: f5fe7eb (recorded f5fe7eb): SAME
- pediatric-health: 5ca8ade (recorded 5ca8ade): SAME
- womens-health: 46d24c2 (recorded 46d24c2): SAME
- future/medical-governance: 6d4f49d: changed by its owner, not by workers (lead audit 76a4605)

Command: git log origin/main..HEAD -- <path> for pediatric-health, womens-health, governance, schemas, README.md: 0 commits each (no research-branch commit touches these paths).

Command: git diff --name-status origin/main HEAD | awk '$1!="A"': no output (all changes against main are additions).
Command: git diff --stat origin/main HEAD: 99 files changed, 12679 insertions(+); 0 deletions.
Files outside research/, .futureai/, state.json and tools/ on this branch: BIBLE.md, BLUEPRINT.md, DEVELOPER_NOTES.md, recovery/HANDOFF.md (all additions).
