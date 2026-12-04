# Evidence grading audit (agent A, 2026-12-04)

Scope: all 50 committed agent B records, 323 claims (research/records/**/*.json). Records are agent B's files. Agent A did not edit them. The grading lines and the two value changes are proposals in research/governance/EVIDENCE_GRADING_PROPOSALS.json (one entry per claim: record, claim, current value, proposed value, source types, grading_line). Agent B applies them (B- line in .futureai/work_queue.md, decision D-030). Nothing here is a clinical review or an approval. No claim is marked clinically reviewed.

## 1. What the enum values mean

The schema (schemas/medical-record.schema.json on origin/future/medical-governance) lists nine values for claims[].evidence: high, moderate, low, very_low, traditional_only, mechanistic, conflicting, insufficient, known_harm. The schema gives no definition for any value. No governance file on that branch defines them either (governance/README.md, COVERAGE.md, RELEASE.md and MIGRATION.md were searched). The only definitions are agent B's proposed mapping in research/records/traditional/TIER_MAPPING.md, which is not ratified.

Meaning used in this audit:
- high, moderate, low, very_low: a grade the cited source itself states. Not re-graded by A or B.
- mechanistic: only laboratory, cell or animal evidence is retrieved.
- traditional_only: traditional use stated by the source, with no controlled evidence.
- known_harm: a harm documented in the source.
- conflicting: two or more retrieved sources give incompatible values for the same stated parameter.
- insufficient: the enum's fallback. The schema has no value for "the cited source states no grade". See section 4.

## 2. Source types in the 50 records

| Source type | Source entries (records) | Evidence grade stated on the page or abstract read |
|---|---|---|
| NHS England patient-information page | 42 | None in the text read |
| MedlinePlus patient-information page | 33 | None in the text read |
| WHO fact sheet or page | 26 | None in the text read |
| PubMed systematic review or meta-analysis (abstract) | 10 | No certainty rating in the abstract text read; Cochrane 2005 (PMID 15846605) placebo-comparison results were truncated in the saved text |
| PubMed randomised trial (abstract) | 1 | None |
| PubMed narrative or clinical review (abstract) | 3 | None |

Source entries are per record, so a source used in two records is counted twice. Claim-level: 307 of 323 claims cite only NHS, MedlinePlus or WHO pages; 16 claims cite at least one PubMed abstract (the traditional-medicine records). NICE and Cochrane grades: no cited page or abstract in the 50 records states a NICE recommendation grade or a Cochrane certainty rating in the text read. NICE CG192 is cited in agent A's safety audit (S-13) only, not in any record.

## 3. Claim-by-claim result

| Proposed value | Claims | Note |
|---|---|---|
| insufficient | 308 | Kept. 310 claims carry it now; 2 move to conflicting (below). Each carries the grading line. |
| conflicting | 10 | 8 kept (hypertension x2, miscarriage x2 (NHS and MedlinePlus cut-offs), pre-eclampsia aspirin x2, St John's wort depression x1, type 1 diabetes causes x1); 2 new (below). |
| traditional_only | 3 | Kept (curcumin, kava, St John's wort: traditional use stated in the abstract). |
| known_harm | 2 | Kept (kava hepatotoxicity; St John's wort interactions). |

Two claims change value (both from "insufficient" to "conflicting"). Each one uses a source-stated incompatible threshold:
- med:atrial-fibrillation, af-c3-risk-factors: MedlinePlus gives the risk-group age as over 65, NHS as 55 or older. The same person can fall in a risk group on one page and not the other. Register: UR-24 (existing). Clinical review: CRQ-051 (new).
- med:low-back-pain, lbp-c3-definition-duration: WHO defines chronic back pain as over 12 weeks, MedlinePlus as from three months. Register: UR-32 (new). Clinical review: CRQ-052 (new).

Checked and kept as "insufficient" with the grading line, because the sources differ in scope, emphasis or framing and no stated threshold is incompatible:
- med:osteoarthritis oa-c6: NHS says the condition "does not necessarily" get worse; MedlinePlus says it "usually gets worse slowly". Both can be true. Flagged in the limitation.
- med:parkinsons-disease pd-c3: "over 50" and "around 60" describe different typical ages, not incompatible ones.
- med:heart-failure hf-c2: the cause lists differ in content. UR-26 stays open.
- med:diabetes-type-2 t2d-c3: the NHS age-and-ethnicity sentence is ambiguous as extracted. UR-28 stays open; not interpreted.
- med:miscarriage mc-c6: the 14-week cut-off applies to NHS options only; the 12-week anti-D point matches on both pages.
- med:diabetes-overview dm-c5: the type 2 prevention statement is not in conflict; the type 1 difference is carried by the conflicting claim t1d-c2 (UR-27).
- med:ginkgo-biloba gk-c1 and gk-c2: the trials found no benefit. That is a finding of no effect, not a harm and not a conflict. The enum has no value for "no benefit found"; "insufficient" with the line is the closest honest value.
- med:st-johns-wort sj-c4: the mechanism statements (enzyme induction) may be laboratory-based. The study type of the underlying data was not recorded, so "mechanistic" is not assigned. Open for agent B to check against the abstract.

Other finding: med:acupuncture-chronic-pain ac-c3 (an NHS service statement about who may be offered acupuncture) carries a "TIER 2" line. The owner tier mapping applies to research evidence, not to a patient-information service statement. Agent B to remove the tier line from that claim.

## 4. Why "insufficient" stays for 308 claims

For 307 claims the cited source states no grade. The only enum values that fit are "high", "moderate", "low" or "very_low", and each would invent a grade the source does not give. TIER_MAPPING row 2 says "do not re-grade". For the 16 PubMed-based claims, the design (systematic review, meta-analysis, randomised trial) is higher than a patient-information page, but the abstract gives no certainty rating, so no grade is taken from design. "insufficient" is therefore a fallback meaning "no grade from the cited source". It does not mean that the evidence was found insufficient. The mandatory grading line states this for every claim.

## 5. Mandatory grading line (every claim)

Appended to each claim's limitations text. Exact text per claim is in EVIDENCE_GRADING_PROPOSALS.json (grading_line). Template:

GRADING: source type: <type of each cited source>. Evidence grade stated by the cited source: none in the text read. Enum value '<value>' <reason>. Not independently graded.

The line states the source type (secondary patient-information page, fact sheet, or PubMed design), whether the source gives an evidence level (none in the text read), and that the claim is not independently graded.

## 6. Enum gap for Future

The enum has no value for "source gives no grade" or for an authoritative agency statement. The consequence is that most claims carry a value that can be read as a finding. This is raised as M-12 in research/governance/MIGRATION_COORDINATION.md. The schema is not changed in this branch.

## 7. Apply and validate

1. Agent B appends grading_line to each claim's limitations in the 50 committed records and sets the two proposed values (af-c3-risk-factors, lbp-c3-definition-duration) to conflicting. No other value changes.
2. Agent B runs tools/validate_records.py on a scratch copy (exit 0 expected).
3. Agent A re-reads the records, checks that all 323 grading lines are present and that the value counts match this audit, then updates the counts in state.json and research/CHECKPOINT_LATEST.md.
4. Records not yet committed (any new batch) receive the same line at write time (B- line rule, work_queue B-26).

## 8. Open items

- No clinical reviewer is assigned (UR-09). No grade in this audit is clinical approval.
- The two new conflicts (UR-24, UR-32) and the register items (UR-25, UR-26, UR-27, UR-28, UR-31) are for a qualified reviewer. Clinical review queue: CRQ-051 and CRQ-052 are new, reviewers 0.
- Enum gap: M-12 (Future decision).
