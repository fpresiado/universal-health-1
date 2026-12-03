# DEVELOPER NOTES - known issues, gotchas, things to verify

Read before editing. Every item has an ID and a severity. Open CRITICAL or HIGH items block any "complete" claim.

## Open items

- [CRITICAL] N-001 Unsafe text on pediatric-health: natural-remedies.md, constipation.md, fever-basics.md, cry-cough.md, teething.md, and the translations (see PHASE1_FINDINGS.md section 2). Not corrected here. Needs qualified clinical review.
- [CRITICAL] N-002 Cross-language safety conflicts on pediatric-health translations: ibuprofen age limit (de: 3 months in one entry, 6 months in another), OTC cough and cold age limit (de/fil/ko: 6 years; English: 4 years), eucalyptus oil (fil) against the English warning.
- [HIGH] N-003 No per-claim source references exist on womens-health or pediatric-health. Source lists are per file only and most have no URL retrieval evidence.
- [HIGH] N-004 README claims "peer-reviewed at consultant level" and "every condition is medically verified" have no review evidence (main README.md).
- [HIGH] N-005 Immunization file on pediatric-health: header says VERIFIED 2026-05-11 against the 2024-2025 schedule, which is superseded. Omits HPV, MenACWY, Tdap (11-12 years) and infant RSV immunisation. COVID-19 rules flagged by the file itself as needing a check. Verify against current CDC/ACIP.
- [HIGH] N-006 Safe-sleep room-temperature table (safe-sleep/README.md) conflicts with its own AAP note (70-72 F vs 68-72 F). File marks TOG breakpoints as TODO: verify.
- [HIGH] N-007 Constipation file recommends fruit juice for babies over one month. Contradicts its own "check before treating a baby under 1" line and the AAP guidance against juice under 12 months (verify).
- [MEDIUM] N-008 womens-health cervical-conditions file cites NICE NG12 for cervical screening. NG12 is believed to be the suspected-cancer guideline. Verify.
- [MEDIUM] N-009 womens-health obstetrics file gives the MgSO4 antidote as "calcium gluconate 10 mL of 10%" in one place and "calcium gluconate 1 g IV" in another. Both are about 1 g. Clarify and verify.
- [MEDIUM] N-010 Growth tables (pediatric growth-standards) are transcribed numeric data. Governance SAFETY-QUEUE S004 requires comparison with official datasets. Not done here.
- [MEDIUM] N-011 EPDS file (womens-health perinatal-screening-epds): labels items 1 and 2 "reverse-scored" while the option mapping shows 0 for the top option. Verify against Cox 1987 before use. Licence and public-domain claim unverified.
- [MEDIUM] N-012 Provenance: content on womens-health (postpartum, EPDS) and pediatric-health was exported from a different app ("GuardianNest") on 2026-10-16. Licensing before reuse is required (governance/README.md). Not verified.
- [LOW] N-013 pediatric-health/README.md says "Pediatrics: Active"; main README.md says "Planned". Contradiction, recorded only.

## Gotchas

- `git ls-remote --heads origin` and `git ls-remote origin` gave different lists at different times. Use the full form and record the output.
- The future/medical-governance head moved between reads (5700c41 to f65003b). Always record the SHA read.
- The local ref origin/ccr-8ffb3a5e-1spkyk is stale (it existed locally, not on origin) until the first push.
- The kit's `node .claude/kit-scripts/...` paths do not exist in this repository. Use /home/user/kit-5.3/scripts/... by absolute path. Do not copy kit scripts into the repository.
- The governance schema's validator (tools/validate_records.py) expects a `records/` directory, which does not exist. It reports "No structured records; coverage and release readiness NOT established." This is correct.

## Things to verify (not yet checked)

- ICD-11 chapter list and version: cannot fetch (icd.who.int does not resolve). Re-check after the owner allows the host.
- All dose, threshold and timing claims in every file.
- The statistics quoted in patient-education files (for example "1 in 7", "1 in 1,000", "up to 75%", "2.5% of children under 3").
- All emergency telephone numbers (US, UK, DE, FIL, JA, KO). Verify per jurisdiction.

## Checks run in this phase

Output recorded in PHASE1_FINDINGS.md section 6. Summary: link and required-field check on the research files (see that section for the real output).
