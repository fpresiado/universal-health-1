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

## Integration of B-GAP batches 136 to 138 (agent A, 2026-12-04; pin cd70aa2, 1108 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 29: 26 URLs of batches 136 to 138, all HTTP 200, dates extracted per host | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 18: 15 claims read manually, all faithful | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-160 to X-168 (5 duplicate, 4 related); next number X-169 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1108 records (HIGH 850, LOW 258) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-160 to X-164; RELATED_PAIRS X-165 to X-168 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at cd70aa2 (1108 records; index check OK; validator 1108 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 376 of 640, 408 with aliases; WHO 242 of 244; MedlinePlus 579 of 1005, 587 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines); integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-054 | current |

## Integration of B-GAP batches 139 to 147 (agent A, 2026-12-04; pin 02faeec, 1161 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 30: 70 URLs (53 new records, 7 corrected records), all HTTP 200, dates extracted per host; NICE dates agree | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 19: 44 claims read manually, all faithful; B's 8 claim corrections and 3 NICE dates checked | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-169 to X-185 (11 duplicate, 6 related); next number X-186 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1161 records (HIGH 887, LOW 274) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-169 to X-179; RELATED_PAIRS X-180 to X-185 | current |
| research/index/*.md, research/index/index.json, research/index/coverage_map.json, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 02faeec (1161 records; index check OK; validator 1161 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 399 of 640, 431 with aliases; WHO 242 of 244; MedlinePlus 612 of 1005, 620 with aliases) | current |
| .futureai/work_queue.md | A | B-DATE-001 to 004, B-61-LOG and B-ACC-001 marked closed (B's commits 047988f, d664068); B-GAP block regenerated (150 open lines); integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-055 | current |

## Integration of B-GAP batches 148 and 149 (agent A, 2026-12-04; pin efc846f, 1173 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 31: 15 URLs of batches 148 and 149, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 20: 10 claims read manually, all faithful | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-186 to X-189 (4 related); next number X-190 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1173 records (HIGH 898, LOW 275) | current |
| tools/build_indexes.py | A | RELATED_PAIRS X-186 to X-189 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at efc846f (1173 records; index check OK; validator 1173 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 406 of 640, 438 with aliases; WHO 242 of 244; MedlinePlus 620 of 1005, 628 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines); integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-056 | current |

## Integration of B-GAP batches 150 and 151 (agent A, 2026-12-04; pin 861ad11, 1185 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 32: 12 URLs of batches 150 and 151, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 21: 10 claims read manually, all faithful | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-190 to X-192 (1 duplicate, 2 related); next number X-193 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1185 records (HIGH 907, LOW 278) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-190; RELATED_PAIRS X-191, X-192 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 861ad11 (1185 records; index check OK; validator 1185 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 412 of 640, 444 with aliases; WHO 242 of 244; MedlinePlus 626 of 1005, 634 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines); integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-057 | current |

## Integration of B-GAP batches 152 to 158 (agent A, 2026-12-04; pin 2ab628c, 1225 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 33: 46 unique URLs of batches 152 to 158, all HTTP 200, dates extracted | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 22: 35 claims read manually, all faithful | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-193 to X-225: duplicates X-193, X-194, X-196, X-201, X-204, X-209, X-215; related X-195, X-197 to X-200, X-202, X-203, X-205 to X-208, X-210 to X-214, X-216 to X-225; next number X-226 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1225 records (HIGH 943, LOW 282) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-193, X-194, X-196, X-201, X-204, X-209, X-215; RELATED_PAIRS X-195, X-197 to X-200, X-202, X-203, X-205 to X-208, X-210 to X-214, X-216 to X-225 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 2ab628c (1225 records; index check OK; validator 1225 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 429 of 640, 461 with aliases; WHO 242 of 244; MedlinePlus 655 of 1005, 662 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines); integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-058 | current |

## Integration of B-GAP batches 152 to 160 (agent A, 2026-12-04; pin fb3f925, 1237 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 33: 60 unique URLs of batches 152 to 160, all HTTP 200, dates extracted | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 22: 45 claims read manually, all faithful | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-193 to X-235: duplicates X-193, X-194, X-196, X-201, X-204, X-209, X-215, X-226; related X-195, X-197 to X-200, X-202, X-203, X-205 to X-208, X-210 to X-214, X-216 to X-225, X-227 to X-235; next number X-236 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1237 records (HIGH 952, LOW 285) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-193, X-194, X-196, X-201, X-204, X-209, X-215, X-226; RELATED_PAIRS X-195, X-197 to X-200, X-202, X-203, X-205 to X-208, X-210 to X-214, X-216 to X-225, X-227 to X-235 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at fb3f925 (1237 records; index check OK; validator 1237 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 434 of 640, 466 with aliases; WHO 242 of 244; MedlinePlus 664 of 1005, 671 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines); integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-058 | current |

## Integration of B-GAP batch 161 (agent A, 2026-12-04; pin 8b58c0f, 1243 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/CITATION_VALIDATION.md | A | section 33 rebuilt: 66 unique URLs of batches 152 to 161, all HTTP 200 | current |
| research/sources/ACCURACY_SAMPLES.md | A | section 22: 50 claims read manually, all faithful (batch 161: five claims) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-236 to X-242 (related; batch 161); next number X-243 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1243 records (HIGH 957, LOW 286) | current |
| tools/build_indexes.py | A | RELATED_PAIRS X-236 to X-242 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 8b58c0f (1243 records; index check OK; validator 1243 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 436 of 640, 468 with aliases; WHO 242 of 244; MedlinePlus 668 of 1005, 675 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated (150 open lines); integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-059 | current |

## B re-check of batches 90 to 143 and corrections (agent A, 2026-12-04; pin d5cddb0, 1243 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/ACCURACY_SAMPLES.md | A | section 23: the two batch 143 corrections (cellulitis cell-c6-treat, dystonia dys-c6-other) read against the page text, both faithful after correction | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 rows unchanged (1243 records, HIGH 957, LOW 286); header pin updated to d5cddb0 | current |
| research/COVERAGE_CHECKLIST.md | A | measured sentence pin updated to d5cddb0 (counts unchanged) | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md | A (generated) | regenerated at d5cddb0; only the pin hash and the gap-line counter changed; index check OK; validator 1243 inspected, exit 0 | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-060 | current |

## Integration of B-GAP batch 162 and B re-check corrections (agent A, 2026-12-04; pin d41ce99, 1249 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/ACCURACY_SAMPLES.md | A | section 24: 5 claims of batch 162 read manually, all faithful | current |
| research/sources/CITATION_VALIDATION.md | A | section 34: 6 URLs of batch 162, all HTTP 200, dates extracted (72 unique URLs across batches 152 to 162) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-243 to X-248 (related; batch 162); next number X-249 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1249 records (HIGH 961, LOW 288) | current |
| tools/build_indexes.py | A | RELATED_PAIRS X-243 to X-248 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at d41ce99 (1249 records; index check OK; validator 1249 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 437 of 640, 469 with aliases; WHO 243 of 244; MedlinePlus 672 of 1005, 679 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated; integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-061 (and D-060 carried from the re-check commit) | current |

## Integration of B-GAP batches 163 and 164 (agent A, 2026-12-04; pin eb3775d, 1259 records)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/ACCURACY_SAMPLES.md | A | section 25: 10 claims of batches 163 and 164 read manually, all faithful | current |
| research/sources/CITATION_VALIDATION.md | A | section 35: 10 URLs of batches 163 and 164, all HTTP 200, dates extracted (82 unique URLs across batches 152 to 164) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-249 to X-258 (1 duplicate, 9 related); next number X-259 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1259 records (HIGH 969, LOW 290) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-249; RELATED_PAIRS X-250 to X-258 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at eb3775d (1259 records; index check OK; validator 1259 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 439 of 640, 471 with aliases; WHO 243 of 244; MedlinePlus 680 of 1005, 687 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated; integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-062 | current |

## Integration of B-GAP batches 165 to 173 (agent A, 2026-12-04; pin 04c2805, 26 new records, 1285 committed)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/ACCURACY_SAMPLES.md | A | sections 26 (batches 165 to 168) and 27 (batches 170 to 173): 40 claims read manually, all faithful | current |
| research/sources/CITATION_VALIDATION.md | A | section 36: 26 URLs, all HTTP 200, dates extracted (union 108 unique URLs, 152 to 173) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-259 to X-274 (4 duplicate, 12 related; cross-reference only); next number X-275 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1285 records (HIGH 983, LOW 302) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-259 to X-262; RELATED_PAIRS X-263 to X-274 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 04c2805 (1285 records; check_indexes OK; validator 1285 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 448 of 640, 480 with aliases; WHO 243 of 244; MedlinePlus 696 of 1005, 703 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated; integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-063 (integration); D-064 (no-record rows B-GAP-1006 and B-GAP-1008) | current |

## Integration of B-GAP batches 176 to 181 (agent A, 2026-12-04; pin f232bc4, 9 new records, 1294 committed)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/ACCURACY_SAMPLES.md | A | section 28: 25 claims of batches 176 to 181 read manually, all faithful | current |
| research/sources/CITATION_VALIDATION.md | A | section 37: 9 URLs, all HTTP 200, dates extracted (union 117, 152 to 181) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-275 to X-284 (3 duplicate, 7 related; cross-reference only); next number X-285 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1294 records (HIGH 991, LOW 303) | current |
| tools/build_indexes.py | A | pair numbers X-259 to X-284 realigned with the contradictions table (X-262 and X-263 to X-274 had been shifted in earlier commits); new pairs X-275 to X-284 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at f232bc4 (1294 records; check_indexes OK; validator 1294 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 452 of 640, 484 with aliases; WHO 243 of 244; MedlinePlus 701 of 1005, 708 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated; integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-065 | current |

## Integration of B-GAP batches 182 to 184 (agent A, 2026-12-04; pin ffa6dda, 18 new records, 1312 committed)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/ACCURACY_SAMPLES.md | A | section 29: 15 claims of batches 182 to 184 read manually, all faithful | current |
| research/sources/CITATION_VALIDATION.md | A | section 38: 18 URLs, all HTTP 200, dates extracted (union 135, 152 to 184) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-285 to X-296 (2 duplicate, 10 related; cross-reference only); next number X-297 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1312 records (HIGH 1006, LOW 306) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-285, X-286; RELATED_PAIRS X-287 to X-296 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at ffa6dda (1312 records; check_indexes OK; validator 1312 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 459 of 640, 491 with aliases; WHO 243 of 244; MedlinePlus 712 of 1005, 719 with aliases) | current |
| .futureai/work_queue.md | A | B-GAP block regenerated; integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-066 | current |

## Integration of B-GAP batch 185 and B correction 5f76683 (agent A, 2026-12-04; pin 5f76683, 9 new records, 1321 committed)

| Path | Agent | Change | Status |
|---|---|---|---|
| research/sources/ACCURACY_SAMPLES.md | A | section 30: 5 claims of batch 185 read manually, all faithful | current |
| research/sources/CITATION_VALIDATION.md | A | section 39: 9 URLs, all HTTP 200, dates extracted (union 144) | current |
| research/governance/CROSS_RECORD_CONTRADICTIONS.md | A | rows X-297 to X-308 (1 duplicate, 11 related); next number X-309 | current |
| research/governance/CLINICAL_REVIEW_QUEUE.md | A | section 4 regenerated for 1321 records (HIGH 1011, LOW 310) | current |
| tools/build_indexes.py | A | DUPLICATE_PAIRS X-297; RELATED_PAIRS X-298 to X-308 | current |
| research/index/*, state.json, research/COVERAGE_MEASURED.md, research/batches/B_GAP_QUEUE.md, research/batches/B_GAP_ASSIGNED.json | A (generated) | rebuilt at 5f76683 (1321 records, including B's Medicare correction; check_indexes OK; validator 1321 inspected, exit 0) | current |
| research/COVERAGE_CHECKLIST.md | A | measured line refreshed (NHS 465 of 640, 497 with aliases; WHO 243 of 244; MedlinePlus 715 of 1005, 722 with aliases) | current |
| .futureai/work_queue.md | A | integration entry | current |
| .futureai/DECISIONS_AND_BLOCKED.md | A | D-067 | current |

## GAP2 queue regeneration (agent A, 2026-12-04)

- Pinned at 5f76683 (origin head after B's Medicare correction, which is included in the indexes and state).
- tools/coverage_measure.py: GAP2-#### id series; ledger reset; ids for every queue row; write_queue prints the ID column.
- research/batches/B_GAP_QUEUE.md: 397 rows, ids GAP2-0001 to GAP2-0397, all unique. research/batches/B_GAP_ASSIGNED.json: 397 entries.
- .futureai/work_queue.md B-GAP block: 150 open lines (regenerated).
- Tick outcome: 0 of 150 previously open block lines covered at 5f76683; no ticks applied.
- research/batches/B_GAP_NO_BODY.md: 71 items with no usable body text, with reasons from B's batch logs and a cross-source check.
- D-068 recorded. B is to be told the queue is pushed.

## Coordinator decisions on the GAP2 queue and widened fidelity sample (agent A, 2026-12-04)

- research/batches/B_GAP_NO_BODY.md: same-topic records from another source do not cover an item; the 71 items stay uncovered; official equivalents added as rows.
- research/batches/B_GAP_EXTRA.json (new) and tools/coverage_measure.py: extra official rows GAP2-0398 and GAP2-0399 (NHS symptom pages); queue 399 rows.
- research/sources/ACCURACY_SAMPLES.md section 31: 64 claims from batches 150 to 185, all source pages re-fetched; 0 statement mismatches; 3 coverage-summary wording items logged as B-ACC-002.
- .futureai/DECISIONS_AND_BLOCKED.md D-069.

## Integration of GAP2 batches 1 to 16 (agent A, 2026-12-04; pin 2bb1a90)

- 22 new records (batches 11 to 16); 1343 committed. Validator: 1343 inspected, exit 0.
- Citation check: research/sources/CITATION_VALIDATION.md section 40 (22 URLs, HTTP 200, dates recorded).
- Claims: research/sources/ACCURACY_SAMPLES.md section 32 (30 claims, 0 statement mismatches, B-ACC-003 wording item).
- Duplicates X-309 to X-314 and related X-315 to X-322 in build_indexes.py and CROSS_RECORD_CONTRADICTIONS.md (D-070).
- CRQ section 4 regenerated for 1343 records; the 1321 earlier rows are unchanged.
- Coverage: NHS 476 of 640; MedlinePlus 726 of 1005; 20 of the 150 earlier block lines now covered.
- research/batches/B_GAP_NO_BODY.md: 74 items (added GAP2-0080, GAP2-0085, GAP2-0095).

## Integration of GAP2 batches 17 to 22 (agent A, 2026-12-04; pin e3cf8a5)

- 29 new records (batches 17 to 22); 1372 committed. Validator: 1372 inspected, exit 0.
- Citation check: research/sources/CITATION_VALIDATION.md section 41 (29 URLs, HTTP 200, dates recorded).
- Claims: research/sources/ACCURACY_SAMPLES.md section 33 (30 claims, 0 mismatches, 0 wording items).
- Duplicates X-323 to X-327 and related X-328 to X-337 in build_indexes.py and CROSS_RECORD_CONTRADICTIONS.md (D-071).
- CRQ section 4 regenerated for 1372 records; earlier 1343 rows unchanged; 29 added (21 HIGH, 8 LOW).
- Coverage: NHS 492 of 640; MedlinePlus 739 of 1005; queue 350 rows; 49 of the 150 earlier block lines now covered.
- research/batches/B_GAP_NO_BODY.md: 81 items (adds 7 log-only rows from batches 17 to 22).

## Integration of GAP2 batches 23 to 25 (agent A, 2026-12-04; pin c8683f1)

- 19 new records (batches 23 to 25); 1391 committed. Validator: 1391 inspected, exit 0.
- Citation check: research/sources/CITATION_VALIDATION.md section 42 (19 URLs, HTTP 200, dates recorded).
- Claims: research/sources/ACCURACY_SAMPLES.md section 34 (15 claims, 0 mismatches, 0 wording items).
- Duplicates X-338 to X-341 and related X-342 to X-346 in build_indexes.py and CROSS_RECORD_CONTRADICTIONS.md (D-072).
- CRQ section 4 regenerated for 1391 records; earlier 1372 rows unchanged; 19 added.
- Coverage: NHS 500 of 640; MedlinePlus 750 of 1005; queue 333 rows.
- research/batches/B_GAP_NO_BODY.md: 82 items (adds 1 log-only row from batches 23 to 25).

## Integration of GAP2 batches 26 and 27 (agent A, 2026-12-04; pin d70641f)

- Records: 13 new record files (batch 26: primary biliary cholangitis NHS, prostate diseases MedlinePlus, PSP MedlinePlus and NHS, psoriatic arthritis MedlinePlus and NHS, primary ovarian insufficiency MedlinePlus; batch 27: puberty MedlinePlus, pubic lice MedlinePlus and NHS, pulmonary hypertension MedlinePlus and NHS, pulmonary rehabilitation MedlinePlus). Committed records: 1404.
- Checks: section 43 (citations), section 35 (fidelity sample, 10 claims, 0 mismatches; be75a13 wording verified), duplicate and related pairs X-347 to X-355 (CROSS_RECORD_CONTRADICTIONS.md, build_indexes.py), no-body list 85 items (GAP2-0153, 0159, 0160 added), CRQ section 4 regenerated at d70641f.
- B-ACC-002 and B-ACC-003 ticked in .futureai/work_queue.md. Decision D-073.
- Generated: research/index/*, state.json, research/COVERAGE_MEASURED.md, research/COVERAGE_CHECKLIST.md, research/batches/B_GAP_QUEUE.md, B_GAP_ASSIGNED.json, the B-GAP block in .futureai/work_queue.md.


## Integration of GAP2 batches 28 to 33 (agent A, 2026-12-04; pin 94b3b86)

- Records: 33 new record files (batch 28: 6; batch 29: 5 after a same-batch move; batch 30: 6; batch 31: 6; batch 32: 5; batch 33: 5). Committed records: 1437.
- Checks: section 44 (citations), section 36 (fidelity sample, 30 claims, 0 mismatches), duplicate and related pairs X-356 to X-365 (CROSS_RECORD_CONTRADICTIONS.md, build_indexes.py), no-body list 89 items (GAP2-0170, 0186, 0187, 0197 added), CRQ section 4 regenerated at 94b3b86.
- Generated: research/index/*, state.json, research/COVERAGE_MEASURED.md, research/COVERAGE_CHECKLIST.md, research/batches/B_GAP_QUEUE.md, B_GAP_ASSIGNED.json, the B-GAP block in .futureai/work_queue.md.


## Integration of GAP2 batches 34 and 35 (agent A, 2026-12-04; pin de6dfb5)

- Records: 16 new record files (batch 34: 7; batch 35: 9). Committed records: 1453.
- Checks: section 45 (citations), section 37 (fidelity sample, 10 claims, 0 mismatches), duplicate and related pairs X-366 to X-373 (CROSS_RECORD_CONTRADICTIONS.md, build_indexes.py), no-body list 90 items (GAP2-0204 added), CRQ section 4 regenerated at de6dfb5.
- Generated: research/index/*, state.json, research/COVERAGE_MEASURED.md, research/COVERAGE_CHECKLIST.md, research/batches/B_GAP_QUEUE.md, B_GAP_ASSIGNED.json, the B-GAP block in .futureai/work_queue.md.


## Integration of GAP2 batches 36 and 37 (agent A, 2026-12-04; pin 8dd50fb)

- Records: 11 new record files (batch 36: 5; batch 37: 6). Committed records: 1464.
- Checks: section 46 (citations), section 38 (fidelity sample, 10 claims, 0 mismatches), duplicate and related pairs X-374 to X-382 (CROSS_RECORD_CONTRADICTIONS.md, build_indexes.py), no-body list 92 items (GAP2-0213 and GAP2-0220 added), CRQ section 4 regenerated at 8dd50fb.
- Generated: research/index/*, state.json, research/COVERAGE_MEASURED.md, research/COVERAGE_CHECKLIST.md, research/batches/B_GAP_QUEUE.md, B_GAP_ASSIGNED.json, the B-GAP block in .futureai/work_queue.md.


## Integration of GAP2 batches 38 and 39 (agent A, 2026-12-05; pin b6937ac)

- Records: 12 new record files (batch 38: 6; batch 39: 6). Committed records: 1476.
- Checks: section 47 (citations), section 39 (fidelity sample, 10 claims, 0 mismatches), duplicate and related pairs X-383 to X-386 (CROSS_RECORD_CONTRADICTIONS.md, build_indexes.py), no-body list unchanged at 92 items, CRQ section 4 regenerated at b6937ac.
- Generated: research/index/*, state.json, research/COVERAGE_MEASURED.md, research/COVERAGE_CHECKLIST.md, research/batches/B_GAP_QUEUE.md, B_GAP_ASSIGNED.json, the B-GAP block in .futureai/work_queue.md.


## Integration of GAP2 batch 40 (agent A, 2026-12-05; pin 3207e9e)

- Records: 4 new record files. Committed records: 1480.
- Checks: section 48 (citations), section 40 (fidelity sample, 5 claims, 0 mismatches), related pairs X-387 to X-390, no-body list 94 items (GAP2-0236 and GAP2-0238 added), CRQ section 4 regenerated at 3207e9e.


## Integration of GAP2 batch 41 (agent A, 2026-12-05; pin bd88c51)

- Records: 5 new record files. Committed records: 1485.
- Checks: section 49 (citations), section 41 (fidelity sample, 5 claims, 0 mismatches), duplicate and related pairs X-391 to X-393, no-body list 96 items (GAP2-0244 and GAP2-0246 added), CRQ section 4 regenerated at bd88c51.


## Integration of GAP2 batch 42 (agent A, 2026-12-05; pin e0047bf)

- Records: 5 new record files. Committed records: 1490.
- Checks: section 50 (citations), section 42 (fidelity sample, 5 claims, 0 mismatches), duplicate and related pairs X-394 to X-396, no-body list 97 items (GAP2-0250 added), CRQ section 4 regenerated at e0047bf.

## Integration of GAP2 batch 43 (agent A, 2026-12-05; pin 9c93280)

- Records: 6 new record files. Committed records: 1496.
- Checks: section 51 (citations), section 43 (fidelity sample, 5 claims, 0 mismatches), duplicate and related pairs X-397 to X-399, no-body list 98 items (GAP2-0255 added), CRQ section 4 regenerated at 9c93280.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes; validator on a scratch layout (1496 records).

## Integration of GAP2 batch 44 (agent A, 2026-12-05; pin 4a9be9f)

- Records: 7 new record files. Committed records: 1503.
- Checks: section 52 (citations), section 44 (fidelity sample, 5 claims, 0 mismatches), duplicate pairs X-400 and X-401, related pair X-402, no-body list unchanged at 98 items (no log-only rows in batch 44), CRQ section 4 regenerated at 4a9be9f.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes; validator on a scratch layout (1503 records).

## Integration of GAP2 batch 45 (agent A, 2026-12-05; pin 85fd49e)

- Records: 5 new record files. Committed records: 1508.
- Checks: section 53 (citations), section 45 (fidelity sample, 5 claims, 0 mismatches), related pairs X-403 to X-405 (no duplicates), no-body list 99 items (GAP2-0265 log only added), CRQ section 4 regenerated at 85fd49e.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes; validator on a scratch layout (1508 records).

## Integration of GAP2 batch 46 (agent A, 2026-12-05; pin 998e187)

- Records: 6 new record files. Committed records: 1514.
- Checks: section 54 (citations), section 46 (fidelity sample, 5 claims, 0 mismatches), related pairs X-406 to X-409 (no duplicates), no-body list unchanged at 99 items (no log-only rows in batch 46), CRQ section 4 regenerated at 998e187.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes; validator on a scratch layout (1514 records).

## Integration of GAP2 batch 47 (agent A, 2026-12-05; pin b6df532)

- Records: 3 new record files (sweat, syringomyelia, talking with your doctor; all MedlinePlus). Committed records: 1517 (after batch 47; 1522 after batch 48).
- Checks: section 55 (citations), section 47 (fidelity sample, 5 claims, 0 mismatches), no duplicate or related pairs, no-body list: GAP2-0277, GAP2-0279 and GAP2-0281 added (log only).
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout).

## Integration of GAP2 batch 48 (agent A, 2026-12-05; pin b6df532)

- Records: 5 new record files (tanning, taste and smell disorders, Tay-Sachs disease, teen development, teen health; all MedlinePlus). Committed records: 1522.
- Checks: section 56 (citations), section 48 (fidelity sample, 5 claims, 0 mismatches), related pairs X-410 and X-411 (no duplicates), no-body list: GAP2-0286 added (log only; 103 items).
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1522 records).

## Integration of GAP2 batch 49 (agent A, 2026-12-05; pin f010c0c)

- Records: 6 new record files. Committed records: 1528.
- Checks: section 57 (citations), section 49 (fidelity sample, 5 claims, 0 mismatches), duplicate pairs X-412 and X-413, related pair X-414, no-body list unchanged at 103 items (no log-only rows in batch 49), B locator correction for teen sexual health noted (claims unaffected).
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes; validator on a scratch layout (1528 records).

## Integration of GAP2 batch 50 (agent A, 2026-12-05; pin 07a2828)

- Records: 6 new record files. Committed records: 1534.
- Checks: section 58 (citations), section 50 (fidelity sample, 5 claims, 0 mismatches), duplicate pairs X-415 and X-416, related pair X-417, no-body list: GAP2-0296 added (log only; 104 items), CRQ section 4 regenerated at 07a2828.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1534 records).

## Integration of GAP2 batches 51 and 52 (agent A, 2026-12-05; pin 506ea4e)

- Records: 4 new record files (batch 51) and 6 new record files (batch 52). Committed records: 1544.
- Checks: sections 59 and 60 (citations), sections 51 and 52 (fidelity samples, 5 claims each, 0 mismatches), no duplicate pairs, related pairs X-418 to X-422, no-body list: GAP2-0301 and GAP2-0304 (batch 51) and GAP2-0309 (batch 52) added (107 items), CRQ section 4 regenerated at 506ea4e.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1544 records).

## Integration of GAP2 batch 53 (agent A, 2026-12-05; pin 7dab369)

- Records: 8 new record files. Committed records: 1552.
- Checks: section 61 (citations), section 53 (fidelity sample, 5 claims, 0 mismatches), duplicate pairs X-423, X-425 and X-426, related pair X-424, no-body list unchanged at 107 items (no log-only rows in batch 53), CRQ section 4 regenerated at 7dab369.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1552 records).

## Integration of GAP2 batch 54 (agent A, 2026-12-05; pin c1b39b2)

- Records: 7 new record files. Committed records: 1559.
- Checks: section 62 (citations), section 54 (fidelity sample, 5 claims, 0 mismatches), duplicate pair X-427, related pairs X-428 and X-429, no-body list: GAP2-0319 MedlinePlus part added (log only; 108 items), CRQ section 4 regenerated at c1b39b2.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1559 records).

## Integration of GAP2 batch 55 (agent A, 2026-12-05; pin 32c1b18)

- Records: 6 new record files. Committed records: 1565.
- Checks: section 63 (citations), section 55 (fidelity sample, 5 claims, 0 mismatches), duplicate pair X-430, related pair X-431, no-body list unchanged at 108 items (no log-only rows in batch 55), CRQ section 4 regenerated at 32c1b18.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1565 records).

## Integration of GAP2 batch 56 (agent A, 2026-12-05; pin 7b515f8)

- Records: 8 new record files. Committed records: 1573.
- Checks: section 64 (citations), section 56 (fidelity sample, 5 claims, 0 mismatches), duplicate pairs X-432 and X-433, related pair X-434, no-body list unchanged at 108 items, CRQ section 4 regenerated at 7b515f8.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1573 records).

## Integration of GAP2 batches 57 and 58 (agent A, 2026-12-05; pin 4f7a7e3)

- Records: 6 new record files (batch 57) and 6 new record files (batch 58). Committed records: 1585.
- Checks: sections 65 and 66 (citations), sections 57 and 58 (fidelity samples, 5 claims each, 0 mismatches), duplicate pairs X-435 and X-436, related pair X-437, no-body list unchanged at 108 items, CRQ section 4 regenerated at 4f7a7e3.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1585 records).

## Integration of GAP2 batches 59 to 64 (agent A, 2026-12-05; pin 16b83cc)

- Records: 8 (batch 59), 7 (batch 60), 5 (batch 61), 6 (batch 62), 7 (batch 63) and 6 (batch 64) new record files, 39 in total. Committed records: 1624.
- Checks: sections 67 to 72 (citations, HTTP 200 for every URL), sections 59 to 64 (fidelity samples, 5 claims each, 0 mismatches), duplicate pairs X-438 to X-443, related pairs X-444 to X-457, no-body list updated (GAP2-0364, batch 61, log only: 109 items), CRQ section 4 regenerated at 16b83cc.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1624 records).

## Integration of GAP2 batches 65 to 68 (agent A, 2026-12-05; pin e580806)

- Records: 6 (batch 65), 6 (batch 66), 1 (batch 67) and 2 (batch 68) new record files, 15 in total. Committed records: 1639.
- Checks: sections 73 to 76 (citations, HTTP 200 for every URL), sections 65 to 68 (fidelity samples, 5 claims each; one wording mismatch in batch 66 logged to B), duplicate pair X-458, related pairs X-459 to X-469, no-body list unchanged (109 items; no log-only rows in batches 65 to 68), CRQ section 4 regenerated at e580806.
- Commit subject note: the batch 67 commit 08c90ed has the subject "queue rows 397 to 402". Its log shows one record and GAP2-0397 as the last queue row, so the range should read 397 only. The subject is not rewritten (no history rewrite); this note is the correction of record.
- Generated: build_indexes, coverage_measure (twice), state_check --write, check_indexes, validator (scratch layout, 1639 records).

## Publication of GAP3 queue and B next-wave list (agent A, 2026-12-05; pin e580806)

- research/batches/B_GAP3_QUEUE.md: 111 rows, the measured uncovered items at e580806 (113 rows in B_GAP_QUEUE.md) minus GAP2-0398 and GAP2-0399 (written by B in batch 68). 109 of the rows are no-body items (B_GAP_NO_BODY.md); B is asked to use an alternative official page for them rather than retrying the same URL. The alternative-page search is not complete for all 109 items; it is the next step.
- research/batches/B_NEXT_WAVE.md: three tracks (second-source depth for 1388 single-source records; traditional and global medicine records, held until Future adopts the TIER_MAPPING proposal; safety topics S-1 to S-20 from SAFETY_AUDIT.md, source-only, conflicts to the clinical review queue).
- Batch 66 wording check: the Wolff-Parkinson-White NHS claim is faithful; the first pass searched the wrong string and was corrected after B's reply (ACCURACY_SAMPLES section 66). No B- line is open.
