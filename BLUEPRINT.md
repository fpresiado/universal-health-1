# BLUEPRINT - Universal Medical Knowledge Repository (research branch)

Owner: Isko (fpresiado). Repository: https://github.com/fpresiado/universal-health-1
Research branch (only branch this agent may commit to): ccr-8ffb3a5e-1spkyk
Written: 2026-12-03 by the Phase 1 research agent (claude-haiku-5-5), following the owner brief.

## Data mode

Data mode: LOCAL_ONLY

Basis: no owner declaration of a data mode exists for this project. The kit rule for an undeclared mode is to act as LOCAL_ONLY and stop before any FM call (docs/DATA_MODES.md). No FM, Qdrant, Oracle or any other network call with repository data is made. The lead's decision (2026-12-03) confirms LOCAL_ONLY. Changing the mode needs Isko's written approval recorded here.

## What this project is

A medical knowledge repository: research content organised by specialty, with evidence grading, claim-level source references and clinical review queues. It is not a personal app. The kit's applicability to a public repository is an OPEN QUESTION for Isko (see OPEN ITEMS, item 1).

## Scope of the current work (Phase 1 only)

1. Inventory every file on every remote branch: womens-health, pediatric-health, future/medical-governance (main has only README.md).
2. Audit: duplicates, contradictions, unsupported claims, outdated guidance, unsafe instructions, missing references, provenance. Nothing is deleted. Nothing medical is quoted as true. Unverifiable items are marked UNVERIFIED.
3. Coverage checklist measured against classifications. Fetch failures are recorded exactly; unsourced categories are marked PROPOSED-UNSOURCED.
4. Owner-questions list.

Out of scope for this phase: writing condition records; adopting or copying the schema on future/medical-governance; any change to main; any pull request; merging or deleting any branch.

## Locations

- research/audit/PHASE1_INVENTORY.md: every file, its branch, its status.
- research/audit/PHASE1_FINDINGS.md: duplicates, contradictions, unsafe text, missing references, provenance.
- research/COVERAGE_CHECKLIST.md: coverage checklist and what could not be fetched.
- research/OWNER_QUESTIONS.md: questions that only the owner can decide.
- BIBLE.md, state.json, DEVELOPER_NOTES.md, recovery/HANDOFF.md: kit project files.
- .futureai/diary/sessions/: project diary (written by the kit script).

## Open items (need Isko)

1. Kit edition: confirm the personal kit is the right edition for a public repository. Not decided here.
2. Schema adoption: whether the proposed schema on future/medical-governance is adopted, and through which pull request.
3. Whether pediatric-health and womens-health are merged or kept as separate branches.
4. The README claims "peer-reviewed at consultant level" and "every condition is medically verified". No review evidence exists in the repository.
5. Provenance and licensing of content exported from the GuardianNest app (see PHASE1_FINDINGS.md).
6. The Japanese translation header names an "Oracle+REM RAG System". Confirm no content is loaded into any RAG or FM system while the mode is LOCAL_ONLY.
7. The COVID-19 immunisation rules and the 2024-2025 CDC schedule need current checking (outside this phase).

## Kit items that cannot run in this container

- Z: drive: absent. Backup to Z: is BLOCKED(Z: unreachable).
- PowerShell: absent. deploy_personal_kit.ps1 is N/A (cannot run).
- Kit hooks: not installed in this repository, so the Stop gate and automatic push do not run.
- kit-sync.js: not installed in the project. Pushes use plain git push to the research branch (lead decision, documented in DEVELOPER_NOTES.md).
