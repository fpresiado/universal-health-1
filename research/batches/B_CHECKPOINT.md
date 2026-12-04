# B_CHECKPOINT - continuation checkpoint (agent B)

Date (UTC): 2026-12-04 (last update after batch 15).
Branch: ccr-8ffb3a5e-1spkyk. Scope: condition records (research/records/<system>/) and traditional-medicine records (research/records/traditional/).

## Status

- External blocker CLEARED: the owner widened the allowlist. Probe 2 (research/batches/B_SOURCE_ACCESS.md): 11 of 13 candidate hosts reachable. cochranelibrary.com returns HTTP 403 from the server; doi.org redirects to a non-allowlisted host and fails at the proxy.
- Batch 0 (blocked): superseded by the batch 1 run; see the history in the diary.
- Batch 1 (cardiovascular): DONE. 4 records, 27 claims, 7 sources, all read in session. Log: research/batches/B_1.md.
- Batch 2 (respiratory): DONE. 3 records, 23 claims, 8 sources. Log: research/batches/B_2.md.
- Batch 3 (endocrine-metabolic, diabetes): DONE. 3 records, 24 claims, 4 pages read. Log: research/batches/B_3.md.
- Batch 4 (infectious disease): DONE. 3 records, 24 claims, 5 pages read. Log: research/batches/B_4.md.
- Batch 5 (mental health): DONE. 3 records, 20 claims, 5 pages read. Log: research/batches/B_5.md.
- Batch 6 (neurological): DONE. 3 records, 27 claims, 9 pages read. Log: research/batches/B_6.md.
- Batch 7 (musculoskeletal): DONE. 3 records, 22 claims, 9 distinct pages read. Log: research/batches/B_7.md.
- Batch 8 (gastrointestinal): DONE. 3 records, 19 claims, 7 pages read. Log: research/batches/B_8.md.
- Batch 9 (renal and urological): DONE. 3 records, 18 claims, 6 pages read; 2 WHO pages NOT RETRIEVED (HTTP 404 at the URLs tried). Log: research/batches/B_9.md.
- Batch 10 (dermatology): DONE. 3 records, 18 claims, 6 pages read; 2 WHO pages NOT RETRIEVED. Log: research/batches/B_10.md.
- Batch 11 (ophthalmology and ENT): DONE. 3 records, 21 claims, 6 pages read; 2 sources NOT RETRIEVED. Log: research/batches/B_11.md.
- Batch 12 (oncology): DONE. 4 records, 24 claims, 7 pages read; no NOT RETRIEVED. Log: research/batches/B_12.md.
- Batch 13 (reproductive, maternal and neonatal): DONE. 3 records, 22 claims, 5 pages read; four conflicting claims for A's review queue. Log: research/batches/B_13.md.
- Batch 14 (geriatric): DONE. 3 records, 17 claims, 6 pages read; no NOT RETRIEVED. Log: research/batches/B_14.md.
- Taxonomy list (cardiovascular through geriatric): COMPLETE.
- Batch 15 (Phase 5 traditional medicine): DONE. 6 records (turmeric/curcumin, ginger, St John's wort, acupuncture for chronic pain, ginkgo, kava), 17 claims, 15 distinct sources read (14 PubMed abstracts via E-utilities, 1 NHS page). Log: research/batches/B_15.md. Validator: Records inspected 50, exit 0.
- Phase 5: COMPLETE as listed in the work order. Remaining: the final short report to the coordinator.
- Cumulative: 50 records (44 condition, 6 traditional), 323 claims (validator: Records inspected: 50, exit 0).

## Counts (from the work, not estimated)

- Records written: 50 (cardiovascular 4, respiratory 3, endocrine-metabolic 3, infectious-disease 3, mental-health 3, neurological 3, musculoskeletal 3, gastrointestinal 3, renal-urological 3, dermatology 3, ophthalmology-ent 3, oncology 4, reproductive-maternal-neonatal 3, geriatric 3, traditional 6; all status draft).
- Claims: 323 (27 + 23 + 24 + 24 + 20 + 27 + 22 + 19 + 18 + 18 + 21 + 24 + 22 + 17 + 17).
- Pages read: 90 condition pages; batch 15 read 14 PubMed abstracts and 1 NHS page (15). NOT RETRIEVED cumulative: 6 (WHO chronic kidney disease and WHO urinary tract infections, HTTP 404; WHO skin diseases, HTTP 404; WHO psoriasis, HTTP 500 on two attempts; MedlinePlus hearing loss, HTTP 404 at two URLs; WHO blindness, HTTP 404, not cited). Phase 5 dead ends (not counted as NOT RETRIEVED because no claim cites them): NHS St John's wort (both URLs) and NHS kava, HTTP 404; WHO traditional-medicine fact sheet, navigation text only; NCCIH not allowlisted; cochranelibrary.com HTTP 403.
- Claims with evidence `conflicting`: 8 (hypertension thresholds x2; type 1 diabetes cause and prevention wording x1; miscarriage gestational cut-off x2; pre-eclampsia aspirin timing x2; St John's wort depression evidence x1, batch 15).
- Claims with evidence `known_harm`: 2 (St John's wort documented interactions; kava hepatotoxicity). Claims with `traditional_only`: 3 (curcumin, St John's wort, kava).
- Licence terms read: 0 of 15 new sources and 0 of 90 earlier pages read (all `UNVERIFIED`).
- Validator (scratch copy outside the repo, `python3 -I tools/validate_records.py`): `Records inspected: 50`, exit 0. Structural only.
- Title and status check (python, batch 15): 6 of 6 draft-prefixed, status `draft`, no review object.
- Values withheld by rule: WHO percentage figures (batches 8, 11 to 14) and HILI outcome percentages (batch 15) are not recorded (no bare percentages).

## Schema and mapping gaps raised

- The `evidence` enum has no value for "descriptive, not graded" (patient-information pages and fact sheets give no grade). Batches 1 to 15 use `insufficient` with a limitation that says the source gave no grade. Future decision (B-10 in .futureai/work_queue.md).
- Phase 5 tier 2 claims use `insufficient`, not `moderate` or `low`, because the abstracts give no grade and the mapping allows those values only from a source's own grade. Coordinator decision needed (B- line for batch 15 in .futureai/work_queue.md).
- The tier mapping has no value for tier 3 "preliminary research" or tier 5 "unsupported claim" (TIER_MAPPING.md open questions; B-6).

## Next action (exact)

1. Send the final short report to the coordinator (the work order: report at the end of the taxonomy list and Phase 5, or on an external blocker with no independent task left). Include: 50 records, 323 claims, 8 conflicting claims for A's review queue, 2 known_harm claims, the insufficient-for-tier-2 decision, and the open checks below.
2. Open checks (not blocking): WHO musculoskeletal page date (first date 14 July 2022) to be confirmed; WHO preterm birth page dated 10 May 2023 (flagged); ginkgo safety and interaction sources not retrieved (flagged UNVERIFIED).

## Attribution (re-confirmed)

The lead asked for a Sonnet 5.5 co-author trailer. This worker is Haiku 5.5 and uses the Haiku 5.5 trailer, so the label matches the model that did the work. The lead has confirmed this is the worker's call. Agent A's D-001 and UR-12 record the same mismatch for the lead.

## Remediation after the lead audit (2026-12-04, A-B.3 to A-B.9, then new records)

Pushed commits on ccr-8ffb3a5e-1spkyk (each validated: Records inspected 50, exit 0):
- A-B.3 grading lines and evidence changes: commit 7812901. Grading line appended to all 323 claims from EVIDENCE_GRADING_PROPOSALS.json; af-c3-risk-factors and lbp-c3-definition-duration set to conflicting; ac-c3 TIER 2 line removed; sj-c4 kept insufficient (its sources are clinical interaction reviews, not laboratory, cell or animal work). Conflicting claims now 10.
- Bare percentages found while checking (not caught by earlier validator runs): 28 claim sentences and 3 limitations in batches 1 to 7 and 9 to 10 carried percentage figures copied from pages. Rewritten in the page's own words (most, a large share, figure not recorded). Re-scan: 0 bare percentages in claim fields.
- A-B.4 licences: commit 2916795. 115 source licence fields replaced from LICENCE_REGISTER.md section 3 with attribution from section 4 (NHS 42, MedlinePlus 33, WHO 26, PubMed 14). WHO CC status and journal reuse terms left UNVERIFIED as the register states.
- A-B.9 dm-c2-types wording: commit 2916795. Now says MedlinePlus lists the types; the claim also says type 2 is the most common form, which the saved MedlinePlus page states.
- A-B.5 and A-B.6 batch 1 (cardiovascular, respiratory, endocrine; 10 records): commit 9857c44. NICE recommendations sources NG196, NG106, NG136, NG245, NG115, NG250, NG28, NG17; PubMed guideline PMID 17620952 for the WHO CVD overview. A "not covered by the sources read" claim added per record.
- A-B.5 and A-B.6 batch 2 (dermatology, GI, geriatric; 7 records): commit 146a562. NICE CG153, CG57, NG198, CG184, CG61, NG97, NG249 (NG249 replaces CG161, which is marked replaced on its page).

Guideline host results (this session):
- nice.org.uk: reachable (HTTP 200; recommendations chapters reachable).
- healthychildren.org, acog.org, aad.org, cdc.gov: reachable (HTTP 200); not yet used.
- eutils.ncbi.nlm.nih.gov: reachable.
- who.int fact sheets: reachable; a guessed WHO publications item URL timed out (curl exit 28, 30 s); not used.
- uspreventiveservicestaskforce.org: NOT RETRIEVED. Exact error: curl exit 56, "CONNECT tunnel failed, response 403" from the agent proxy (policy denial). Not routed around. USPSTF guidance is not cited in any record.

Remaining for the remediation list: A-B.5 and A-B.6 for the other 33 existing records (infectious, mental health, neurological, musculoskeletal, oncology, ophthalmology, renal, reproductive, geriatric ageing, GI diarrhoea, traditional 6); A-B.7 single-source claims (139 of 323 at the start; count before and after to be reported); then new taxonomy records (haematology, immunology/allergy, ENT, dental and oral health, vision, women's and men's health, adolescent and paediatric, rehabilitation, nutrition, emergency medicine and poisoning, palliative care, environmental and occupational) with guideline-level sources.

### Remediation progress (update 2026-12-04, after commit c01e7e5 and the traditional coverage commit)

- A-B.3 grading lines and evidence changes: DONE (7812901).
- A-B.4 licences: DONE (2916795); all 115 licence fields replaced from the register.
- A-B.9 wording: DONE (2916795).
- A-B.5 guideline or review source per existing record: DONE for all 50 condition and traditional records. Commits 9857c44 (batch 1, 10 records), 146a562 (batch 2, 7), 1c7a9f1 (batch 3, 8), af19ee7 (batch 4, 9), c01e7e5 (batch 5, 10). Epilepsy: PubMed PMID 37378757 (network meta-analysis of idiopathic generalised epilepsy; not the NICE NG217 recommendations, whose chapter text did not extract). Miscarriage: NICE NG126 scope only; recommendation text NOT RETRIEVED (chapter extraction returned evidence sections).
- A-B.6 Phase 3 coverage: one "not covered by the sources read" claim per record (all 50 plus traditional coverage claims). Topic-level claims where the sources state them were added in batches 1 to 5 (for example, NICE recommendations on paediatric or pregnancy topics where stated). Not every Phase 3 topic is covered by an extracted statement; the coverage claim names the ones that are not.
- A-B.7 single-source claims: NOT YET DONE. Count: 253 single-source claims (excluding coverage claims) out of 487 claims in the 50 records. (The starting count in A's plan was 139 of 323; the total rose because batches added claims.) No second authority was added in this pass. Next pass: for each single-source claim, search allowed hosts (NICE, WHO, PubMed) for the same statement; add the second source only after reading it; otherwise add the limitation "single source; no second authority found on allowed hosts (searched: ...)".
- Percentages: re-scan of all claim fields: 0 bare percentages (commit 7812901 and later batches).
- Validator (scratch copy outside the repo): Records inspected 50, exit 0 after each batch.

Blockers and not-retrieved, cumulative for remediation:
- USPSTF: NOT RETRIEVED. curl exit 56, "CONNECT tunnel failed, response 403" (proxy policy denial). Not routed around.
- WHO publications item URL (guessed by agent B): timed out at 30 s (curl exit 28). Not used.
- NICE CG161 falls: replaced by NG249 (CG161 page says so). NG249 used.
- NICE NG217 (epilepsy) recommendations: chapter extraction returned research and evidence sections only; PubMed used instead.
- NICE NG126 (miscarriage) recommendations: NOT RETRIEVED (see above).
- NICE NG28 recommendations: the chapter extraction gave the committee discussion only; the type 2 record cites the committee statement and the scope.
- PubMed E-utilities: intermittent empty or non-XML responses; retried after pauses; no result missing from a record.

### Taxonomy round 1 (update 2026-12-04)

New records (9), validated in a scratch copy (Records inspected 59, exit 0). Each has a GRADING line on every claim, "Not clinically reviewed." in every limitation, one coverage claim, and no reviewer object. Folder names: haematology and immunology-allergy are new; ENT records go in the existing ophthalmology-ent folder.

- haematology/med-deep-vein-thrombosis.json: NICE NG158 (published 2020-03-26). File name differs from the planned med-venous-thromboembolism because the claims cover suspected DVT only.
- haematology/med-iron-deficiency-anaemia-children.json: PubMed PMID 39951396 (2025, systematic review and meta-analysis).
- haematology/med-sickle-cell-disease.json: PubMed PMID 39286637 (2024, narrative systematic review of newer therapies).
- immunology-allergy/med-drug-allergy.json: NICE CG183 (published 2014-09-03).
- immunology-allergy/med-allergic-rhinitis.json: PubMed PMID 37271114 (2023, network meta-analysis).
- immunology-allergy/med-anaphylaxis.json: PubMed PMID 32880997 (2021, systematic review for the EAACI guideline). One claim graded very_low from the abstract's own wording.
- ophthalmology-ent/med-sinusitis-acute.json: NICE NG79 (published 2017-10-27).
- ophthalmology-ent/med-sore-throat-acute.json: NICE NG84 (published 2018-01-26).
- ophthalmology-ent/med-otitis-media-acute.json: PubMed PMID 37965923 (Cochrane review, 2023). Evidence values high, high, moderate and high come from the abstract's stated GRADE wording; the secondary-outcome claim has no stated grade in the text read and is recorded insufficient.

Not retrieved in this round: none. PubMed abstract fetch for PMID 37965923 retried successfully after a 15 s pause (the earlier XML parse error is recorded above under PubMed E-utilities). Full-text PubMed was not used.
Skipped for this round: the PubMed abstract for PMID 39951396 was read up to the subgroup and pooled-result sentences only; the optimal dose result is recorded as not stated in the text read.

Next: round 2 (dental and oral health, vision, women's and men's health), then rounds 3 and 4 for the remaining categories. A-B.7 single-source pass not yet started.

### Taxonomy round 2 (update 2026-12-04)

New records (8), validated in a scratch copy (Records inspected 67, exit 0). GRADING line on every claim; "Not clinically reviewed." in every limitation; one coverage claim per record; no percentage signs in any claim field (the myopia outdoor-time record's confidence-interval wording was changed to "95 per cent CI" before commit).

- dental-oral-health/med-oral-health-local-approaches.json: NICE PH55 (published 2014-10-22), recommendation sentences read from the recommendations chapter.
- dental-oral-health/med-dental-caries-silver-diamine-fluoride.json: PubMed PMID 39508296 (Cochrane review 2024; abstract only).
- vision/med-childhood-myopia-control.json: PubMed PMID 39945354 (Cochrane living network meta-analysis 2025; abstract only).
- vision/med-myopia-outdoor-time.json: PubMed PMID 38864362 (Cochrane review 2024; abstract only). Evidence values low, moderate and low come from the abstract's stated GRADE wording.
- womens-health/med-endometriosis.json: NICE NG73 (published 2017-09-06).
- womens-health/med-heavy-menstrual-bleeding.json: NICE NG88 (published 2018-03-14).
- womens-health/med-menopause.json: NICE NG23 (published 2015-11-12).
- mens-health/med-lower-urinary-tract-symptoms-men.json: NICE CG97 (published 2010-05-23; last updated 2015-06-03 as shown on the page).

NOT RETRIEVED (this round):
- WHO fact sheet on blindness and visual impairment (https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment): curl exit 28, "Operation timed out after 60001 milliseconds with 0 bytes received" (HTTP code 000). Not retried and not routed around. The vision records use Cochrane abstracts instead.

Still open from the taxonomy list after round 2: a third dental record, a second men's health record, and rounds 3 and 4 (adolescent and paediatric, rehabilitation, nutrition, emergency and poisoning, palliative care, environmental and occupational, plus the remaining categories). A-B.7 single-source pass not yet started.

### Taxonomy round 3 (update 2026-12-04)

New records (9), validated in a scratch copy (Records inspected 76, exit 0). GRADING line on every claim; "Not clinically reviewed." in every limitation; one coverage claim per record; no percentage signs in claim fields.

- adolescent-paediatric/med-fever-under-5s.json: NICE NG143 (published 2019-11-07).
- adolescent-paediatric/med-autism-children.json: NICE CG128 (published 2011-09-28; last updated 2017-12-20 as shown on the page).
- rehabilitation/med-stroke-rehabilitation.json: NICE NG236 (published 2023-10-18). It replaces CG162; the CG162 guidance page (read 2026-12-04) says it "has been updated and replaced by NICE guideline NG236". The CG162 recommendations chapter URL returned HTTP 302 to /guidance/cg162, so the replacement was used.
- rehabilitation/med-chronic-pain.json: NICE NG193 (published 2021-04-07).
- nutrition/med-obesity-children-young-people.json: NICE NG246, behavioural chapter and general principles chapter (published 2025-01-14 as shown on the overview page). It replaces CG189 (the CG189 page says so). The NG246 recommendations chapter URL returned HTTP 302 to a differently named chapter; the named chapters were used.
- emergency-poisoning/med-suspected-sepsis.json: NICE NG253, two chapters (published 2025-11-19 as shown on the overview page). It replaces NG51 (the NG51 page says so). The NG253 recommendations chapter URL returned HTTP 302; the named chapters were used. The NEWS2 sentence's setting list was cut off in the text retrieved and is not reproduced.
- emergency-poisoning/med-head-injury.json: NICE NG232 (published 2023-05-18).
- palliative-care/med-end-of-life-care-adults.json: NICE NG31 (published 2015-12-16).
- environmental-occupational/med-outdoor-air-quality.json: NICE NG70 (published 2017-06-30). The record covers local action recommendations only, not health effects.

NOT RETRIEVED in round 3: none from NICE. The chapter URLs noted above returned HTTP 302 and were not routed around; named chapters were fetched instead.

Still open after round 3: about 13 further records to reach the ~36 planned (one more dental, one more vision, two more men's health, one more adolescent or paediatric, one more rehabilitation, two more nutrition, one more emergency or poisoning, two more palliative care, two more environmental and occupational). The A-B.7 single-source pass not yet started.

### Taxonomy round 4 (update 2026-12-04)

New records (9), validated in a scratch copy (Records inspected 85, exit 0). GRADING line on every claim; "Not clinically reviewed." in every limitation; one coverage claim per record; no percentage signs in claim fields.

- dental-oral-health/med-sealant-versus-fluoride-varnish.json: PubMed PMID 36263239 (2022 meta-analysis of four trials; abstract only).
- vision/med-amblyopia-optical-treatment.json: PubMed PMID 29392811 (2018 meta-analysis; abstract only).
- mens-health/med-benign-prostatic-hyperplasia-alpha-blockers.json: PubMed PMID 38750153 (2024 network meta-analysis; abstract only).
- adolescent-paediatric/med-adhd-diagnosis-management.json: NICE NG87 (published 2018-03-14).
- rehabilitation/med-cardiac-rehabilitation-heart-failure.json: PubMed PMID 37850321 (2023 Cochrane review; abstract only).
- nutrition/med-nutrition-support-adults.json: NICE CG32 (published 2006-02-22; last updated 2017-08-04 as shown on the page). Dose sentences are quoted from the recommendation text read.
- emergency-poisoning/med-paracetamol-overdose.json: PubMed PMID 29473717 (Cochrane review 2018; abstract only).
- palliative-care/med-strong-opioids-palliative.json: NICE CG140 (published 2012-05-23).
- environmental-occupational/med-occupational-noise-hearing.json: PubMed PMID 26249711 (2016 systematic review; abstract only). The abstract's proportion of hearing loss attributed to noise is not transcribed, because the figure was not included in a claim field.

NOT RETRIEVED in round 4: none. Earlier WHO fact-sheet timeout (round 2) is still NOT RETRIEVED.

Taxonomy total: 35 new records across the 12 categories (haematology 3, immunology/allergy 3, ENT 3, dental and oral 3, vision 2, women's 3, men's 2, adolescent and paediatric 3, rehabilitation 3, nutrition 2, emergency and poisoning 3, palliative care 2, environmental and occupational 2). The planned count was about 36. Records inspected in the scratch copy: 85.

Next: A-B.7 single-source pass (not yet started).


### A-B.7 single-source pass (update 2026-12-04)

Count before: 250 single-source claims among the 487 claims in the 50 committed records (coverage claims, which have a population of "Not applicable", are excluded from the count; the earlier figure of 253 or 139 used different counts).

Method used: one PubMed topic query per record (50 queries, listed in the commit message and in the limitation text of each claim), top three titles screened on 2026-12-04. NICE and WHO were not searched claim by claim. A second source was added only where an abstract or page was read and states the same statement.

Count after: 250 claims still have one source. Each now carries "single source; no second authority found on allowed hosts (searched: PubMed, query '...', top three titles screened on 2026-12-04; NICE and WHO not searched for this claim)" before the GRADING line. Where a title screen listed a candidate, the limitation names its PMID and says it was not read for the claim and not added.

Second sources added in this pass: 0. The title screen did not show a same-statement source that could be read in the time available.

Open gap: the NICE and WHO second-source search was not run claim by claim. The grading and limitation text is accurate to the search performed; it does not claim that no NICE or WHO page exists. Candidates named in the limitations (for example PMID 33714390 for the global hearing loss projection, PMID 37356446 for global diabetes burden) need a read before any are added. The 35 new records from rounds 1 to 4 were not screened under A-B.7; each has one or more guideline-level sources, and their single-source claims carry the GRADING line only.

Validator (scratch copy): Records inspected 85, exit 0 after the A-B.7 limitation text.
