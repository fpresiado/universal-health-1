# B_RECHECK_B90_142

Agent B. 2026-12-04. Claim re-check of every record added in batches 90 to 142, as the coordinator asked. Batch 142 was re-read in full (cache text and, for NHS pages, the JSON-LD body text). Counts below are taken from the script output, not counted by hand.

## Script and output

- Script: scratchpad/recheck/rc_90_142.py (recheck6.py with BATCHES = range(90, 143)). Batches 90 to 141 only: scratchpad/recheck/rc_90_141.py.
- Output: scratchpad/recheck/out_90_142.txt (batches 90 to 142); scratchpad/recheck/out_90_141.txt (batches 90 to 141); earlier pass scratchpad/recheck/out6.txt.
- Totals, batches 90 to 142: records 368, claims 3124, flagged 102, missing cache 0, unparsed 0. NUM flags 0.
- Totals, batches 90 to 141: records 360, claims 3049, flagged 98.
- Flag kinds (batches 90 to 142): 92 SCOPE, 10 WORDS. SCOPE means a scope word in the claim (for example most, some, no, adults, older) is missing from the best-matching sentence of the source cache. WORDS means word overlap below 0.70.
- Reconciliation with the earlier 100-flag pass (out6.txt): three flags cleared by the wording corrections (cc-c4-tube SCOPE:some, ecoli-c8-course SCOPE:many, fev-c3-kill SCOPE:less); one new flag from the rewritten E. coli claim (ecoli-c8-course SCOPE:most); 98 for batches 90 to 141. Batch 142 adds four flags (kd-m-age, kc-c1-simple, kc-c2-diseases, kc-c7-treat), giving 102.
- Limitation of the screen: the best-matching sentence it prints can be a fragment, so a flag is a prompt to read the full cache text, not a finding in itself.

## Hand reading of flags

Every flag was read against the full cache text. The 98 flags for batches 90 to 141 were read in the earlier pass; the ecoli-c8-course replacement flag and the four batch 142 flags were read in this pass.

- ecoli-c8-course (SCOPE:most): supported. Cache 1663: "Most cases of E. coli infection get better without treatment in 5 to 10 days."
- kd-m-age (SCOPE:adults,older): supported. Cache 1928: "But older children and adults can sometimes get it."
- kc-c1-simple (WORDS:0.67): supported; the wording differs ("develop" for "get"). Cache 1932: "you may get simple kidney cysts as you age; they are usually harmless."
- kc-c2-diseases (SCOPE:some,many): supported after the correction below. Cache 1932: "some diseases which cause kidney cysts"; "many cysts grow in the kidneys" (PKD).
- kc-c7-treat (SCOPE:no): supported after the correction below. Cache 1932: "There is no cure."
- cd-c4-antibiotics (SCOPE:usually, from the earlier pass): supported. Cache 1482: "people usually only get C. diff infections when they are taking antibiotics."

## Wording corrections (seven claims in six records; one reverted)

| Record | Claim | Change | Cache | Reason |
|---|---|---|---|---|
| emergency-injury/med-critical-care-medlineplus.json | cc-c4-tube | "in some cases" removed | 1592 | The page states the tube placement without that qualifier. |
| symptoms/med-fever-medlineplus.json | fev-c3-kill | Mechanism reversed; now "most of those bacteria and viruses do well when the body is at its normal temperature" | 1730 | The earlier text said organisms "do less well" at normal temperature, the opposite of the page. |
| infectious-disease/med-e-coli-infections-medlineplus.json | ecoli-c8-course | "many" changed to "most cases ... 5 to 10 days" | 1663 | Page wording. |
| musculoskeletal/med-juvenile-arthritis-medlineplus.json | ja-c7-immune | "in JA" changed to "most types of JA are autoimmune disorders" | 1927 | The page says "Most types are autoimmune disorders". |
| heart-and-circulation/med-kawasaki-disease-medlineplus-nhs.json | kd-m-catch | "cannot be passed" changed to "does not seem to be contagious, which means it cannot be passed" | 1928 | The page hedges the contagion point. |
| kidneys-and-urinary/med-kidney-cysts-medlineplus.json | kc-c2-diseases | "these can enlarge the kidneys" attributed to PKD only | 1932 | The page describes enlargement in PKD. |
| kidneys-and-urinary/med-kidney-cysts-medlineplus.json | kc-c7-treat | "For PKD there is no cure" added | 1932 | The treatment and no-cure statements are about PKD. |

Reverted: cd-c4-antibiotics. A rewrite was applied in error and then reverted. The original wording is supported by cache 1482. No net change.

## Batch 142 full-page re-read (disclosure)

Batch 142 (rows 671 to 678) was written from rowfetch.py output, which prints only the first 12 sentences of each page. That did not meet the full-page standard. Each of the eight cache texts was re-read in full, and every claim in the eight records was checked against it:

- Joint hypermobility syndrome (NHS, cache 1926): no changes.
- Juvenile arthritis (MedlinePlus, cache 1927): ja-c7-immune corrected.
- Kawasaki disease (MedlinePlus 1928, NHS 1929): kd-m-catch corrected; the others supported.
- Keloid scars (NHS, cache 1930): no changes.
- Keratosis pilaris (NHS, cache 1931): no changes.
- Kidney cysts (MedlinePlus, cache 1932): kc-c2-diseases and kc-c7-treat corrected; kc-c1-simple flag closed.
- Kidney diseases (MedlinePlus, cache 1933): no changes.
- Kidney failure (MedlinePlus, cache 1934): no changes.

For the four NHS pages the JSON-LD block was also read: it contains a MedicalWebPage description plus the body text in hasPart (2.7 to 4.0 thousand characters per page). That text matches the cached page text, and the claims are supported by both.

## Other items

- rg-c3-gp (congenital-genetic/med-restricted-growth-nhs.json): supported by the cached text. The earlier note that cache 1656 lacked the "See a GP if:" list item is withdrawn: cache 1656 contains "Non-urgent advice: See a GP if:" followed by "your child is not growing as expected for their age". A live fetch of https://www.nhs.uk/conditions/restricted-growth/ was consistent with this.
- The validator passed after the corrections: 1,135 records, 8,038 claims checked, 0 hits, url check missing 0.

## Limitation

For batches 90 to 141, each claim was screened automatically against its full cached source text (numbers, scope words and word overlap), and every flag was read. Claims that were not flagged were not individually re-read by hand against the whole page. The batch logs for 90 to 141 do not record snippet-only writing; batch 142 is the only log that does. I have not verified the reading method for every row in 90 to 141. If the coordinator wants that, each record's full cache text would need a manual read (about 360 records).
