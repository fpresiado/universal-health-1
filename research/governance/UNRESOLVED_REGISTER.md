# Unresolved register (agent A, shared with agent B by reference)

Each item has an owner or blocker. Items are not closed without proof. "Owner" means the decision is not the worker's to make.

| ID | Item | Type | Owner or blocker | Status | Evidence / link |
|---|---|---|---|---|---|
| UR-01 | ICD-11 classification not fetched | blocker | BLOCKED(icd.who.int does not resolve); owner allows host | open | research/sources/SOURCE_REGISTER.md A-01 |
| UR-02 | No authoritative primary source retrieved (AAP, CDC, NHS, NICE, ACOG, FDA, DailyMed, MedlinePlus) | blocker | BLOCKED(DNS failure or proxy 403); owner allows hosts | open | SOURCE_REGISTER.md section 2 |
| UR-03 | Kit licence unknown (no LICENSE in /home/user/kit-5.3) | owner | owner | open | research/governance/KIT_EVALUATION.md |
| UR-04 | Kit edition for a public repository | owner | owner (OWNER_QUESTIONS 1) | open | OWNER_QUESTIONS.md |
| UR-05 | Schema lacks draft_unreviewed status and AI-label field | owner (schema) | Future (future/medical-governance) | open | MIGRATION_COORDINATION.md |
| UR-06 | README claims ("peer-reviewed at consultant level", "medically verified") | owner | owner or Future | open; replacement drafted in research/README_PROPOSED.md | PHASE1_FINDINGS U-1, C-8 |
| UR-07 | GuardianNest licence and provenance | owner | owner | open | OWNER_QUESTIONS 5 |
| UR-08 | Safety holds on S-1 to S-4 | clinical | owner or lead; qualified reviewer | open | SAFETY_AUDIT.md; CLINICAL_REVIEW_QUEUE.md |
| UR-09 | Clinical reviewer not assigned | clinical | owner | open | CLINICAL_REVIEW_QUEUE.md |
| UR-10 | Validator vacuous on zero records | tool | worker (report only) | open until records exist | CHANGE_MANIFEST.md validation section |
| UR-11 | jsonschema pin 4.25.1 vs installed 4.26.0 | tool | Future | open | DECISIONS_AND_BLOCKED.md |
| UR-12 | Commit trailer model mismatch (Haiku vs Sonnet) | attribution | lead | open | DECISIONS_AND_BLOCKED.md D-001 |
| UR-13 | Z: backup unreachable | blocker | BLOCKED(Z: unreachable) | open | state.json B1 |
| UR-14 | Merge or keep pediatric-health and womens-health | owner (migration) | Future and owner | open; no action taken | OWNER_QUESTIONS 3 |
| UR-15 | Oracle+REM RAG header in ja translation (no RAG use confirmed) | owner | owner | open | OWNER_QUESTIONS 6 |
| UR-16 | Phone numbers in postpartum and EPDS files not checked | source | BLOCKED(no source host reachable) | open | SOURCE_REGISTER SR-25 |
| UR-17 | Japanese immunisation schedule not checked | source | BLOCKED(no source host reachable); owner | open | SAFETY_AUDIT S-17 |
| UR-18 | Structure-scan files: line-by-line read | agent A | closed by agent A (18 of 18 read) | closed; findings in PHASE1_STRUCTURE_SCAN_READ.md sections 10-18 | research/audit/PHASE1_STRUCTURE_SCAN_READ.md; work_queue A-1.2 |
| UR-19 | Proposed safety candidates S-18 to S-33 need owner numbering and holds | owner | owner and qualified reviewer | open | SAFETY_AUDIT.md section 2; OWNER_QUESTIONS 14 |
| UR-20 | Internal contradictions (IC-01 to IC-35, XC-01 to XC-17) need source resolution | reviewer | qualified reviewer, with retrieved source | open; no correction made | research/governance/CORRECTION_NOTES.md |
| UR-21 | Feeding-volume tables differ (ja vs de, fil, ko); room temperature bands differ (en vs others) | reviewer | qualified reviewer, one source | open | CRQ-016, CRQ-039, CRQ-040 |
| UR-22 | Poison-centre numbers and country scope | owner | owner, and a reviewer for the numbers | open | CRQ-035; OWNER_QUESTIONS 16 |
| UR-23 | Perinatal crisis wording; suicidal ideation pathway absent in the mental-health file | owner | owner and perinatal psychiatry reviewer | open | CRQ-036; OWNER_QUESTIONS 10 |
| UR-24 | Atrial fibrillation age risk: MedlinePlus "over age 65" (increases with age) vs NHS "aged 55 or older" (risk factor). Both retrieved 2026-12-04; not chosen. Agent B record med:atrial-fibrillation carries both. | reviewer | qualified reviewer, one authority per jurisdiction | open | research/sources/CITATION_VALIDATION.md section 5 (B1, B2) |
| UR-25 | Hypertension categories: MedlinePlus stage table (stage 1 from 130 to 139 or 80 to 89; stage 2 from 140 or 90) vs NHS "140/90 or higher" as the usual threshold. Framing difference, not confirmed as contradiction. | reviewer | qualified reviewer | open | CITATION_VALIDATION section 5 (B5, B6) |
| UR-26 | Heart failure cause lists differ in content (MedlinePlus list vs NHS list). Not confirmed as a factual contradiction. | reviewer | qualified reviewer | open | CITATION_VALIDATION section 5 (B3, B4) |
| UR-27 | Type 1 diabetes: WHO diabetes fact sheet (https://www.who.int/news-room/fact-sheets/detail/diabetes; JSON-LD dateModified 2026-11-11; fetched 2026-12-04) says "Neither its cause nor the means to prevent it are known". MedlinePlus type 1 page (https://medlineplus.gov/diabetestype1.html, "August 24, 2026" in page) says "Type 1 diabetes is an autoimmune disease" and "Type 1 diabetes can't be prevented". Locator: the "cannot be prevented" statement is on diabetestype1.html, not diabetes.html as cited by agent B. Cause statements still differ (WHO: cause not known; MedlinePlus: autoimmune). Prevention: both say not preventable. | reviewer | qualified reviewer decides the cause wording; agent B corrects the locator (A- to B- line in work_queue) | open (locator fixed in evidence; cause conflict stays) | CITATION_VALIDATION section 6.3 U-23; B_3.md contradictions 1 |
| UR-28 | Type 2 diabetes risk groups by age and ethnicity: NHS sentence ambiguous as extracted by agent B. Not interpreted in this register. | agent B | agent B to re-read the NHS page and state the exact text | open | B_3.md contradictions 2; CITATION_VALIDATION B19 |
| UR-29 | Miscarriage gestational cut-off: NHS "loss of a pregnancy before 24 weeks" (NHS miscarriage page, 2026-08-19) vs MedlinePlus "before the 20th week" (MedlinePlus miscarriage page, 2025-07-02). Both read by A on 2026-12-04. Not reconciled. | reviewer | qualified reviewer, one authority per jurisdiction | open | CRQ-048; B_13.md item 1 |
| UR-30 | Pre-eclampsia aspirin timing: NHS "every day from week 12 of pregnancy" if the midwife or doctor judges higher risk (NHS pre-eclampsia page, 2026-08-11) vs MedlinePlus "in the second trimester, if you are at risk ... and your provider recommends" (MedlinePlus pre-eclampsia page, 2024-05-29). Both read by A; the wording is different, and whether they conflict is for the reviewer. | reviewer | qualified reviewer | open | CRQ-049; B_13.md item 2 |
| UR-31 | St John's wort depression evidence: agent B marks the evidence "conflicting" (tier 2) because the 2005 BJPsych meta-analysis reports trials that disagree. Source text not re-read by A in this pass. | reviewer and agent B | agent B to cite the locator; reviewer to decide | open | CRQ-050; B_15.md (conflict) |
| UR-32 | Low back pain chronic cut-off: WHO "over 12 weeks" vs MedlinePlus "from three months" (both retrieved 2026-12-04). Claim lbp-c3-definition-duration set to conflicting in the grading proposal. | reviewer | qualified reviewer, one authority per jurisdiction | open | research/governance/EVIDENCE_GRADING_AUDIT.md; CRQ-052 |
