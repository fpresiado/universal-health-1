# B_QUEUE_AB6 - directive item (2): A-B.6, Phase 3 fields checked in each of the 48 flagged records

Phase 3 fields (from the lead audit, research/audit/LEAD_AUDIT_2026-12-04.md, item 5, and B_REMEDIATION_R1.md): pregnancy, breastfeeding, paediatric notes, geriatric notes, contraindications, drug interactions, prognosis, global variation.

## Method
1. For each of the 48 flagged records (keyword scan of cited cached pages), claim TEXT (not limitation boilerplate) was checked for each field. A field counted as covered when a claim text addressed it; a field counted as "not covered" when a claim text said so; otherwise it was a gap.
2. For each gap, the cited cached pages were searched for a sentence that states the field for this condition (strict field regex per field). Most candidates were rejected: "contraindicated" inside a treatment-sequence recommendation, a heading such as "older adults", or a general statement about the disease. They are not Phase 3 statements.
3. Eleven sentence-backed Phase 3 claims were added where the cited page states the field usefully (listed below). Each cites a source the record already has, paraphrases the sentence read, and carries its GRADING line.
4. For the remaining gaps, one consolidated coverage claim (id p3-not-covered-a6) was added to 46 records, stating the fields not covered by the sources read. It lists the sources checked and says the record does not assert those topics. This is the "not covered by the sources read" wording the directive asks for.

## Sentence-backed Phase 3 claims added (11)
- med-low-back-pain: lbp-p3-geriatric (WHO fact sheet: prevalence and disability greatest among older people aged 80 to 85 years); lbp-p3-contraindication (NICE NG59: weak opioids only if an NSAID is contraindicated, not tolerated or ineffective).
- med-generalised-anxiety-disorder: gad-p3-interaction (NICE CG113: ask about cocaine use when prescribing SSRIs, for drug-drug interactions).
- med-tuberculosis: tb-p3-interaction (NICE NG33: awareness of drug interactions, including effects on contraception efficacy).
- med-glaucoma: gla-p3-interaction (NICE NG81: check comorbidities and potential drug interactions before pharmacological treatment).
- med-pre-eclampsia: pe-p3-breastfeeding (NICE NG133: postnatal antihypertensive treatment, including during breastfeeding); pe-p3-pregnancy-contraindication (NICE NG133: nifedipine brands specifically contraindicated during pregnancy at June 2019 publication).
- med-copd: copd-p3-geriatric (NICE NG115: think about alternative diagnoses in older people with FEV1/FVC below 0.7 and no typical symptoms).
- med-parkinsons-disease: pd-p3-contraindication (NICE NG71: MHRA guidance on ergot-derived dopamine agonists); pd-p3-interaction (NICE NG71: fludrocortisone safety profile and potential interactions when considered in place of midodrine).
- med-diabetes-type-1: dt1-p3-contraindication (NICE NG17: PDE5 inhibitor for isolated erectile dysfunction unless contraindicated).

## Candidate sentences rejected (examples)
- Heart failure and psoriasis: "contraindicated" in a recommendation sequence, not a contraindication note.
- Dementia (NICE NG97): "If MRI is unavailable or contraindicated, use CT" is an imaging instruction, not a drug contraindication.
- Hypertension and COPD: general headings or truncated sentences (for example COPD theophylline interaction sentence cut off in the cached page; not used).
- St John's wort (pregnancy): PubMed 31742659 sentence concerns PXR activation, not pregnancy. NHS herbal medicines sentence "you're pregnant or breastfeeding" is a fragment, so the breastfeeding gap stays as not covered.

## Records with no remaining gap after sentence-backed claims
- med-parkinsons-disease (all gaps now covered by its two sentence-backed claims pd-p3-contraindication and pd-p3-interaction; no coverage claim needed).
- med-ginkgo-biloba (all fields already covered or declared not covered).
- Remaining 46 records: p3-not-covered-a6 lists their gaps.

## Checks
- Validator (copy of research/records, tools/validate_records.py): Records inspected: 201 (no errors).
- Claim checker (check_claims.py): SUMMARY claims checked=1237 claims with hits=0.
- Fidelity (check_fidelity.py 0.6): 45 coverage statements below 0.6 (by design: the words are not in the source). The 11 sentence-backed claims are not below 0.6.
