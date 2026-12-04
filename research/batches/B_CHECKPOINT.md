# B_CHECKPOINT - continuation checkpoint (agent B)

Date (UTC): 2026-12-04 (last update after batch 9).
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
- Cumulative: 28 records, 204 claims (validator: Records inspected: 28, exit 0).
- Next: batch 10 dermatology, then ophthalmology/ENT, oncology, reproductive-maternal-neonatal, geriatric; then the traditional-medicine records (turmeric/curcumin, ginger, St John's wort, acupuncture for chronic pain, ginkgo, kava as a known-harm example).

## Counts (from the work, not estimated)

- Records written: 28 (cardiovascular 4, respiratory 3, endocrine-metabolic 3, infectious-disease 3, mental-health 3, neurological 3, musculoskeletal 3, gastrointestinal 3, renal-urological 3; all status draft; 0 traditional records yet).
- Claims: 204 (27 + 23 + 24 + 24 + 20 + 27 + 22 + 19 + 18). Pages read: 60 (7 + 8 + 4 + 5 + 5 + 9 + 9 + 7 + 6); NOT RETRIEVED: 2 (WHO chronic kidney disease and WHO urinary tract infections, HTTP 404 at the URLs tried).
- Claims with evidence `conflicting`: 3 (hypertension thresholds x2; type 1 diabetes cause and prevention wording x1). Batches 5 to 9 add none.
- Licence terms read: 0 of 60 pages (all `UNVERIFIED`).
- Validator (scratch copy outside the repo, `python3 -I tools/validate_records.py`): cumulative `Records inspected: 28`, exit 0. Structural only.
- Title and status check (Python loop): 28 of 28 titles carry the draft prefix; 28 of 28 have status `draft`; none has a review object.
- Open date checks: the WHO musculoskeletal page date (first date string found in text: 14 July 2022) must be confirmed; it is used in two records.
- Values withheld by rule: WHO zinc effect percentages (batch 8) are not recorded (no bare percentages).

## Schema gap raised

The `evidence` enum has no value for "descriptive, not graded". Patient-information pages and fact sheets give no evidence grade. Batches 1 to 9 use `insufficient` with a limitation that says the source gave no grade. This needs a Future decision (B-10 line in .futureai/work_queue.md; MIGRATION_COORDINATION.md).

## Next action (exact)

1. Batch 10 dermatology: read WHO, NHS and MedlinePlus pages for the chosen conditions. Write draft records from what is read.
2. Run the scratch validator and paste the verbatim output into research/batches/B_10.md.
3. Diary event, commit (only own files, by name), push to ccr-8ffb3a5e-1spkyk (merge, never rebase, on a rejected push), verify with ls-remote.
4. Add a B- line with counts to .futureai/work_queue.md.

## Attribution (re-confirmed)

The lead asked for a Sonnet 5.5 co-author trailer. This worker is Haiku 5.5 and uses the Haiku 5.5 trailer, so the label matches the model that did the work. The lead has confirmed this is the worker's call. Agent A's D-001 and UR-12 record the same mismatch for the lead.
