# B_QUEUE_Q18 - Batch Q18: folder coverage (glomerulonephritis, nephrotic syndrome, tension headaches, fainting, age-related macular degeneration, detached retina, hospice care, advance directives)

Queue items: glomerulonephritis; nephrotic syndrome; tension headaches; fainting; age-related macular degeneration; detached retina; hospice care; advance directives in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| glomerulonephritis | 4 | 1 | src-nhs-glomerulonephritis | NG84, NG148 | no match | not probed | MedlinePlus curl 56 |
| nephrotic-syndrome | 4 | 1 | src-nhs-nephrotic-syndrome | no guidance links | no match | not probed | MedlinePlus curl 56 |
| tension-headaches | 4 | 1 | src-nhs-tension-headaches | no guidance links | matched, not cited | not probed | MedlinePlus curl 56 |
| fainting | 4 | 1 | src-nhs-fainting | NG71, NG87, QS9, NG206 | no match | not probed | MedlinePlus curl 56 |
| age-related-macular-degeneration | 5 | 2 | src-nhs-amd, src-mp-amd | NG82 | matched, not cited | not probed | MedlinePlus curl 56 |
| detached-retina | 3 | 1 | src-nhs-detached-retina | no guidance links | no match | not probed | MedlinePlus curl 56 |
| hospice-care | 3 | 1 | src-mp-hospice-care | QS144, NG142, QS160, NG61 | matched, not cited | not probed | MedlinePlus curl 56 |
| advance-directives | 3 | 1 | src-mp-advance-directives | no guidance links | matched, not cited | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'glomerulonephritis': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'nephrotic syndrome': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'tension headache': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'fainting': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'age-related macular degeneration': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'detached retina': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'hospice care': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'advance directives': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy, all records): see the run line below.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=1106 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=1106 below 0.6=48.

## Validation and checks (Q18)

- Validator (scratch copy with all records): `Records inspected: 201`, exit 0.
- Claim checker (`check_claims.py`): `SUMMARY claims checked=1106 claims with hits=0`.
- Fidelity (`check_fidelity.py 0.6`): `SUMMARY claims scored=1106 below 0.6=48`; none of the Q18 claims is listed.

## Source notes and probe results (exact)

- Probed and returned HTTP 404 (not used): https://www.nhs.uk/conditions/delirium/; https://www.nhs.uk/conditions/vitamin-d-deficiency/ (also MedlinePlus vitamindeficiency.html); https://medlineplus.gov/glomerulonephritis.html; https://medlineplus.gov/nephroticsyndrome.html; https://medlineplus.gov/mammograms.html.
- Glomerulonephritis and nephrotic syndrome: NHS pages only (HTTP 200); single source each, stated in each claim.
- Tension headaches, fainting: NHS pages only (HTTP 200); single source each.
- Age-related macular degeneration: NHS (HTTP 200) and MedlinePlus maculardegeneration.html (HTTP 200) read and cited.
- Detached retina: NHS page only; MedlinePlus not probed for this topic in Q18.
- Hospice care and advance directives: MedlinePlus hospicecare.html and advancedirectives.html (HTTP 200 each); MedlinePlus-only, single source each. The hospice prognosis sentence is stated as the page's own expectation with no source given on the page.
- The MedlinePlus search (wsearch.nlm.nih.gov) returned curl 56 (CONNECT tunnel failed, response 403) as in earlier batches.

## Carried to Q19

- Harmful practices (count 1 needs +2): MedlinePlus childabuse.html (HTTP 200) and domesticviolence.html (HTTP 200; redirects to intimatepartnerviolence.html) were probed and are the next candidates.
- Preventive screening: NHS abdominal-aortic-aneurysm (HTTP 200) probed; MedlinePlus mammograms.html HTTP 404; a second screening topic is still needed.
- Rehabilitation: MedlinePlus spinalcordinjuries.html (HTTP 200) probed; NHS broken-hip (HTTP 200) probed. Both are candidates.
- Geriatric (count 4 needs +2), nutrition (4 needs +2), and renal (now 6) remaining: geriatric and nutrition still need two each.
