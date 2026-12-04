# Research index (Phase 7 index, agent A, branch ccr-8ffb3a5e-1spkyk)

Written at Phase 1 close. Counts are real counts. Nothing here is a clinical approval. Coverage is not stated here. Measured coverage (n of denominator per index) is in research/COVERAGE_MEASURED.md; the gap queue is research/batches/B_GAP_QUEUE.md.

## Start here

| File | Owner | What it holds |
|---|---|---|
| CHECKPOINT_LATEST.md | A | Counts, blockers, next steps |
| OWNER_QUESTIONS.md | A | Questions for the owner (items 1-16) |
| COVERAGE_CHECKLIST.md | A | Categories (owner brief and proposed ICD-11 chapters); section D counts |
| README_PROPOSED.md | A | Replacement README text. Main README not edited |

## Audit

| File | Owner | What it holds |
|---|---|---|
| audit/PHASE1_INVENTORY.md | A | 66-file inventory and checks A, B, C |
| audit/PHASE1_FINDINGS.md | A | Phase 1 findings |
| audit/PHASE1_STRUCTURE_SCAN_READ.md | A | Line-by-line read of the 18 structure-scan files (sections 1-18) |

## Safety

| File | Owner | What it holds |
|---|---|---|
| safety/SAFETY_AUDIT.md | A | S-1 to S-17 (sections 1); proposed S-18 to S-33 (section 2) |

## Sources

| File | Owner | What it holds |
|---|---|---|
| sources/SOURCE_REGISTER.md | A | 25 source entries, all NOT RETRIEVED; access attempts with exact errors |

## Governance

| File | Owner | What it holds |
|---|---|---|
| governance/CLINICAL_REVIEW_QUEUE.md | A | CRQ-001 to CRQ-047; reviewers 0 |
| governance/CORRECTION_NOTES.md | A | Internal and cross-file contradictions (IC-01 to IC-35, XC-01 to XC-17); no correction made |
| governance/UNRESOLVED_REGISTER.md | A | UR-01 to UR-23 |
| governance/KIT_EVALUATION.md | A | Kit evaluation; licence UNKNOWN |
| governance/MIGRATION_COORDINATION.md | A | Items for Future (M-1 to M-11); no migration action |
| governance/CHANGE_MANIFEST.md | A | Files this branch created or changed |

## Records (agent B)

| Path | Owner | State |
|---|---|---|
| records/traditional/TIER_MAPPING.md | B | Written. No records |
| records/cardiovascular/ (4), respiratory/ (3), endocrine-metabolic/ (3), infectious-disease/ (3) | B | Committed batches 1 to 4: 13 draft records, 98 claims |
| records/mental-health/ (1) | B | Batch 5 in progress, uncommitted; not staged by A |
| batches/B_CHECKPOINT.md, batches/B_SOURCE_ACCESS.md | B | Batch log and host access log |

## Control files

| File | Owner | What it holds |
|---|---|---|
| ../state.json | A | Phase status, counts, blockers |
| ../.futureai/work_queue.md | A and B | Queue: [ ] open, [x] with proof, [!] owner or blocked |
| ../.futureai/DECISIONS_AND_BLOCKED.md | A | Decisions and [!] owner items |

| research/sources/CITATION_VALIDATION.md | A | Per-URL fetch results, 2026-12-04 |

## Records by system (agent B output, integrated 2026-12-04; records through batch 15)

