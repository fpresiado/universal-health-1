# Work queue (agent A and agent B share this branch; each updates only its own lines)

Key: `[ ]` open, `[x]` done with proof (file or commit), `[!]` needs owner or is externally blocked (blocker and workaround given). Agent A entries are `A-`, agent B entries are `B-`.

## Phase 1 leftovers (agent A)
- [x] A-1.1 Inventory of 66 files, checks A/B/C PASS. Proof: research/audit/PHASE1_INVENTORY.md; PHASE1_FINDINGS.md section 6.1; commit 004b4cc.
- [x] A-1.2 Line-by-line read of the 18 structure-scan files. Proof: research/audit/PHASE1_STRUCTURE_SCAN_READ.md sections 1-18.
- [!] A-1.3 ICD-11 fetch. BLOCKED(icd.who.int: curl HTTP 000; WebFetch getaddrinfo ENOTFOUND). Workaround tried: both routes. No other ICD-11 mirror is in the session's allow-list. recommendation: owner allows icd.who.int.

## Phase 4 source register and citation validation (agent A)
- [x] A-4.1 Source register of 25 source entries, all NOT RETRIEVED. Proof: research/sources/SOURCE_REGISTER.md section 1.
- [x] A-4.2 Access attempts with exact results. Proof: SOURCE_REGISTER.md section 2.
- [!] A-4.3 Retrieval of primary text. BLOCKED(healthychildren.org ENOTFOUND; icd.who.int, nhs.uk, nice.org.uk, acog.org, fda.gov, dailymed, medlineplus, who.int HTTP 000; cdc.gov CONNECT 403 policy denial, not retried). Workaround tried: one attempt per host. recommendation: owner allows the listed hosts.

## Phase 6 safety audit (agent A)
- [x] A-6.1 Safety register S-1 to S-17 with source status. Proof: research/safety/SAFETY_AUDIT.md.
- [x] A-6.2 Clinical review queue CRQ-001 to CRQ-021, reviewers none. Proof: research/governance/CLINICAL_REVIEW_QUEUE.md.
- [!] A-6.3 Safety holds on S-1 to S-4. BLOCKED(owner or lead decision; clinical). recommendation: do-not-use pending qualified review.
- [x] A-6.4 Correction notes: research/governance/CORRECTION_NOTES.md (IC-01 to IC-35, XC-01 to XC-17); no medical correction made.

## Phase 6 additions (agent A)
- [x] A-6.5 Proposed safety candidates S-18 to S-33 and CRQ-022 to CRQ-047 from the line read. Proof: research/safety/SAFETY_AUDIT.md section 2; research/governance/CLINICAL_REVIEW_QUEUE.md.

## Governance deliverables (agent A)
- [x] A-G.1 research/governance/KIT_EVALUATION.md. Proof: file exists; licence UNKNOWN recorded.
- [x] A-G.2 research/governance/MIGRATION_COORDINATION.md. Proof: file exists; no migration action.
- [x] A-G.3 research/README_PROPOSED.md. Proof: file exists; main README not edited.
- [x] A-G.4 .futureai/DECISIONS_AND_BLOCKED.md. Proof: file exists.
- [x] A-G.5 research/governance/UNRESOLVED_REGISTER.md (UR-01 to UR-18). Proof: file exists.
- [x] A-G.6 research/governance/CHANGE_MANIFEST.md. Proof: file exists.

## Checklist, owner questions, indexes (agent A)
- [x] A-I.1 research/COVERAGE_CHECKLIST.md section D: real counts and agent B output.
- [x] A-I.2 research/OWNER_QUESTIONS.md items 10-16 added; status of items 1-9 recorded.
- [x] A-I.3 state.json, research/CHECKPOINT_LATEST.md updated; diary checkpoint after the commit.
- [x] A-I.4 research/INDEX.md (Phase 7 index).

## Agent B (owned by agent B; A integrates)
- B-2 Draft condition records under research/records/<system>/. [!] BLOCKED(external): 0 of 11 authoritative hosts reachable (proxy 403 CONNECT tunnel failed, all candidates). 0 records written. Proof: research/batches/B_SOURCE_ACCESS.md; research/batches/B_CHECKPOINT.md. recommendation: owner allows the 11 hosts listed in B_SOURCE_ACCESS.md (OWNER_QUESTIONS item 9).
- B-5 Traditional-medicine records under research/records/traditional/. [x] TIER_MAPPING.md written (research/records/traditional/TIER_MAPPING.md). Records BLOCKED by the same external cause as B-2.
- B-6 Tier mapping question for Future: is the schema evidence enum sufficient for owner tiers 3 (preliminary research) and 5 (unsupported claims)? Proposed mapping in TIER_MAPPING.md. Raised for MIGRATION_COORDINATION.md. [!] owner/Future decision.
- B-7 Attribution: lead asked for a Sonnet 5.5 co-author trailer; this worker is Haiku 5.5 and uses the Haiku trailer. Matches UR-12 / D-001. [!] lead to confirm.
- B-8 Counts for A to integrate (batch 0, no records): records 0; sources retrieved 0 of 11 hosts; claims validated 0; scratch validator on empty records = "Records inspected: 0", exit 0 (vacuous).

## Validation (agent A, every commit)
- [x] A-V.1 Validator on scratch copy (empty records/): "Records inspected: 0 / No structured records; coverage and release readiness NOT established." exit 0. Vacuous pass, labelled.
- [x] A-V.2 Link check on research/**/*.md and .futureai/*.md: 0 unresolved; state.json parses with required fields.
