# B_QUEUE_AB5_1 - directive item (1): A-B.5, guideline or systematic-review source per record (pass 1, safety priority)

Scope note: a scan of research/records (sources whose issuer, URL or title names NICE, WHO, Cochrane, a guideline or a systematic review, or PubMed) found 53 records with no such source. The earlier count of 86 used a definition that is not recorded in the batch logs, so it is not reproduced here. This pass works from the 53-record list.

Method: PubMed E-utilities (esearch with guideline or systematic-review filters, then efetch abstract), read on 2026-12-04. Each new source is a PubMed record (src-pubmed-<PMID>) with its abstract cached as the claim-checker text. Each new claim states only what the abstract (or, for an empty abstract, the title) states; no dose, threshold or incidence was written that was not read in an abstract this session. Every new claim carries "Not clinically reviewed" and a GRADING line. Full texts were not read; the claims say so.

## Records extended (13), with new claim IDs
- med-carbon-monoxide-poisoning (emergency-poisoning): PMID 34867135, German S2k guideline abstract. Claims com-pm-diagnosis, com-pm-cohb-rule-out, com-pm-oxygen-prehospital (100% oxygen breathing, prehospital, as the abstract states), com-pm-cohb-monitoring.
- med-medication-safety-overview (emergency-poisoning): PMID 34822165, Cochrane review of hospital medication errors in adults. Claims msm-pm-harm, msm-pm-designs.
- med-ovarian-cancer (oncology): PMID 39841949 (ASCO 2025 neoadjuvant chemotherapy and primary cytoreductive surgery update), claims ova-pm-evaluation, ova-pm-genetic, ova-pm-pcs-nact; PMID 37597580 (ESMO 2023 guideline), title-only claim ova-pm-esmo-scope (PubMed abstract empty).
- med-pancreatic-cancer (oncology): PMID 40287191 (ESMO Express Update, metastatic, 2025), claim pan-pm-express-update; PMID 37678671 (ESMO 2023 guideline), title-only claim pan-pm-esmo-2023-scope.
- med-drug-use-and-addiction (mental-health): PMID 39532476 (Canadian 2024 OUD guideline update), claims dua-pm-update (8 of 11 recommendations updated, 3 unchanged), dua-pm-method (GRADE; Jan. 1, 2017 to Sept. 14, 2023 search window, as the abstract states).
- med-choking (emergency-injury): PMID 41122888 (AHA 2025 adult basic life support, Part 7), claim cho-pm-fbao.
- med-infant-safe-sleep (adolescent-paediatric): PMID 38684567 (umbrella review of SIDS factors, 2024), claim ism-pm-prenatal-drug (prenatal drug exposure graded highly suggestive; the abstract gives the class).
- med-breastfeeding (reproductive-maternal-neonatal): PMID 40240318 (2025 systematic review of breastfeeding and child health outcomes), claims bf-pm-review-scope (twenty-nine existing reviews, 145 primary studies), bf-pm-associations (associations only).
- med-pregnancy-care-overview (reproductive-maternal-neonatal): PMID 34839568 (BJOG 2022 antenatal care components), claims preg-pm-anc-components (28 components, 15 signal functions), preg-pm-universal-screening.
- med-advance-directives (palliative-care): PMID 40537886 (2025 meta-review of advance care planning), claims adv-pm-meta-review (fifteen of thirty-nine reviews), adv-pm-goals (fourteen of thirty-nine).
- med-hospice-care (palliative-care): PMID 39002710 (2024 home-based palliative care systematic review, nine publications), claim hos-pm-home-based; PMID 38748941 (ASCO 2024 palliative care for patients with cancer), claim hos-pm-cancer-referral (cancer patients only).
- med-angioedema (immunology-allergy): PMID 35006617 (WAO/EAACI hereditary angioedema guideline, 2021 revision), claim ang-pm-hae-scope (hereditary angioedema only; the record covers angioedema generally, so the claim is scoped).
- med-food-allergy (immunology-allergy): PMID 33710678 (EAACI prevention guideline, 2020 update), claims fa-pm-prevention, fa-pm-formula; PMID 38009299 (2024 systematic review of diagnostic tests), claim fa-pm-diagnostic-accuracy (149 studies, 24,489 patients).

## Records not extended in this pass (no on-topic review or guideline with a readable abstract found; the honest search statement stays)
- med-alcohol-poisoning: candidates were a general alcohol-liver guideline and an anaphylaxis guideline, neither on alcohol poisoning; not used.
- med-childhood-immunisation-schedules: the US schedule documents were not used (CDC and AAP reuse terms unverified, see B_REMEDIATION_R2.md). The Spanish 2026 schedule is not a UK source; not used.
- med-contraception-overview: the 2024 US contraceptive recommendations (MMWR via PubMed) were not used for the same reason (US government reuse terms not verified for this record); the progestin-only and thrombosis review covers one method, so it is not a general source.
- med-whooping-cough: Cochrane antibiotic reviews on PubMed date from 2005 and 2007; not used for a current statement.
- med-glomerulonephritis: the 2026 AsPNA infection-related guideline is specific to infection-related GN, and the rest are narrow; not used. med-nephrotic-syndrome: not searched in this pass.
- Remaining records in the 53 list not yet searched: see the next pass, research/batches/B_QUEUE_AB5_2.md when created (cystic fibrosis, Down syndrome, haemophilia, thalassaemia, CLL, mouth ulcers, gum disease, rosacea, gallstones, coeliac, gout, frozen shoulder, osteoporosis, enlarged prostate, erectile dysfunction, prostatitis, epididymitis, hyperthyroidism, iron-deficiency anaemia in adults, vascular dementia, bronchiectasis, abdominal pain, fever in adults, tension headaches, fainting, age-related macular degeneration, detached retina, infertility, bowel cancer screening, cervical screening, NHS health check, hives, infant-safe-sleep second pass, advance-directives second pass, and others).

## Checks (after this pass)
- Validator (copy of research/records, tools/validate_records.py): Records inspected: 201 (no errors).
- Claim checker (check_claims.py): SUMMARY claims checked=1138 claims with hits=0 (three number-form mismatches were fixed by using the abstract's word form: Thirty-nine, Fourteen, Twenty-nine).
- Fidelity (check_fidelity.py 0.6): new claims are not among the below-0.6 coverage statements.
