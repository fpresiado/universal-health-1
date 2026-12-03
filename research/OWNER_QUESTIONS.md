# OWNER QUESTIONS (for Isko). Nothing below is decided by the research agent.

Each question names the decision, the evidence, and what is blocked until it is answered. Answers go into this file or BLUEPRINT.md, with the date.

## 1. Kit edition (personal or business) for a public repository

- Question: is the personal kit (/home/user/kit-5.3, branch personal) the right edition for this repository? The personal kit's AGENTS.md says it is for personal apps and that a store or customer app means the wrong kit. This repository is a medical reference that its own governance says is "public" (governance/README.md). Mandate for now: the lead has ordered the personal kit to be followed as the owner's workflow.
- Not decided here. Asked to confirm.
- Blocked until answered: nothing in Phase 1; any public release decision.

## 2. Schema adoption

- Question: adopt the proposed schema schemas/medical-record.schema.json on future/medical-governance (status "proposed; not clinical approval")? Adoption is a schema change, so per the brief it needs a documented GitHub pull request, and per the lead it needs the owner to request that PR.
- Evidence: the schema has required fields id, title, status, claims, sources, with claim-level source_ids, population, jurisdiction, evidence and limitations; the review object is required for clinically_reviewed, safety_tested and approved. The validator refuses advanced review states "until independent approval verification is implemented".
- Blocked until answered: writing any condition record. No record is written and the schema is not copied.

## 3. pediatric-health and womens-health: merge or keep separate

- Question: keep the two branches as they are, or merge them under the legacy/<branch>/ path (governance/MIGRATION.md)? Merging is not done in Phase 1.
- Evidence: pediatric-health contains postpartum content that the README says lives on womens-health, and the translations duplicate both (PHASE1_FINDINGS.md D-3, D-4). pediatric-health's own README calls its content "not consultant-reviewed".
- Blocked until answered: any migration step.

## 4. The README claims

- Question: the main README.md says all content is "peer-reviewed at consultant/attending-physician level" and "every condition ... is medically verified". No review evidence exists. Correct or remove these claims? (Not edited by the research agent.)
- Evidence: PHASE1_FINDINGS.md U-1, C-8.

## 5. Provenance and licence of GuardianNest content

- Question: content on womens-health (postpartum, EPDS) and pediatric-health (all files) was exported from the GuardianNest app on 2026-10-16. Is there a licence or permission to reuse it? Who is the app's owner?
- Evidence: governance/README.md requires source licensing before reuse; each file says its sources have "not been independently re-verified".
- Blocked until answered: reuse of those files in any approved content.

## 6. Translations and the Oracle+REM RAG header

- Question: the Japanese translation header says "Japanese Knowledge Base for Oracle+REM RAG System". Is any of this content loaded into a RAG, FM or Qdrant system? The data mode is LOCAL_ONLY; no such call has been made.
- Confirm: no content leaves the repository for any RAG or FM system while the mode is LOCAL_ONLY, or state the mode change needed (DATA_MODES.md requires written approval).

## 7. Clinical safety items needing a qualified reviewer now

- Please confirm a qualified reviewer for: (a) constipation.md juice advice; (b) natural-remedies.md eucalyptus oil (fil) and honey dose; (c) ibuprofen age limits (de, English); (d) OTC cough and cold age limits (de, fil, ko vs English); (e) immunisation schedule omissions (HPV, MenACWY, Tdap, RSV) and COVID-19 rules; (f) safe-sleep room-temperature table and TOG rows.
- Note: each file marks itself "not clinically reviewed". Nothing has been corrected in the existing files; the brief requires existing research to be preserved.

## 8. Research branch name

- Assumption (state.json A1): ccr-8ffb3a5e-1spkyk is the research branch. Confirm.

## 9. Network access

- ICD-11 (icd.who.int) does not resolve in this session. Allow it so the coverage checklist can be measured against the fetched classification.
