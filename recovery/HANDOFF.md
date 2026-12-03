# HANDOFF - for the next agent or owner

## Where things are

- Research branch: ccr-8ffb3a5e-1spkyk (only branch to commit to; never main; no PR unless the owner asks).
- Audit: research/audit/PHASE1_INVENTORY.md (every file on the three branches), research/audit/PHASE1_FINDINGS.md (issues and checks).
- Coverage checklist: research/COVERAGE_CHECKLIST.md (ICD-11 fetch failed; measured completeness UNAVAILABLE).
- Owner questions: research/OWNER_QUESTIONS.md.
- Project records: BLUEPRINT.md (LOCAL_ONLY, scope, open items), BIBLE.md, state.json, DEVELOPER_NOTES.md.
- Diary: .futureai/diary/sessions/ (written by /home/user/kit-5.3/scripts/diary-append.js run from the project root by absolute path).

## How to re-create the state

1. git fetch origin future/medical-governance; git fetch origin womens-health; git fetch origin pediatric-health (one by name each).
2. git ls-remote origin  (compare with the heads in PHASE1_INVENTORY.md header).
3. git ls-tree -r origin/<branch> to list files; git show origin/<branch>:<path> to read them.
4. The governance tree is the source of the schema and the validator; no schema is adopted.

## Not done (exact next actions)

1. Re-fetch ICD-11 once icd.who.int is allowed (then replace section B of research/COVERAGE_CHECKLIST.md).
2. Read line by line the large files marked "structure+scan" in PHASE1_INVENTORY.md (womens-health rows 3-10, 14-16; pediatric rows 41-43; translations rows 53-56).
3. Owner answers OWNER_QUESTIONS.md. Until then, no condition records and no schema adoption.
4. Z: backup: BLOCKED(Z: unreachable). A C: copy under backup/ has not been made (not on the authorised file list for this phase).

## Failures to know about

- icd.who.int: getaddrinfo ENOTFOUND.
- Z: and PowerShell absent in this container.
- Kit hooks not installed in this repository; no automatic push or Stop-gate backup.
- git ls-remote --heads once omitted future/medical-governance; the full form did not. Use the full form.
