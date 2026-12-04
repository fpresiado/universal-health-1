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
