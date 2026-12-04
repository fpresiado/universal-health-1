# B_REMEDIATION_R1 - work-queue items from the integration pass (e01d7c4)

Source of items: .futureai/work_queue.md (B-NG126, B-UNV, B-LIC, B-ST, B-X01, B-CDC). Validator and claim checker outputs at the end.

## B-LIC (WHO licence wording)
- Changed "prior written authorisation" to "explicit, prior authorization" (the wording on the WHO copyright notice, per LICENCE_REGISTER section 6) in 73 record files (76 occurrences). The IGO status remains "UNVERIFIED" as the register requires. The helper lib2 is updated for later batches.

## B-CDC (CDC and AAP licence entries)
- Probed for a reuse term: https://www.cdc.gov/other/policies.html (HTTP 200, no reuse statement); https://www.cdc.gov/other/disclaimer.html (HTTP 200, no reuse statement); https://www.cdc.gov/other/copyright/index.html (HTTP 404); https://www.cdc.gov/other/copyright.html (HTTP 404, earlier).
- AAP: https://www.healthychildren.org/English/Pages/default.aspx (HTTP 200) links to https://www.aap.org/en/pages/terms-of-use/, which returned curl exit 56, "CONNECT tunnel failed, response 403" (aap.org not reachable through the proxy). https://www.healthychildren.org/English/Pages/Terms-and-Conditions.aspx and Terms-of-Use.aspx returned HTTP 404.
- Result: no reuse term verified. The CDC and AAP source entries were removed, with the claims that cited them ONLY:
  - med-infant-safe-sleep: src-aap-infant-sleep removed; claims sids-c1-cause and sids-c2-environment removed (3 claims left, NHS only).
  - med-contraception-overview: src-cdc-contraception removed; claims contra-c3-cdc-factors and contra-c4-cdc-voluntary removed (3 claims left).
  - med-pregnancy-care-overview: src-cdc-pregnancy removed; claim preg-c3-cdc-sections removed (2 claims left).
  - med-ovarian-cancer: src-cdc-ovarian-cancer removed; claim ova-c3-group removed (4 claims left).
  - med-childhood-immunisation-schedules: src-cdc-child-schedule removed; claims imm-c1-cdc-title and imm-c2-cdc-structure removed (3 claims left, NHS only).
- Consequence: those five records now rely on NHS or MedlinePlus statements only. No CDC or AAP licence entry remains in these records.

## B-X01 (bowel screening age, both authorities)
- med-bowel-cancer (oncology): claim bo-c5-screening-and-diagnosis split by jurisdiction into bo-c5a-us-screening-age (US, MedlinePlus: most experts recommend starting at 45 and continuing until at least 75), bo-c5b-us-tests, bo-c5c-us-diagnosis (US), bo-c5d-uk-colonoscopy (UK, NHS); new bo-c8-uk-screening-age (UK NHS programme: 50 to 74 every 2 years). Source src-nhs-bowel-cancer-screening added (https://www.nhs.uk/conditions/bowel-cancer-screening/, read 2026-12-04, cache 373). Both ages are recorded side by side and not reconciled (CRQ-080).
- med-bowel-cancer-screening (preventive-screening): source src-medlineplus-colorectal-cancer added (cache 8); new claim bcs-c3-us-age (US, 45 to at least 75); bcs-c2-age relabelled "UK (NHS England) national screening programme".

## B-ST (sore throat, NICE NG84 section 1.3)
- med-sore-throat-acute claim st-c4-coverage reworded: NICE NG84 chapter page (read 2026-12-04, HTTP 200) lists section 1.3 "Choice of antibiotic"; the section is not transcribed in this record. The fidelity checker scores this coverage statement below 0.6 (0.25); like the other coverage statements, its words are not in the source by design.

## B-NG126 (miscarriage, NICE NG126)
- NICE chapter "Management of miscarriage" (https://www.nice.org.uk/guidance/ng126/chapter/management-of-miscarriage, HTTP 200, read 2026-12-04; page: "Published 17 April 2019, Last updated 17 June 2026") has section headings: threatened miscarriage, expectant management (1.10), medical management (1.11), surgical management (1.12).
- med-miscarriage: claim mc-g1-scope-ng126 now states those headings; claim mis-g-not-covered-phase3 now lists the recommendation wording for those sections as not covered (headings only) and drug doses and regimens as not covered (see the clinical review queue). No dose is written into the record body.

## B-UNV (12 UNVERIFIED claims, CRQ-065 to CRQ-076)
- The UNVERIFIED markers were inline notes on the toxicity, contraindication and interaction sub-fields of 14 traditional-medicine claims (15 sentences): acupuncture 3 (ac-c1, ac-c2 and ac-c3 sub-fields), curcumin 4, ginger 3, ginkgo 3, St John's wort 2 (files under records/traditional).
- No source was read for those sub-fields, so none was added. Each "UNVERIFIED (...)" note is replaced by: "<FIELD>: not recorded in this record; no source for it was read (batch log B-UNV)." The main claim statements are unchanged. The remaining safety sub-field gap is a clinical review item.
- Count note: 14 claims carry the markers, against the 12 items named in CRQ-065 to CRQ-076; the two extra claims share the same inline wording and are included here.

## Validation (after all R1 edits)
- Validator (scratch copy with all records): "Records inspected: 201", exit 0.
- Claim checker: "SUMMARY claims checked=1103 claims with hits=0" (one earlier hit on CRQ numbers in mis-g was reworded to "see the clinical review queue").
- Fidelity: "SUMMARY claims scored=1103 below 0.6=48"; the sore-throat coverage claim is among the coverage statements below 0.6 by design.

## Not yet done in R1
- A-B.5 (guideline or systematic-review source per record), A-B.6 (Phase 3 fields), A-B.7 (single-source claims: 839 at e01d7c4). Those are the next items.

## Progress after R1 (same session)
- Second authority added: med-cervical-cancer claim cc-c3-hpv now cites MedlinePlus cervical cancer page (https://medlineplus.gov/cervicalcancer.html, cache 631), which states the HPV cause; the WHO source stays.
- A-B.5 (records lacking a guideline or systematic-review source, broad test: NICE, PubMed, Cochrane or guideline URL): 86 of 201 records lack one (list in the work queue reply). Not done: each needs a NICE or SR source with a claim the page supports.
- A-B.6 (Phase 3 coverage claims): a keyword check of the cited cached pages flags 48 records where a listed "not covered" field (pregnancy, breastfeeding, paediatric, geriatric, contraindications, interactions, prognosis, global) appears in cited text. Each needs a manual check: either a claim that the page states, or the field stays listed as not covered. Not done.
- A-B.7 (single-source claims): 866 of 1,103 claims still have one source. Cross-check against sources already cited in the same record found no new match at a strict threshold; a few candidates were rejected because the second page states only part of the claim (for example emergency-poisoning CO, medication-safety, head-injury, suspected-sepsis, lung-cancer, bipolar records). Priority folders not yet done: adolescent-paediatric, reproductive-maternal-neonatal, emergency-poisoning, emergency-injury, oncology, mental-health.
- Q19 records (child abuse, intimate partner violence, AAA, spinal cord injury, broken hip, dementia subtype, dehydration) were planned but NOT written: the work queue came first.
