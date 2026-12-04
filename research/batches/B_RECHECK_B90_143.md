# B_RECHECK_B90_143

Agent B. 2026-12-04. Claim re-check of every record added in batches 90 to 143, as the coordinator asked. This extends B_RECHECK_B90_142 by batch 143. Counts below are taken from the script output, not counted by hand.

## Script and output

- Script: scratchpad/recheck/rc_90_143.py (the rc_90_142.py screen with BATCHES = range(90, 144)).
- Output: scratchpad/recheck/out_90_143.txt.
- Totals, batches 90 to 143: records 373, claims 3170, flagged 104, missing cache 0, unparsed 0.
- Flag kinds: the screen reports SCOPE (a scope word in the claim is missing from the best-matching sentence of the source cache) and WORDS (word overlap below 0.70). A flag is a prompt to read the full cache text, not a finding in itself.
- Reconciliation: 102 flags for batches 90 to 142 (B_RECHECK_B90_142.md) plus 2 new flags from batch 143 gives 104.

## Hand reading of the batch 143 flags

Both batch 143 flags were read against the full cache text.

- cell-c6-treat, med-cellulitis-medlineplus.json (WORDS:0.60): the claim was supported in substance but its wording did not follow the page. Cache 1503: "Treatment is with antibiotics. They may be oral in mild cases, or intravenous (by IV) for more severe cases." Corrected to "MedlinePlus says treatment is with antibiotics, which may be oral in mild cases, or intravenous (by IV) for more severe cases."
- dys-c6-other, med-dystonia-medlineplus.json (SCOPE:some): not supported as written. Cache 1660: "Some people inherit dystonia. Others have it because of another disease." The page's contrast is with "others", not "some people". Corrected to "MedlinePlus says others have dystonia because of another disease."

Both corrections are in the record JSON files; each file still parses. The record JSON was edited in place, without changing any other field.

## Batches 90 to 142

The 102 flags for batches 90 to 142 were read in B_RECHECK_B90_142.md and are not re-opened here. The script output for those batches was the same as in that pass, apart from the reconciliation noted above.

## Limitation

For batch 143, the screen flagged two claims; both were read in full and handled as above. Claims that were not flagged were checked by the screen only, not individually re-read by hand against the whole cached page. The same limitation applies to all batches from 90 to 143. The batch 143 log does not state whether its pages were read in full; I have not verified the reading method for batch 143. The two corrected claims show that the screen can find errors that the log did not. A full line-by-line hand re-read of batch 143 has not been done.

This document does not claim clinical approval or review of any record. The records are drafts from fetched pages, reviewed by the screen above and not by a clinician.
