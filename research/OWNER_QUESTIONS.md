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

## 10. Safety-concern reporting route

- Question: where should a user report a safety concern about the content (wrong dose, wrong age, unsafe instruction)? The proposed README (research/README_PROPOSED.md) states that the route is not yet defined.
- Evidence: README_PROPOSED.md; no contact or channel exists in any branch.
- Recommendation (not a decision): name one channel and one reviewer before any public release. Do not reuse an existing hotline as the channel.
- Blocked until answered: the README text and any public release.

## 11. Schema gaps for the Future branch

- Question: the schema on future/medical-governance has no "draft_unreviewed" status and no AI-assisted label field, and the validator refuses advanced statuses. Add these, or confirm the title and limitations convention?
- Evidence: MIGRATION_COORDINATION.md M-1 to M-4; agent B TIER_MAPPING.md (evidence enum for owner tiers 3 and 5, item B-6).
- Blocked until answered: any draft record under research/records/.

## 12. Kit licence

- Question: is there a licence for /home/user/kit-5.3? There is no LICENSE file; the licence is UNKNOWN.
- Evidence: research/governance/KIT_EVALUATION.md.
- Blocked until answered: copying any kit file into the repository.

## 13. Validator version pin

- Question: the validator requirements pin jsonschema 4.25.1; the scratch run used 4.26.0. Which version is the reference?
- Evidence: research/CHECKPOINT_LATEST.md (validator section); UNRESOLVED_REGISTER UR-11.
- Blocked until answered: a validator result that other people can reproduce.

## 14. Safety holds for the proposed candidates

- Question: confirm the do-not-use holds for S-1 to S-4 (already asked in DECISIONS [!] items) and decide whether the 15 proposed candidates in SAFETY_AUDIT.md section 2 are opened as holds or as review items.
- Evidence: research/safety/SAFETY_AUDIT.md sections 1 and 2; CRQ-001 to CRQ-047.
- Recommendation (not a decision): hold the CRITICAL items (S-1 to S-4, and proposed S-20) pending qualified review; route the rest.
- Blocked until answered: any change to the text of the affected files (none is made by agent A).

## 15. Source for each numeric table

- Question: name one primary source for each numeric table that appears in more than one language: feeding volumes (de, fil, ko and ja tables differ), room temperature band (en 20-22 C; de, fil, ko and ja winter 18-20 C), EPDS cut-off (ja 9; others 10), and the ORS minimum age.
- Evidence: CORRECTION_NOTES.md XC-03, XC-04, XC-05; CRQ-016, CRQ-022, CRQ-039, CRQ-040.
- Blocked until answered: any translation edit. Source retrieval is blocked (item 9).

## 16. Poison-centre coverage by country

- Question: which countries does each translation cover? The German file gives one Berlin number labelled nationwide; the Korean header gives 1588-1500; the Filipino and Japanese files give no poison number; the English file gives a US number only.
- Evidence: CRQ-035; SAFETY_AUDIT S-28.
- Blocked until answered: the emergency sections of each translation.

## Status of items 1 to 9 (agent A, Phase 1 close)

- 1 (kit edition): open. No change.
- 2 (schema adoption): open. Blocked; no record written.
- 3 (merge or keep): open. No migration action.
- 4 (README claims): open. Replacement text in README_PROPOSED.md; main README not edited.
- 5 (GuardianNest licence): open.
- 6 (Oracle+REM header): open. No RAG or FM call made; LOCAL_ONLY.
- 7 (safety items for a qualified reviewer): open. Now extended by items 14 to 16 and by CRQ-022 to CRQ-047.
- 8 (research branch name): open. Assumption A1 in state.json.
- 9 (network access): open. Blocked host list in research/sources/SOURCE_REGISTER.md and research/batches/B_SOURCE_ACCESS.md.
- 17 (WHO terms, legal): WHO fact-sheet pages carry the WHO website copyright notice (non-commercial; prior written authorisation for substantial reproduction). The CC BY-NC-SA 3.0 IGO licence is stated only for materials issued under it, and the status of each fact sheet is UNVERIFIED. Question: may the repository use and redistribute WHO-sourced summaries on these terms, and does a non-commercial restriction apply? Record: research/governance/LICENCE_REGISTER.md; CRQ-053; LEGAL_RISK_REGISTER LR-03. Open; lawyer advised.
- 18 (journal abstracts, legal): PubMed records cite journal abstracts. 6 of 14 efetch records state publisher copyright. Question: may the repository keep short paraphrases and short quotations of abstracts on that basis? Record: CRQ-054; LEGAL_RISK_REGISTER LR-03. Open; lawyer advised.
- 19 (repository licence, legal): No LICENSE or COPYING file on any branch or in kit-5.3. Question: which licence applies to the repository's own content, and is the repository public or private? (gh repo view returned HTTP 403 from this session.) Record: LEGAL_RISK_REGISTER LR-04, LR-10. Open.
- 20 (owner display name, privacy): The owner's display name and GitHub handle appear in project metadata (BLUEPRINT.md, state.json, BIBLE.md). Question: keep, or replace with a role name before any public visibility? Record: LEGAL_RISK_REGISTER LR-09. Open.

