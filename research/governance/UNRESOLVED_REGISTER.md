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
| UR-18 | Structure-scan files: line-by-line read | agent A | worker (in progress) | open | research/audit/PHASE1_INVENTORY.md; work_queue A-1.2 |
