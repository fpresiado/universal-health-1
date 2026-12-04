# Decisions and blocked items (agent A, branch ccr-8ffb3a5e-1spkyk)

Format. `D-###` = decision taken by the worker, with the reason. `- [!]` = not the worker's to decide (law, security, schema or PR action, merge to main, clinical approval, migration); each has a recommendation for the owner or lead.

## Decisions

- D-001 Commit attribution. The harness attribution reminder specifies `Co-Authored-By: Claude Haiku 5.5` and the session URL. The runtime model is claude-haiku-5-5. The lead's earlier instruction named Sonnet 5.5. Decision: use the Haiku trailer so attribution matches the model that did the work. Reason: accuracy of attribution. Flagged below.
- D-002 Safety numbering. Phase 1 numbering S-1 to S-17 (research/audit/PHASE1_FINDINGS.md) is kept. The lead's S-1 to S-16 list is fully covered; S-17 is also covered.
- D-003 Source access. Every authoritative host tested in this session failed (see research/sources/SOURCE_REGISTER.md). No source was fetched. No figure, dose or threshold is filled from memory. Items stay UNVERIFIED or PROPOSED-UNSOURCED.
- D-004 Existing content is not edited. The brief requires preservation. Safety issues are recorded as findings, correction notes and review-queue entries under research/safety/ and research/governance/.
- D-005 Draft record policy for agent B's records: `status` "draft", title prefixed "[AI-assisted draft]", claim limitations state "not clinically reviewed", no reviewer, approval or clinically-reviewed fields. Applies because the schema has no draft_unreviewed status and no AI-label field (see [!] schema gap below).
- D-006 Validator output is reported as it runs. An exit 0 with zero records is a vacuous pass and is labelled that way, not as coverage.
- D-007 Kit files are not copied into the repository. Kit concepts are adapted and documented in research/governance/KIT_EVALUATION.md. No kit file is copied verbatim.
- D-008 Phase 1 leftovers: the line-by-line read of the 18 structure-scan files is done in this worker's batch (see research/audit/PHASE1_STRUCTURE_SCAN_READ.md when written). It does not change any branch.
- D-009 Blocked items are written as `BLOCKED(<cause>)` with the exact error and the workaround tried, not as complete.

## Blocked or owner items

- [!] Kit licence UNKNOWN. /home/user/kit-5.3 has no LICENSE file and no licence-named file at the root. The only licence words are rules about licence checks. recommendation: owner states the licence in writing before any kit file is reused. Until then, kit files are not copied.
- [!] Diary commit to a public branch. The repository diary (.futureai/diary) holds session metadata. recommendation: owner confirms it may be committed to this branch, or it is kept local.
- [!] Safety-concern reporting route for README_PROPOSED.md. recommendation: owner names a channel.
- [!] Kit edition for a public repository (OWNER_QUESTIONS item 1). recommendation: owner confirms or chooses a public-repo kit edition. Worker has not decided this.
- [!] Schema gap: no `draft_unreviewed` status and no AI-label field in schemas/medical-record.schema.json (future/medical-governance f65003b). recommendation: Future adds both before any record is merged anywhere. Worker does not change the schema.
- [!] Safety holds on CRITICAL items S-1, S-2, S-3, S-4 (juice before 12 months, eucalyptus oil, ibuprofen age, immunisation omissions). recommendation: owner or lead marks these as do-not-use pending qualified clinical review. Worker has not decided clinical status.
- [!] Clinical reviewer. None assigned. recommendation: owner names a qualified reviewer for the CLINICAL_REVIEW_QUEUE items.
- [!] Authoritative source access. Official hosts do not resolve or are policy-blocked in this session (SOURCE_REGISTER.md). recommendation: owner allows the listed hosts in the session network settings, then the worker re-runs Phase 4 retrieval.
- [!] ICD-11 classification fetch (icd.who.int does not resolve). recommendation: same as above.
- [!] Z: backup BLOCKED(Z: unreachable). recommendation: owner confirms a backup target that is reachable from this session.
- [!] Model trailer mismatch (D-001). recommendation: lead confirms Haiku trailer.
- [!] Merge or keep pediatric-health and womens-health; migration of any file. recommendation: none from the worker; Future decides (MIGRATION_COORDINATION.md).
- [!] README claims in main README.md ("peer-reviewed at consultant level", "medically verified"). Worker wrote research/README_PROPOSED.md but did not edit main. recommendation: owner or Future approves the replacement text and merges it.
- [!] GuardianNest licence and provenance for womens-health and pediatric-health content. recommendation: owner supplies licence or permission in writing.
- [!] Validator dependency pin: requirements pin jsonschema[format]==4.25.1; 4.26.0 is installed in this session. recommendation: Future confirms the pin or updates it; the worker used the installed version and recorded it.
