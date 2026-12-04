# B_QUEUE_Q19 - directive item (4): Q19 records (harmful practices, preventive screening, rehabilitation, geriatric, nutrition) and taxonomy gaps

## New records (9)
- harmful-practices: med-child-abuse (MedlinePlus, cache 613; 2025 systematic review and meta-analysis of risk factors, PMID 39961167); med-intimate-partner-violence (MedlinePlus, cache 622; 2024 systematic review and meta-analysis, PMID 36825800).
- preventive-screening: med-abdominal-aortic-aneurysm (NHS, cache 608; SVS 2018 practice guideline, PMID 29268916); med-prostate-cancer-screening (MedlinePlus prostate cancer page, cache 28; AUA/SUO 2023 guideline Part I, PMID 37096582). Folder now 5.
- rehabilitation: med-spinal-cord-injury (MedlinePlus, cache 617; single source); med-broken-hip (NHS, cache 609; 2021 physical therapy clinical practice guideline for hip fracture, PMID 33522384). Folder now 5.
- geriatric: med-dementia-with-lewy-bodies (NHS, cache 620; DLB Consortium third report, PMID 16237129, 2005); med-frontotemporal-dementia (NHS, cache 402; 2025 incidence and prevalence review, PMID 40920400). Folder now 6.
- nutrition: med-dehydration (NHS cache 621, MedlinePlus cache 623, 2021 systematic review of dehydration in older people, PMID 33636649). Folder now 5.

Every claim carries "Not clinically reviewed", a GRADING line and the licence of its source. PubMed claims are abstract-only. Patient-information claims are paraphrased from the text read. Each record's search statement records the PubMed query and its result count; NICE and WHO probes were not run for these records, and the statement says so.

## Method note
- The new-record PubMed results were read as abstracts (abs6.out). Scope claims were written only where the abstract states the topic; the DLB and FTD claims are scope or epidemiology only.
- A date mismatch found by the claim checker (FTD: "October 2024" against "October 22, 2024") was corrected to the abstract's wording.

## Taxonomy gaps after Q19
- harmful-practices: 3 records (female-genital-mutilation, child-abuse, intimate-partner-violence). The cache holds no other harmful-practice page (forced marriage, honour-based violence, human trafficking and elder abuse were probed in the cached URL list and not found). Reaching 5 needs new allowed-host pages for two more topics. This gap is recorded, not closed.
- All other folders have 5 or more records.

## Not done in this item
- No new record was written for nutrition beyond dehydration; the plan's second nutrition candidate had no cached page.
- The breast-screening NHS page (cache 372) returned HTTP 404 and was not used.
- The NHS prostate cancer page (cache 94) returned navigation text only and was not used; the MedlinePlus page was used instead.

## Checks
- Validator (copy of research/records, tools/validate_records.py): Records inspected: 210 (no errors).
- Claim checker (check_claims.py): SUMMARY claims checked=1278 claims with hits=0.
- Fidelity (check_fidelity.py 0.6): no new claim below 0.6 (count unchanged at 93, which are the coverage statements).
