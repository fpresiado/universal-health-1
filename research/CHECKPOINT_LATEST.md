# Checkpoint (latest) - agent A

Branch: ccr-8ffb3a5e-1spkyk. Checkpoint date 2026-12-04 (session date). Model: claude-haiku-5-5 (trailer Haiku 5.5; see .futureai/DECISIONS_AND_BLOCKED.md D-001 and UR-12).

## Counts (real, at this checkpoint)

- Phase 1 inventory: 66 files (17 womens-health, 39 pediatric-health, 10 future/medical-governance). Checks A, B, C: PASS.
- Structure-scan files read line by line: 18 of 18 (research/audit/PHASE1_STRUCTURE_SCAN_READ.md).
- Contradictions recorded: 35 within-file, 17 cross-file (research/governance/CORRECTION_NOTES.md). Corrections made: 0.
- Citation URLs (agent A, from the three branches): 47. Fetched with HTTP 200: 20. Attempt failed: 1 (fda.gov, not on list). Not fetched, host not on the owner's list: 26.
- Citation URLs (agent B committed records, batches 1 to 4): 24 unique, all HTTP 200; page date matched B value for 13.
- Source register: 25 entries; 5 with a page read and used; claim-level citations validated: 0 (no claim-level identifiers in the source files).
- Safety register: S-1 to S-17 source-checked (second pass, research/safety/SAFETY_AUDIT.md section 4): CONSISTENT 2, CONFLICT 6, NOT SUPPORTED 2, PARTIAL 7, NOT RESOLVED 0, BLOCKED 0. Source-checked is not clinical verification. Proposed candidates: 15 (S-18 to S-33, S-30 unused).
- Clinical review queue: 50 entries (CRQ-001 to CRQ-050), all open. Reviewers assigned: 0.
- Unresolved register: UR-01 to UR-31.
- ICD-11 chapter and block listing: NOT RETRIEVED. id.who.int now reachable but returns HTTP 401 (bearer token). No credential requested (D-025). Section B of the coverage checklist stays PROPOSED-UNSOURCED.
- Agent B (committed through batch 15, second pass 2026-12-04): 50 draft records, 323 claims, 104 source URLs validated (90 match, 14 PubMed via E-utilities). Earlier figure for batches 1 to 4: 13 draft records (cardiovascular 4, respiratory 3, endocrine-metabolic 3, infectious-disease 3), 98 claims. Validator on scratch copy: "Records inspected: 13" for the committed set; the uncommitted mental-health record (med-depression) makes 14 in the scratch run, exit 0.
- Owner questions: 16 (items 1-9 open, 10-16 open). Plus D-021 to D-023 in DECISIONS_AND_BLOCKED.md.
- Link check and state.json: state.json parses (re-checked in this checkpoint).

## Blockers

- ICD-11 chapter list: NOT RETRIEVED. Needs a WHO API bearer token (id.who.int 401). No credential requested (coordinator instruction). Owner decision D-021. The only item in Phase 1 and Phase 4 that is not closed by a fetch.
- Safety holds S-1 to S-4: owner or clinical decision (D-022). No clinical reviewer.
- Secondary citations kept and labelled "secondary, not retrieved" where no allowed primary page was read (3 rows, UNVERIFIED): CITATION_VALIDATION section 6.2.
- Two publications.aap.org and pmc.ncbi.nlm.nih.gov pages behind bot challenges (not read).
- S-12 to S-16 are closed with statuses (not owner items); see section 4 of SAFETY_AUDIT.md.
- Z: backup BLOCKED (Z: unreachable). PowerShell N/A.

## Git

- Branch: ccr-8ffb3a5e-1spkyk. Agent A commits this checkpoint by name. The commit hash and push receipt are in the commit message and the phase report, not written here before the commit exists.
- Agent B commits on the same branch (eb5d9f3, 78fdfb3, 7b4a324, 9cb4134) are kept. Agent B's uncommitted work (mental-health record and work queue lines) is not staged by agent A.
- No force push. No push to main. No PR. No change to future/medical-governance, womens-health or pediatric-health.

## Next

1. Owner decisions: D-021 (ICD-11 host and credential), D-022 (holds), D-023 (host gaps); OWNER_QUESTIONS 10-16.
2. Locate sources for S-12, S-14, S-15, S-16 on allowed hosts (DailyMed per-drug labels, NICE full guideline texts, a HealthyChildren sun-safety page), or record them as owner-classified.
3. Agent B: answer A-B.1 in work_queue.md; add PubMed published dates; count the mental-health batch when committed.
4. Qualified reviewer: none assigned. No CRQ entry can close.

## Update 2026-12-04 (coordinator gaps 1 and 2; mental-health batch confirmed)

- ICD-11 via www.who.int: PARTIAL, EXTERNALLY BLOCKED. Four chapter names sourced (B4, B7, B17, B26); full chapter list not retrieved. Detail: research/sources/CITATION_VALIDATION.md section 8; decision D-029.
- Evidence grading: research/governance/EVIDENCE_GRADING_AUDIT.md. 323 claims: 308 insufficient (fallback; mandatory grading line), 10 conflicting (2 new: af-c3-risk-factors UR-24/CRQ-051; lbp-c3-definition-duration UR-32/CRQ-052), 3 traditional_only, 2 known_harm. Enum gap M-12 raised for Future. Decision D-028.
- Records not edited by agent A. Grading lines and value changes are in research/governance/EVIDENCE_GRADING_PROPOSALS.json, assigned to agent B (A-B.3). Decision D-030.
- Mental-health batch (3 records): committed and tracked on the branch (confirmed 2026-12-04).
- Phase 4 and Phase 6 close after agent B applies A-B.3 and agent A reruns the count and validator check.

## Integration pass, 2026-12-04 (agent A)

- Counts (committed files): 170 records, 969 claims, 328 unique source URLs (all HTTP 200), 732 single-source claims, 33 folders, 10 conflicting claims, 0 reviewers assigned.
- Indexes: research/index/ generated; tools/check_indexes.py OK.
- Clinical queue: CRQ-001 to CRQ-080 (all reviewers 0); record priority table (HIGH 134, LOW 36).
- Cross-record contradictions: X-01 to X-11 (one new: bowel cancer screening starting age, CRQ-080).
- Safety: S-1 to S-4 re-read (statuses unchanged; S-4 has three authorities).
- Licence: LICENCE_REGISTER section 6 (NHS, NICE, WHO, MedlinePlus, PubMed, CDC); LICENSE_PROPOSAL.md drafted; no LICENSE file added.
- Open for agent B: B-NG126, B-UNV, B-LIC, B-ST, B-X01, B-CDC, B-UNTRACKED; A-B.5 to A-B.7 (see .futureai/work_queue.md).
- Open for people only: clinician (CRQ-001 to CRQ-080); owner (OWNER_QUESTIONS 17 to 20; licence option); Future (M-12); Z: BLOCKED.
