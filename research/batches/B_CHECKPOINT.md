# B_CHECKPOINT - continuation checkpoint (agent B)

Date (UTC): 2026-12-04 (last update after batch 14).
Branch: ccr-8ffb3a5e-1spkyk. Scope: condition records (research/records/<system>/) and traditional-medicine records (research/records/traditional/).

## Status

- External blocker CLEARED: the owner widened the allowlist. Probe 2 (research/batches/B_SOURCE_ACCESS.md): 11 of 13 candidate hosts reachable. cochranelibrary.com returns HTTP 403 from the server; doi.org redirects to a non-allowlisted host and fails at the proxy.
- Batch 0 (blocked): superseded by the batch 1 run; see the history in the diary.
- Batch 1 (cardiovascular): DONE. 4 records, 27 claims, 7 sources, all read in session. Log: research/batches/B_1.md.
- Batch 2 (respiratory): DONE. 3 records, 23 claims, 8 sources, all read in session. Log: research/batches/B_2.md.
- Batch 3 (endocrine-metabolic, diabetes): DONE. 3 records, 24 claims, 4 pages read. Log: research/batches/B_3.md.
- Batch 4 (infectious disease): DONE. 3 records, 24 claims, 5 pages read. Log: research/batches/B_4.md.
- Batch 5 (mental health): DONE. 3 records, 20 claims, 5 pages read. Log: research/batches/B_5.md.
- Batch 6 (neurological): DONE. 3 records, 27 claims, 9 pages read. Log: research/batches/B_6.md.
- Batch 7 (musculoskeletal): DONE. 3 records, 22 claims, 9 distinct pages read. Log: research/batches/B_7.md.
- Batch 8 (gastrointestinal): DONE. 3 records, 19 claims, 7 pages read. Log: research/batches/B_8.md.
- Batch 9 (renal and urological): DONE. 3 records, 18 claims, 6 pages read; 2 WHO pages NOT RETRIEVED (HTTP 404 at the URLs tried). Log: research/batches/B_9.md.
- Batch 10 (dermatology): DONE. 3 records, 18 claims, 6 pages read; 2 WHO pages NOT RETRIEVED (WHO skin diseases HTTP 404; WHO psoriasis HTTP 500 on two attempts). Log: research/batches/B_10.md.
- Batch 11 (ophthalmology and ENT): DONE. 3 records, 21 claims, 6 pages read; 2 sources NOT RETRIEVED (MedlinePlus hearing loss HTTP 404 at two URLs; WHO blindness HTTP 404, not cited). Log: research/batches/B_11.md.
- Batch 12 (oncology): DONE. 4 records, 24 claims, 7 pages read; no NOT RETRIEVED. Log: research/batches/B_12.md.
- Batch 13 (reproductive, maternal and neonatal): DONE. 3 records, 22 claims, 5 pages read; no NOT RETRIEVED; WHO maternal mortality fetched (HTTP 200), not cited. Four conflicting claims for A's review queue. Log: research/batches/B_13.md.
- Batch 14 (geriatric: dementia, falls, ageing and health): DONE. 3 records, 17 claims, 6 pages read; no NOT RETRIEVED; one MedlinePlus falls URL HTTP 404 (replaced by a working URL). Log: research/batches/B_14.md.
- Taxonomy list (cardiovascular through geriatric): COMPLETE.
- Cumulative: 44 records, 306 claims (validator: Records inspected: 44, exit 0).
- Next: Phase 5 traditional-medicine records (turmeric/curcumin, ginger, St John's wort with documented interactions, acupuncture for chronic pain, ginkgo, kava as a known-harm example). Each claim needs a mandatory tier line first in limitations, and safety segments TOXICITY:, CONTRAINDICATIONS: and INTERACTIONS: inside limitations (research/records/traditional/TIER_MAPPING.md).

## Counts (from the work, not estimated)

- Records written: 44 (cardiovascular 4, respiratory 3, endocrine-metabolic 3, infectious-disease 3, mental-health 3, neurological 3, musculoskeletal 3, gastrointestinal 3, renal-urological 3, dermatology 3, ophthalmology-ent 3, oncology 4, reproductive-maternal-neonatal 3, geriatric 3; all status draft; 0 traditional records yet).
- Claims: 306 (27 + 23 + 24 + 24 + 20 + 27 + 22 + 19 + 18 + 18 + 21 + 24 + 22 + 17). Pages read: 90 (7 + 8 + 4 + 5 + 5 + 9 + 9 + 7 + 6 + 6 + 6 + 7 + 5 + 6); NOT RETRIEVED: 6 (WHO chronic kidney disease and WHO urinary tract infections, HTTP 404; WHO skin diseases, HTTP 404; WHO psoriasis, HTTP 500 on two attempts; MedlinePlus hearing loss, HTTP 404 at two URLs; WHO blindness, HTTP 404, not cited).
- Claims with evidence `conflicting`: 7 (hypertension thresholds x2; type 1 diabetes cause and prevention wording x1; miscarriage gestational cut-off, one claim per authority x2; pre-eclampsia aspirin timing, one claim per authority x2). Batch 13 added the last four; batches 5 to 12 and 14 add none.
- Licence terms read: 0 of 90 pages (all `UNVERIFIED`).
- Validator (scratch copy outside the repo, `python3 -I tools/validate_records.py`): cumulative `Records inspected: 44`, exit 0. Structural only.
- Title and status check (python loop, all 44 records): 44 of 44 draft-prefixed, 44 of 44 status `draft`, 0 review objects.
- Open date checks: the WHO musculoskeletal page date (first date string found in text: 14 July 2022) must be confirmed; it is used in two records. The WHO preterm birth page is dated 10 May 2023 (flagged in its record).
- Values withheld by rule: WHO percentage figures (batches 8, 11, 12, 13 and 14) are not recorded (no bare percentages).

## Schema gap raised

The `evidence` enum has no value for "descriptive, not graded". Patient-information pages and fact sheets give no evidence grade. Batches 1 to 14 use `insufficient` with a limitation that says the source gave no grade. This needs a Future decision (B-10 line in .futureai/work_queue.md; MIGRATION_COORDINATION.md).

## Next action (exact)

1. Phase 5 traditional-medicine records: read the chosen source pages (NHS, MedlinePlus, WHO where it loads), then write draft records under research/records/traditional/ following TIER_MAPPING.md. Start with turmeric/curcumin, then ginger, St John's wort, acupuncture for chronic pain, ginkgo and kava.
2. Run the scratch validator and paste the verbatim output into research/batches/B_15.md (or the next batch number).
3. Diary event, commit (only own files, by name), push to ccr-8ffb3a5e-1spkyk (merge, never rebase, on a rejected push), verify with ls-remote.
4. Add a B- line with counts to .futureai/work_queue.md.
5. When the Phase 5 list and the taxonomy are both finished: the final short report to the coordinator, as the work order requires (report only at the end of the taxonomy list or on an external blocker with no independent task left).

## Attribution (re-confirmed)

The lead asked for a Sonnet 5.5 co-author trailer. This worker is Haiku 5.5 and uses the Haiku 5.5 trailer, so the label matches the model that did the work. The lead has confirmed this is the worker's call. Agent A's D-001 and UR-12 record the same mismatch for the lead.