| Folder | Records | Claims | Unique source URLs | Evidence values (claims) |
|---|---|---|---|---|
| records/cardiovascular/ | 4 | 27 | 7 | insufficient 25, conflicting 2 |
| records/dermatology/ | 3 | 18 | 6 | insufficient 18 |
| records/endocrine-metabolic/ | 3 | 24 | 4 | insufficient 23, conflicting 1 |
| records/gastrointestinal/ | 3 | 19 | 7 | insufficient 19 |
| records/geriatric/ | 3 | 17 | 5 | insufficient 17 |
| records/infectious-disease/ | 3 | 24 | 5 | insufficient 24 |
| records/mental-health/ | 3 | 20 | 5 | insufficient 20 |
| records/musculoskeletal/ | 3 | 22 | 9 | insufficient 22 |
| records/neurological/ | 3 | 27 | 9 | insufficient 27 |
| records/oncology/ | 4 | 24 | 7 | insufficient 24 |
| records/ophthalmology-ent/ | 3 | 21 | 6 | insufficient 21 |
| records/renal-urological/ | 3 | 18 | 6 | insufficient 18 |
| records/reproductive-maternal-neonatal/ | 3 | 22 | 5 | insufficient 18, conflicting 4 |
| records/respiratory/ | 3 | 23 | 8 | insufficient 23 |
| records/traditional/ | 6 | 17 | 15 | insufficient 11, traditional_only 3, known_harm 2, conflicting 1 |
| **Total** | **50** | **323** | **104** | insufficient 310, conflicting 8, traditional_only 3, known_harm 2 |

All records carry status draft and are not clinically reviewed (reviewers 0). Evidence values are agent B's grades and are not clinical approval. Records folder counts are from the committed files at this checkpoint; agent B mental-health and later batches are counted when committed.

## Counts at 2026-12-04 (agent A, from tools/state_check.py)

- Records 50, claims 323, unique source URLs 104, claims with one source 139, folders 15. Evidence: insufficient 310, conflicting 8, traditional_only 3, known_harm 2. (state.json agrees: tools/state_check.py exit 0.)
- Records with a guideline or systematic-review source on an allowed host: 6 of 50 (the traditional-medicine records, PubMed). Others: 0. Required by A-B.5.
- Claims carrying a GRADING line: 0 (A-B.3 not applied by agent B). Licence fields UNVERIFIED: 115 (A-B.4 not applied).
- Keyword topic counts (rough; not a coverage measure): medication or interaction 74, pregnancy 38, paediatric 50, geriatric or older 31, global variation 30, research gap 15, contraindication 9, breastfeeding 8, prognosis 4.

## Phase 7 indexes (generated 2026-12-04, from the record files)

Generated by tools/build_indexes.py from research/records/**/*.json; checked by tools/check_indexes.py (fails on a pointer to a missing record or claim, a record missing or listed twice, or a stale index file). Do not edit the generated files by hand.

| File | What it lists |
|---|---|
| research/index/CONDITIONS_A_Z.md | every record, by title, A to Z |
| research/index/BODY_SYSTEMS_AND_SPECIALTIES.md | records by folder (body system or specialty) |
| research/index/SYMPTOMS_A_Z.md | keyword match on claim text (symptom terms) |
| research/index/MEDICATIONS_A_Z.md | medicine names and suffix matches in claims |
| research/index/DIAGNOSTIC_TESTS.md | test names in claims |
| research/index/TREATMENTS.md | treatment and self-care terms in claims |
| research/index/EMERGENCY_WARNING_SIGNS.md | emergency and urgent-advice wording in claims |
| research/index/POPULATIONS.md | population wording in claims (infants, children, pregnancy, older adults and others) |
| research/index/TERMINOLOGY_AND_SYNONYMS.md | parenthesised alternative names in record titles |
| research/index/CROSS_REFERENCES.md | record pairs that cite a source in common |
| research/index/index.json | the same data, machine-readable |

Check output (2026-12-04, at e01d7c4 records, Batches Q14 to Q17 included): records 193; conditions entries 193; folder entries 193; symptom terms 34; medicine terms 28; test terms 24; treatment terms 24; emergency terms 6; population groups 8; cross-references 28. Result: OK. The tools read only git-tracked record files, so uncommitted record work is not counted.

Limits: keyword indexes find only the terms in the dictionaries in tools/build_indexes.py and show a match where the word occurs in a claim; they are not a clinical index and do not mean a topic is covered. A term missing from an index is not evidence of absence.
