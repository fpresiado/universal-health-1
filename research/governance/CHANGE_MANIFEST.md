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

## Integration pass, 2026-12-04 (agent A, coordinator items 1 to 7)

Branch head before this pass's last commit: 2c85ba1 (see git log). Records: 170 committed (Batch Q14 included; 7 further record files are untracked agent B work and are not counted, D-031). Claims 969. Unique source URLs 328.

Commits by agent A in this pass (in order): 0a9bf6f (full URL run), 1d9ea94 (Phase 7 indexes and check script), d05e047 and 65ae6ce (accuracy, 85 claims; count correction), e8d4f42 (queue rows, NG126 retrieved, UR-33 to UR-35), 394c495 (cross-record contradictions, CRQ-080, UR-36), 5162609 (S-1 to S-4 re-read), 7c79429 (integration: state, licence, legal, committed-record checks), 2c85ba1 (work queue and decisions). Accuracy sample of Batch Q14 (section 3 of ACCURACY_SAMPLES.md) in 7c79429.

Files changed by agent A in this pass (added or edited): research/index/* (new), tools/build_indexes.py (new), tools/check_indexes.py (new), tools/state_check.py (committed-record reading), research/sources/CITATION_VALIDATION.md (sections 9 to 11), research/sources/SOURCE_REGISTER.md (section 4), research/sources/ACCURACY_SAMPLES.md (sections 2 and 3), research/governance/CLINICAL_REVIEW_QUEUE.md (sections 3 and 4; CRQ-053 wording), research/governance/UNRESOLVED_REGISTER.md (UR-33 to UR-36), research/governance/CROSS_RECORD_CONTRADICTIONS.md (new), research/governance/LICENCE_REGISTER.md (section 6), research/governance/LEGAL_RISK_REGISTER.md (update section), research/governance/LICENSE_PROPOSAL.md (new), research/safety/SAFETY_AUDIT.md (section 5), research/INDEX.md, research/COVERAGE_CHECKLIST.md (section H), state.json, .futureai/work_queue.md, .futureai/DECISIONS_AND_BLOCKED.md.

Not changed by agent A: research/records/** (agent B's files), any other branch, main, future/medical-governance, the kit, and any LICENSE file.

Preservation check (2026-12-04, commands and output):

    git fetch -q origin
    origin/main                       f5fe7eb (unchanged since state.json recorded it)
    origin/pediatric-health           5ca8ade
    origin/womens-health              46d24c2
    origin/future/medical-governance  6d4f49d
    git merge-base HEAD origin/main   f5fe7ebac (branch is based on main; no merge into main)
    git diff --name-status 9c8d908 HEAD -- research/records    6 A (added: Batch Q14 by agent B), 0 M, 0 D
    git diff --name-only 9c8d908 HEAD -- future/ schemas/      (no output: no protected path touched)
    git diff --name-only 9c8d908 HEAD outside research/, tools/, state.json, .futureai/   (no output in this pass)

Validation: tools/state_check.py exit 0 ("state.json agrees with records and branch heads: OK"); tools/check_indexes.py exit 0 ("OK: every index entry points to an existing record and claim; every record is listed once; no stale index files"); all 969 claims carry a GRADING line.

Update at branch head e01d7c4 (the pass was extended because agent B committed Batches Q14 to Q17 during the pass). Records 193; source entries 391; unique URLs 372 (all HTTP 200 on 2026-12-04; 19 NICE URLs needed a retry on the first pass). Claims 1,076 (see state.json). Changes in this update: research/sources/CITATION_VALIDATION.md section 9 (372 URLs), research/sources/ACCURACY_SAMPLES.md section 4 (Batches Q15 to Q17, 15 claims), research/governance/CLINICAL_REVIEW_QUEUE.md section 4 (193 records), LICENCE_REGISTER section 6 (116 unverified licence fields), LEGAL_RISK_REGISTER update, UNRESOLVED_REGISTER UR-35, research/INDEX.md and COVERAGE_CHECKLIST counts, state.json (state_check OK). No new conflicts, UNVERIFIED or NOT RETRIEVED claims were found in Batches Q15 to Q17.

## Integration of B-GAP batches 1 to 20 (agent A, 2026-12-04; HEAD 8e35199, 342 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| tools/coverage_measure.py | A | assignment ledger; single-source figure; state coverage block | current |
| research/batches/B_GAP_QUEUE.md, B_GAP_ASSIGNED.json | A | queue regenerated; 152 open B-GAP lines | current |
| research/COVERAGE_MEASURED.md | A | measured at 8e35199: NHS 122 of 640; WHO 85 of 243; MedlinePlus 157 of 1005; single-source 1681 of 1945 | current |
| tools/build_indexes.py | A | proposed folders (index only); duplicate pairs X-12 to X-16 as cross-references | current |
| research/index/* | A | regenerated for 342 records | current |
| research/sources/CITATION_VALIDATION.md | A | section 13: 150 new URLs, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 5: 100 claims from batches 1 to 20, 0 errors | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 342 records (HIGH 288, LOW 54) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | X-12 to X-16 (duplicates; no claim conflicts found in the scan) | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-039 (placement), D-040 and D-041 (duplicates) | current |
| research/records/traditional/ -> research/records/pharmacology-toxicology/ (six files) | B | git mv of med-drug-reactions, med-drug-safety, med-essential-medicines, med-medication-errors, med-medicines-safety-and-use, med-over-the-counter-medicines (commit a4cd969); no record content changed by the move; traditional/ now has 13 files | done, agent B (B-PLACE.1) |

Records were not edited by agent A. Limits: the duplicate scan compared titles; the accuracy samples test wording and figures (not clinical correctness); all 655 new claims are graded 'insufficient' (M-12); single-source claims 1681 of 1945 (documented limitation).

## Integration of B-GAP batches 21 to 37 and gap-queue fixes (agent A, 2026-12-04; HEAD 17b0033, 452 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| B-PLACE.1 (research/records/traditional/ -> pharmacology-toxicology/) | B | six files moved in a4cd969; no content change by the move | done, agent B |
| tools/coverage_measure.py | A | WHO slugs with parentheses were truncated (fixed); queue links 272 and 282 corrected by the regenerated index URLs | current |
| research/batches/B_GAP_ASSIGNED.json, B_GAP_QUEUE.md, work_queue block | A | 21 open items given the live index URL (HTTP 200, 2026-12-04) and the add-source instruction; 150 open lines | current |
| research/COVERAGE_MEASURED.md | A | measured at 1011b6b (452 records): NHS 138 of 640; WHO 105 of 244; MedlinePlus 240 of 1005; single-source 2368 of 2644 claims | current |
| tools/build_indexes.py, research/index/* | A | regenerated for 452 records; 52 cross-references; placement section shows files in place | current |
| research/sources/CITATION_VALIDATION.md | A | section 14: 122 new URLs, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 6: 85 claims (five per batch, batches 21 to 37), 0 errors | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 452 records: HIGH 378, LOW 74; batches 21 to 37: HIGH 90, LOW 20; no new record has open items | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | X-17 to X-27 same-condition duplicates (both kept); no claim conflicts found | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-042 | current |
| state.json | A | regenerated (452 records, 2644 claims, 716 unique URLs, 2368 single-source) | current |
| research/sources/CITATION_VALIDATION.md | A | sections 15 to 20: citation runs for batches 38 to 57 (116 URLs), 62 to 65 (31), 66 (12), 67 and 68 (19), 69 (11) and 70 to 72 (25); all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 7 (batches 38 to 57, 95 claims), section 8 (batches 62 to 65, 20 claims) with batch 66 (5), batches 67 and 68 (10), batch 69 (5) and batches 70 to 72 (15); 0 errors | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 647 records at 10c8ba1; dose-text rule (c) added: every dose-bearing claim is HIGH; HIGH 544, LOW 103 | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | X-28 to X-66 added (duplicate topics kept and cross-referenced; related topics cross-reference only); no new claim conflict | current |
| research/index/coverage_map.json | A | 28 NHS aliases added (batches 58 to 60 from the logs; batch 61 A-proposed, pending B); 68 manual aliases | current |
| research/index/nhs_only_check.json | A | new: check of the 31 NHS-only items (30 with section text in JSON-LD; item 248 hub page) | current |
| research/COVERAGE_MEASURED.md | A (generated) | pinned run at 10c8ba1: NHS 168 of 640 (204 with aliases), WHO 242 of 244, MedlinePlus 287 of 1005 (298 with aliases); section 8 added | current |
| research/COVERAGE_CHECKLIST.md | A | measured-coverage lines updated to the 10c8ba1 figures | current |
| research/index/*.md, research/index/index.json | A (generated) | rebuilt at 647 records (92 to 97 cross-references) | current |
| state.json | A (generated) | rebuilt at 647 records, pinned to 10c8ba1 | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-28 to X-66; RELATED_PAIRS X-33 to X-36, X-60, X-64, X-66 | current |
| tools/coverage_measure.py | A | WHO slug encoding; --rev option; section 8 (NHS-only check) | current |
| tools/check_indexes.py | A | allows nhs_only_check.json (input to the coverage report) | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-043, D-044, D-045 | current |
| .futureai/work_queue.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | B-GAP block and ledger regenerated at 10c8ba1 (1094 uncovered rows) | current |

Limits: duplicate scan compared titles; accuracy samples test wording and figures only; all new claims are graded as recorded (see M-12 for the schema gap).

## Integration of B-GAP batches 73 to 77 and citation-date check (agent A, 2026-12-04; HEAD e26e5a3, 684 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| tools/citation_dates.py | A | new per-host citation date extractor (NHS dateModified, MedlinePlus Last updated, WHO datePublished or title date, NICE Published:, PubMed E-utilities) | current (D-046) |
| research/sources/CITATION_VALIDATION.md | A | section 21: 20 published-field sources checked, 17 match, 3 NICE mismatches; section 22: 41 URLs of batches 73 to 77, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 9: 25 claims read for batches 73 to 77, all faithful | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-67 to X-75 (3 duplicate, 6 related; cross-reference only) | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 684 records (HIGH 566, LOW 118); no conflicting, unverified or not-retrieved claims in batches 73 to 77 | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-67 to X-69; RELATED_PAIRS X-70 to X-75 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 684 records, pinned to e26e5a3; 1013 uncovered rows; 68 manual aliases unchanged | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines); B-DATE-001 to B-DATE-004 and B-61-LOG requests | current |

## Integration of B-GAP batches 78 to 84 (agent A, 2026-12-04; HEAD d8c0d0d, 736 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 23: 60 URLs of batches 78 to 84, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 10: 35 claims read for batches 78 to 84, all faithful | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-76 to X-86 (4 duplicate, 7 related; cross-reference only) | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 736 records (HIGH 595, LOW 141); no conflicting, unverified or not-retrieved claims in batches 78 to 84 | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-76 to X-79; RELATED_PAIRS X-80 to X-86 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 736 records, pinned to d8c0d0d; 962 uncovered rows; 68 manual aliases unchanged | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 209 of 640; WHO 242 of 244; MedlinePlus 347 of 1005) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines) | current |

## Integration of B-GAP batches 85 to 89 (agent A, 2026-12-04; HEAD 86e3aee, 767 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 24: 31 records of batches 85 to 89, 31 URLs, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 11: 25 claims read for batches 85 to 89, all faithful | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-87 to X-97 (2 duplicate, 9 related; cross-reference only) | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 767 records (HIGH 618, LOW 149) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-93; RELATED_PAIRS X-87 to X-92, X-94 to X-97 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 767 records, pinned to 86e3aee; 932 uncovered rows; 68 manual aliases unchanged | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 225 of 640; WHO 242 of 244; MedlinePlus 362 of 1005) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines) | current |

## Integration of B-GAP batches 90 to 124 (agent A, 2026-12-04; HEAD 1d8b6ec, 1005 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 25: 238 records of batches 90 to 124, 261 URLs, all HTTP 200, 0 dates NOT FOUND | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 12: 175 claims sampled (5 per batch); 8 read manually (faithful); 167 word-overlap scored only | current; gap open (D-050) |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-98 to X-126 (21 duplicate, 8 related; cross-reference only) | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1005 records (HIGH 775, LOW 230) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-98 to X-118; RELATED_PAIRS X-119 to X-126 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 1005 records, pinned to 1d8b6ec; 701 uncovered rows; 68 manual aliases unchanged | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 334 of 640; WHO 242 of 244; MedlinePlus 514 of 1005) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines) | current |

## Integration of B-GAP batches 125 and 126 (agent A, 2026-12-04; HEAD 2e81650, 1020 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 26: 15 URLs of batches 125 and 126, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 13: 10 claims read manually, all faithful (closes the D-050 manual gap for these batches only) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-127 to X-130 (4 duplicate) | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1020 records (HIGH 789, LOW 231) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-127 to X-130 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 1020 records, pinned to 2e81650; 686 uncovered rows; 68 manual aliases unchanged | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 344 of 640; WHO 242 of 244; MedlinePlus 519 of 1005) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines) | current |

## Integration of B-GAP batches 127 and 128 (agent A, 2026-12-04; HEAD 32314cf, 1033 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 27: 13 URLs of batches 127 and 128, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 14: 10 claims read manually, all faithful; 3 records of batch 127 not sampled | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-131 to X-134 (2 duplicate, 2 related) | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1033 records (HIGH 800, LOW 233) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-131, X-134; RELATED_PAIRS X-132, X-133 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 1033 records, pinned to 32314cf; 674 uncovered rows; 68 manual aliases unchanged | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 350 of 640; WHO 242 of 244; MedlinePlus 526 of 1005) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines) | current |

## Integration of B-GAP batches 129 to 135 (agent A, 2026-12-04; HEAD 78da82e, 1085 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 28: 53 URLs of batches 129 to 135, all HTTP 200, dates extracted per host; no source has a published field | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 15 (167 claims of batches 90 to 124 read manually, 0 mismatches; section 12 superseded); section 16 (3 batch 127 records); section 17 (35 claims of batches 129 to 135: 34 faithful, 1 scope mismatch B-ACC-001) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-135 to X-159 (10 duplicate, 15 related; topic match only); batch paragraph; next number X-160 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1085 records (HIGH 836, LOW 249) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-135 to X-144; RELATED_PAIRS X-145 to X-159 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 78da82e (1085 records; index check OK; validator 1085 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 363 of 640, 396 with aliases; WHO 242 of 244; MedlinePlus 566 of 1005, 574 with aliases) | current |
| .futureai/work_queue.md | A | open requests block at the top of the B queue (B-DATE-001 to 003, B-61-LOG re-checked and still open; B-ACC-001 new); B-GAP block regenerated (150 open lines); integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-053 | current |
