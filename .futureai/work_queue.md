# Work queue (agent A and agent B share this branch; each updates only its own lines)

Key: `[ ]` open, `[x]` done with proof (file or commit), `[!]` needs owner or is externally blocked (blocker and workaround given). Agent A entries are `A-`, agent B entries are `B-`.

## Phase 1 leftovers (agent A)
- [x] A-1.1 Inventory of 66 files, checks A/B/C PASS. Proof: research/audit/PHASE1_INVENTORY.md; PHASE1_FINDINGS.md section 6.1; commit 004b4cc.
- [ ] A-1.2 Line-by-line read of the 18 structure-scan files. Proof will be research/audit/PHASE1_STRUCTURE_SCAN_READ.md.
- [!] A-1.3 ICD-11 fetch. BLOCKED(icd.who.int: curl HTTP 000; WebFetch getaddrinfo ENOTFOUND). Workaround tried: both routes. No other ICD-11 mirror is in the session's allow-list. recommendation: owner allows icd.who.int.

## Phase 4 source register and citation validation (agent A)
- [x] A-4.1 Source register of 25 source entries, all NOT RETRIEVED. Proof: research/sources/SOURCE_REGISTER.md section 1.
- [x] A-4.2 Access attempts with exact results. Proof: SOURCE_REGISTER.md section 2.
- [!] A-4.3 Retrieval of primary text. BLOCKED(healthychildren.org ENOTFOUND; icd.who.int, nhs.uk, nice.org.uk, acog.org, fda.gov, dailymed, medlineplus, who.int HTTP 000; cdc.gov CONNECT 403 policy denial, not retried). Workaround tried: one attempt per host. recommendation: owner allows the listed hosts.

## Phase 6 safety audit (agent A)
- [x] A-6.1 Safety register S-1 to S-17 with source status. Proof: research/safety/SAFETY_AUDIT.md.
- [x] A-6.2 Clinical review queue CRQ-001 to CRQ-021, reviewers none. Proof: research/governance/CLINICAL_REVIEW_QUEUE.md.
- [!] A-6.3 Safety holds on S-1 to S-4. BLOCKED(owner or lead decision; clinical). recommendation: do-not-use pending qualified review.
- [ ] A-6.4 Correction notes research/safety/CORRECTION_NOTES.md: internal-contradiction evidence only; no medical correction without a source.

## Governance deliverables (agent A)
- [x] A-G.1 research/governance/KIT_EVALUATION.md. Proof: file exists; licence UNKNOWN recorded.
- [x] A-G.2 research/governance/MIGRATION_COORDINATION.md. Proof: file exists; no migration action.
- [x] A-G.3 research/README_PROPOSED.md. Proof: file exists; main README not edited.
- [x] A-G.4 .futureai/DECISIONS_AND_BLOCKED.md. Proof: file exists.
- [x] A-G.5 research/governance/UNRESOLVED_REGISTER.md (UR-01 to UR-18). Proof: file exists.
- [x] A-G.6 research/governance/CHANGE_MANIFEST.md. Proof: file exists.

## Checklist, owner questions, indexes (agent A)
- [ ] A-I.1 research/COVERAGE_CHECKLIST.md with real counts and agent B output.
- [ ] A-I.2 research/OWNER_QUESTIONS.md with new items and answered items marked.
- [ ] A-I.3 state.json, research/CHECKPOINT_LATEST.md, diary.
- [ ] A-I.4 Phase 7 index research/INDEX.md (at phase end).

## Agent B (owned by agent B; A integrates)
- B-2 Draft condition records under research/records/<system>/.
- B-5 Traditional-medicine records under research/records/traditional/.

## Validation (agent A, every commit)
- [ ] A-V.1 tools/validate_records.py on a scratch copy with records/ (verbatim output; zero records = vacuous pass).
- [ ] A-V.2 Link and field checks (research/*.md links resolve; state.json required fields present).
