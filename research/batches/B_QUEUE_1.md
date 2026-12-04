# B_QUEUE_1 - batch Q1 (7 records: WHO top causes and paediatric, endocrine)

Queue items: A1, A2, A3, A4, A6, A7, A9 in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by any cited page). Licence text copied from the existing source-licence wording (NICE, WHO, NHS).

## Records

| id | claims | sources | source ids | NICE search (codes) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| acute-coronary-syndromes | 5 | 3 | src-who-heart-attack, src-nhs-heart-attack, src-nice-ng185 | CG126, NG185, CG95, QS68 | matched and cited | heart-disease/about/index.html HTTP 200 | MedlinePlus curl 56 |
| stroke-and-tia | 5 | 3 | src-who-stroke, src-nhs-stroke, src-nice-ng128 | NG128, QS2, NG196, NG127 | matched and cited | stroke/about/index.html HTTP 200 | MedlinePlus curl 56 |
| cvd-prevention-risk-assessment | 3 | 1 | src-nice-ng238 | NG238, QS100, CG71, QS28 | matched, not cited | heart-disease/about/index.html HTTP 200 | MedlinePlus curl 56 |
| pulmonary-embolism | 2 | 1 | src-nice-ng158 | NG89, NG158, QS201, CG95 | no match | not probed | MedlinePlus curl 56 |
| bronchiolitis-children | 5 | 2 | src-nice-ng9, src-nhs-bronchiolitis | NG9, QS122, NG120 | no match | not probed | MedlinePlus curl 56 |
| alzheimers-disease | 4 | 2 | src-nhs-alzheimers, src-nice-ng97 | NG97, NG16, QS184, NG48 | matched, not cited | alzheimers-disease/about/index.html HTTP 404 | MedlinePlus curl 56 |
| obesity-adults | 4 | 2 | src-who-obesity, src-nice-ng246 | NG246, NG49, QS87, PH35 | matched and cited | obesity/about/index.html HTTP 404 | MedlinePlus curl 56 |

Sources read (cache numbers in scratchpad/cache/urls.txt): NICE recommendations chapters NG185, NG128, NG238, NG158, NG9, NG97, NG246; WHO fact sheets heart-attack, stroke, obesity-and-overweight; NHS heart-attack, stroke, bronchiolitis, alzheimers-disease. All HTTP 200.

## Failed hosts (exact)

- wsearch.nlm.nih.gov (MedlinePlus search): curl exit 56, "CONNECT tunnel failed, response 403" for all seven searches.
- CDC probes: cdc.gov/alzheimers-disease/about/index.html and cdc.gov/obesity/about/index.html returned HTTP 404; cdc.gov/heart-disease/about/index.html and cdc.gov/stroke/about/index.html returned HTTP 200 (generic topic pages, not read for these claims).

## Corrections made while drafting

- acs-c3-symptoms: limitation rewritten to say the list is not a diagnostic test (no sensitivity statement, since none was read).
- alz-c3-cause: limitation no longer describes what the page does or does not list.
- pe-c2-dvt-wells: claim says the guideline offers "the listed investigations" (the list is not restated in the record).

## Validation

- Validator (scratch copy, 92 records): "Records inspected: 92", exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=690 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): all seven Q1 claims score at or above 0.6. Summary over all 690 claims: 48 below 0.6, all older records' coverage or not-covered statements (listed in the run output; not in this batch).

## Remaining

Batch Q2 next: A5 bronchiectasis, A8 vascular dementia, A10 acute kidney injury, A11 lung cancer, A12 HIV, A13 malaria, A14 hepatitis B.
