# B_REMEDIATION_R2 - directive item (5): five records where CDC or AAP sources were removed

Source of items: coordinator directive (5) after the B-CDC work in B_REMEDIATION_R1.md. Each of the five records must keep at least one authoritative source and honest coverage claims; core content is rebuilt only from NHS, NICE, WHO or MedlinePlus pages read this session. Validator and claim checker outputs are at the end.

## Reason for all removals
The licence or reuse terms for the CDC pages and the AAP pages were not verified (see B_REMEDIATION_R1.md, B-CDC: no reuse statement found at cdc.gov/other/policies.html or cdc.gov/other/disclaimer.html; aap.org terms page returned CONNECT 403). A source whose reuse terms are unverified was therefore removed, with every claim that cited only that source. No CDC or AAP entry is reintroduced in these records.

## Per-record status after R2

### 1. med-infant-safe-sleep (adolescent-paediatric)
- Removed in R1: src-aap-infant-sleep; claims sids-c1 and sids-c2 (cited only AAP).
- Rebuilt in R2 from the NHS SIDS page (src-nhs-sids, https://www.nhs.uk/conditions/sudden-infant-death-syndrome-sids/, cache 556, read 2026-12-04). New claims, each cited to src-nhs-sids only, each with a GRADING line and the NHS licence:
  - ism-c6-back (lie the baby on the back for sleep)
  - ism-c7-cot (a separate cot in the same room for at least the first 6 months; clear cot)
  - ism-c8-bedding (no pillows, duvets, bumpers, loose blankets, soft toys, pods or nests)
  - ism-c9-sofa (not on a sofa or armchair)
  - ism-c10-smoke (no smoking around the baby)
  - ism-c11-bed-share (bed-sharing conditions as the NHS page states them)
  - ism-c12-dummy (the NHS page states that a dummy may lower SIDS risk, per some research)
- sids-c3-definition limitation now says that AAP statements were removed in R1 and cites this log.
- Coverage left: NHS only. The AAP safe-sleep statements that were removed are not restored. The record does not state a US authority position.

### 2. med-contraception-overview (reproductive-maternal-neonatal)
- Removed in R1: src-cdc-contraception; claims contra-c3-cdc-factors and contra-c4-cdc-voluntary (cited only CDC).
- Remaining: src-nhs-contraception (contra-c1-nhs-scope, contra-c2-nhs-choice); src-mp-birth-control (contra-c5-mp-definition, MedlinePlus).
- Coverage: the NHS and MedlinePlus statements remain. No US CDC statement is recorded. Coverage is honest by design: the search statement lists the CDC probe result.

### 3. med-pregnancy-care-overview (reproductive-maternal-neonatal)
- Removed in R1: src-cdc-pregnancy; claim preg-c3-cdc-sections (cited only CDC).
- Remaining: src-nhs-pregnancy (preg-c1-nhs-scope, preg-c2-nhs-topics).
- Coverage: index-level only. preg-c1-nhs-scope now carries a note that the record covers the NHS pregnancy index page and that the content of individual pregnancy-care topics is not recorded. No individual antenatal schedule is stated.

### 4. med-ovarian-cancer (oncology)
- Removed in R1: src-cdc-ovarian-cancer; claim ova-c3-group (cited only CDC).
- Remaining: src-nhs-ovarian-cancer (ova-c1-late, ova-c2-check, ova-c4-epithelial, ova-c5-related); src-mp-ovarian-cancer (MedlinePlus, public domain summary).
- Coverage: NHS and MedlinePlus statements remain. No CDC statement is recorded.

### 5. med-childhood-immunisation-schedules (immunisation)
- Removed in R1: src-cdc-child-schedule; claims imm-c1-cdc-title and imm-c2-cdc-structure (cited only CDC).
- Rebuilt partly: imm-c5-nhs-overview limitation now states the CDC removal, that reuse was not verified, and cites this log.
- Remaining: src-nhs-vaccinations (imm-c3-nhs-ontime, imm-c4-nhs-dob) and src-nhs-vaccination-schedule (imm-c5-nhs-overview).
- Core content lost: the CDC US schedule is not recorded. The record states the UK NHS schedule only. No US schedule, and no per-year dose or interval statement, was read this session, so none is written.

## Summary of content removed (sources and claims)
| Record | Source removed | Claims removed | Claims kept |
| --- | --- | --- | --- |
| med-infant-safe-sleep | src-aap-infant-sleep | sids-c1, sids-c2 | sids-c3, sids-c4, sids-c5, plus ism-c6 to ism-c12 added from NHS |
| med-contraception-overview | src-cdc-contraception | contra-c3, contra-c4 | contra-c1, contra-c2, contra-c5 |
| med-pregnancy-care-overview | src-cdc-pregnancy | preg-c3 | preg-c1, preg-c2 |
| med-ovarian-cancer | src-cdc-ovarian-cancer | ova-c3 | ova-c1, ova-c2, ova-c4, ova-c5 |
| med-childhood-immunisation-schedules | src-cdc-child-schedule | imm-c1, imm-c2 | imm-c3, imm-c4, imm-c5 |

## Change-manifest note (for agent A to copy; agent A's file research/governance/CHANGE_MANIFEST.md is not edited by agent B)
"Agent B, R2 (directive item 5): five records had CDC or AAP sources removed in R1 because their reuse terms were not verified (B_REMEDIATION_R1.md, B-CDC). Records: med-infant-safe-sleep (AAP source and two claims removed; seven NHS claims ism-c6 to ism-c12 added from the NHS SIDS page, cache 556); med-contraception-overview (CDC source and two claims removed; NHS and MedlinePlus kept); med-pregnancy-care-overview (CDC source and one claim removed; index-level NHS coverage stated); med-ovarian-cancer (CDC source and one claim removed; NHS and MedlinePlus kept); med-childhood-immunisation-schedules (CDC source and two claims removed; NHS only, CDC schedule not recorded). Full log: research/batches/B_REMEDIATION_R2.md. No CDC or AAP licence is claimed. Not clinically reviewed."

## Checks
- Validator (copy of research/records, tools/validate_records.py): Records inspected: 201.
- Claim checker (check_claims.py): SUMMARY claims checked=1110 claims with hits=0.
