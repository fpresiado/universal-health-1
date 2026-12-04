# B_CHECKPOINT - continuation checkpoint (agent B)

Date (UTC): 2026-12-04 (last update after batch 12).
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
- Batch 11 (ophthalmology and ENT: cataract, glaucoma, hearing loss): DONE. 3 records, 21 claims, 6 pages read; 2 sources NOT RETRIEVED (MedlinePlus hearing loss HTTP 404 at two URLs; WHO blindness HTTP 404, not cited). Log: research/batches/B_11.md.
- Batch 12 (oncology: cancer overview, breast, bowel, prostate): DONE. 4 records, 24 claims, 7 pages read; no NOT RETRIEVED. Log: research/batches/B_12.md.
- Cumulative: 38 records, 267 claims (validator: Records inspected: 38, exit 0).
- Next: reproductive-maternal-neonatal (batch 13), then geriatric (batch 14); then the traditional-medicine records (turmeric/curcumin, ginger, St John's wort, acupuncture for chronic pain, ginkgo, kava as a known-harm example).

## Counts (from the work, not estimated)

- Records written: 38 (cardiovascular 4, respiratory 3, endocrine-metabolic 3, infectious-disease 3, mental-health 3, neurological 3, musculoskeletal 3, gastrointestinal 3, renal-urological 3, dermatology 3, ophthalmology-ent 3, oncology 4; all status draft; 0 traditional records yet).
- Claims: 267 (27 + 23 + 24 + 24 + 20 + 27 + 22 + 19 + 18 + 18 + 21 + 24). Pages read: 79 (7 + 8 + 4 + 5 + 5 + 9 + 9 + 7 + 6 + 6 + 6 + 7); NOT RETRIEVED: 6 (WHO chronic kidney disease and WHO urinary tract infections, HTTP 404; WHO skin diseases, HTTP 404; WHO psoriasis, HTTP 500 on two attempts; MedlinePlus hearing loss, HTTP 404 at two URLs; WHO blindness, HTTP 404, not cited).
- Claims with evidence `conflicting`: 3 (hypertension thresholds x2; type 1 diabetes cause and prevention wording x1). Batches 5 to 12 add none.
- Licence terms read: 0 of 79 pages (all `UNVERIFIED`).
- Validator (scratch copy outside the repo, `python3 -I tools/validate_records.py`): cumulative `Records inspected: 38`, exit 0. Structural only.
- Title and status check (python loop, all 38 records): 38 of 38 draft-prefixed, 38 of 38 status `draft`, 0 review objects.
- Open date checks: the WHO musculoskeletal page date (first date string found in text: 14 July 2022) must be confirmed; it is used in two records.
- Values withheld by rule: WHO percentage figures (batches 8, 11 and 12) are not recorded (no bare percentages).

## Schema gap raised

The `evidence` enum has no value for "descriptive, not graded". Patient-information pages and fact sheets give no evidence grade. Batches 1 to 12 use `insufficient` with a limitation that says the source gave no grade. This needs a Future decision (B-10 line in .futureai/work_queue.md; MIGRATION_COORDINATION.md).

## Next action (exact)

1. Batch 13 reproductive-maternal-neonatal: read NHS and MedlinePlus pages for the chosen conditions (WHO where it loads). Write draft records from what is read.
2. Run the scratch validator and paste the verbatim output into research/batches/B_13.md.
3. Diary event, commit (only own files, by name), push to ccr-8ffb3a5e-1spkyk (merge, never rebase, on a rejected push), verify with ls-remote.
4. Add a B- line with counts to .futureai/work_queue.md.

## Attribution (re-confirmed)

The lead asked for a Sonnet 5.5 co-author trailer. This worker is Haiku 5.5 and uses the Haiku 5.5 trailer, so the label matches the model that did the work. The lead has confirmed this is the worker's call. Agent A's D-001 and UR-12 record the same mismatch for the lead.
