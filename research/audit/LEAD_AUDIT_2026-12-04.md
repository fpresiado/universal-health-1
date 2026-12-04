# Lead audit of Haiku worker output (A and B), 2026-12-04

Auditor: lead agent (not a clinician). Method: independent scripts and live fetches; the workers' own reports were not relied on. This is a technical and source-fidelity audit. It is NOT clinical review, and nothing here approves any content for clinical use.

## Verified (with the check that proved it)
- Branch integrity: main f5fe7eb, pediatric-health 5ca8ade, womens-health 46d24c2 unchanged. Research branch vs main: 12,583 insertions, 0 deleted lines, README.md identical to main. future/medical-governance was updated by its owner, not by the workers.
- 50 records, 323 claims, 15 body-system or traditional folders. Every record validates against future/medical-governance schemas/medical-record.schema.json with jsonschema 4.26.0: 0 errors. Future's tools/validate_records.py: "Records inspected: 50", exit 0 (structural only).
- All 50 records status "draft"; none has a review object; all titles carry "[AI-assisted draft]"; every claim carries a "not clinically reviewed" line; no dangling source ids; no quote longer than 25 words.
- Citations: 104 unique URLs; 90 fetched HTTP 200; 14 PubMed pages are bot-challenged on direct fetch and were read through NCBI E-utilities (14 of 14 articles returned, titles match).
- Claim fidelity (automated): for all 323 claims, every number in the claim text was searched in the cited pages. 3 apparent misses and 4 quote-matching misses were each checked by hand: all were artefacts of the checker (en-dash, thousands separator, "Three thousand sixty-nine", curly quotes). 0 confirmed errors. Hand-checked against live pages: WHO diabetes 9.5 million / 500 000, MedlinePlus "can't be prevented", GEM ginkgo trial hazard ratios and n=3,069 (2,587 + 482), acupuncture IPD update 39 trials / 20,827 patients, Parkinson's UK helpline, NHS ibuprofen "over 3 months ... 3 to 6 months if over 5kg" (safety item S-3).
- No email addresses, tokens or personal data found in the research files (one public charity helpline number, quoted from an NHS page).

## Findings that need action
1. state.json is stale and contradicts reality (says Phase 1, condition_records_written 0, schema_adopted false, ICD-11 cdn.who.int HTTP 000). Kit Law 2: records must match reality. Owner of fix: agent A.
2. No LICENSE file exists in this repository. All 114 source licence fields read "UNVERIFIED". Public-repo legal exposure; assigned to agent A (LICENCE_REGISTER.md, LEGAL_RISK_REGISTER.md).
3. Evidence grading is a fallback, not a grade: 310 of 323 claims are "insufficient" because the cited pages state no grade. Assigned (EVIDENCE_GRADING_AUDIT.md, delegated lines applied by agent B).
4. Source quality: 101 of 114 source entries are patient-information pages (NHS 42, MedlinePlus 33, WHO fact sheets 26). Only the traditional-medicine records cite journal literature. Owner Phase 4 asks for guidelines and systematic reviews first. Gap: add guideline or systematic-review sources (NICE, WHO guidelines, Cochrane, USPSTF, society guidelines) to each record.
5. Phase 3 field coverage is thin: claim topics are mostly definition (41), symptoms (34), treatment (27), causes (26), diagnosis (22). Medication information, contraindications, pregnancy and breastfeeding, paediatric and geriatric notes, global variation and research gaps appear rarely or not at all. 139 of 323 claims rest on a single source.
6. Coverage is not measurable: ICD-11 chapter list only partly retrieved. 50 records are a small fraction of the scope; no completeness claim is made or supported.
7. Safety items S-1 to S-4 (juice in infants, eucalyptus, ibuprofen age, vaccine omissions) remain open conflicts and need a qualified clinician; no reviewer is assigned.

## Not checked
Claim fidelity for non-record files (safety audit tables, governance files) was spot-checked only (S-3). Claims were checked for number/quote presence, not for every qualitative paraphrase. No clinician has reviewed anything.
