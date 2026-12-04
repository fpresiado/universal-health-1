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

## Decisions from the Phase 1 line-by-line read (agent A, 2026-12-04)

- D-010 | Method: each structure-scan file read in full in chunks, with findings recorded per file in research/audit/PHASE1_STRUCTURE_SCAN_READ.md. Growth tables and milestone tables checked by script for structure only. Reason: no source retrieved, so no cell value can be verified; structure is the only check available.
- D-011 | Proposed safety rows S-18 to S-33 (S-30 unused) are proposals for owner numbering, not decisions. Reason: avoid renumbering S-1 to S-17 and keep the register stable until the owner decides.
- D-012 | No existing content file edited, including translations and womens-health files with internal contradictions. Contradictions recorded in research/governance/CORRECTION_NOTES.md. Reason: the brief preserves existing research, and there is no source to correct against.
- D-013 | Cross-language values that disagree (feeding volumes, room temperature, EPDS cut-off, ORS age, baby-blues prevalence) are recorded as contradictions and not resolved in favour of any language. Reason: no source; choosing a value would be a medical decision.
- D-014 | COVERAGE_CHECKLIST section D uses counts only. No coverage percentage. Reason: measured completeness stays UNAVAILABLE (no classification fetched).
- D-015 | Shared work_queue.md: agent A commits only A lines (committed version built from HEAD plus A edits); agent B's uncommitted lines stay in the working tree. Reason: git rules in the coordinator brief (stage owned files only).
- [!] D-016 | Owner decisions needed from the read: ORS identity and minimum age (CRQ-022); incline sleep advice (CRQ-023); rectal cotton-bud procedure (CRQ-025); infant rescue wording (CRQ-028); lay CPR coverage (CRQ-029); poison-centre scope (CRQ-035); perinatal crisis wording (CRQ-036). | recommendation: hold the CRITICAL and HIGH items pending qualified review; owner to name a reviewer.

- D-017 | Fetch only hosts on the owner's allow-list (coordinator message, 2026-12-04). Reason: 26 citation URLs and the id.who.int API are on other hosts; they are recorded as NOT FETCHED or BLOCKED, not requested. Source: research/sources/CITATION_VALIDATION.md sections 1 and 4.
- D-018 | Conflicting authorities recorded, not chosen: juice (AAP vs NHS), ibuprofen age (NHS vs US label vs file), OTC cough age (AAP under 4 vs CDC under 6), atrial fibrillation age (MedlinePlus over 65 vs NHS 55 or older). Reason: no clinical reviewer assigned; choosing would be a medical decision. Queued in CRQ-001, CRQ-003, CRQ-008, UR-24.
- D-019 | Draft-note corrections are made in research/safety/SAFETY_AUDIT.md section 3 only. Reason: rule "no content edit" in CORRECTION_NOTES.md. No existing content file changed.
- D-020 | Agent B's uncommitted batch 3 (research/records/endocrine-metabolic) is not counted in committed totals and not staged by agent A. Reason: shared working tree; agent B owns those files. The counts are re-read at the checkpoint.
- [!] D-021 | ICD-11 chapter and block listing still BLOCKED. The browser page at icd.who.int is an HTML shell; the data API is at id.who.int (not on the owner's list, refused by the proxy) and needs a bearer token. recommendation: owner adds id.who.int to the allow-list and decides whether an ICD API client credential is provided through request_credential. No token was requested in this run.
- [!] D-022 | Phase 6 holds: S-1 to S-4 remain safety holds pending clinical review; the source check in SAFETY_AUDIT section 3 shows conflicts for S-1, S-3, S-4, S-7 and S-8. recommendation: owner or clinical lead decides the holds; no clinical reviewer assigned.
- [!] D-023 | Remaining host gaps for source checks: 26 citation URLs (CITATION_VALIDATION section 4); fda.gov; mhlw (S-17). recommendation: owner adds the hosts or names allowed substitutes.
- D-024 | Secondary hosts replaced, not deleted. For each citation on a host not on the list (sleepfoundation, seattlechildrens, mayoclinic, lullabytrust, jognn, chop, postpartum.net, nationaleczema, clevelandclinic, llli, kidshealth) an allowed primary or topic-level page was read where one exists; the original citation is kept and labelled "secondary, not retrieved". Reason: coordinator instruction 2026-12-04. Source: research/sources/CITATION_VALIDATION.md section 6.2.
- D-025 | ICD-11 credential not requested. id.who.int returns 401 without a bearer token. Reason: coordinator instruction (no client credential, no account). The ICD-11 chapter list stays NOT RETRIEVED. Owner item D-021 remains as the only route.
- D-026 | S-12, S-14, S-15, S-16 closed by source search and not sent to the owner as "name the page". Status per item: PARTIAL, PARTIAL, CONSISTENT, PARTIAL. Reason: coordinator instruction 2026-12-04 (locate gap, not an owner item). Source: research/safety/SAFETY_AUDIT.md section 4.
- D-027 | Agent B conflicts registered, not chosen: UR-29 (miscarriage 24 vs 20 weeks), UR-30 (pre-eclampsia aspirin timing wording), UR-31 (St John's wort evidence locator). Reason: no clinical reviewer; both sources read by A.
