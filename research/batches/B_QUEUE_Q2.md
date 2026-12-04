# B_QUEUE_Q2 - batch Q2 (7 records: respiratory, geriatric, renal, lung cancer, HIV, malaria, hepatitis B)

Queue items: A5, A8, A10, A11, A12, A13, A14 in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| bronchiectasis | 3 | 1 | src-nhs-bronchiectasis | NG117, CG163, NG115, NG120 | no match | bronchiectasis/about/index.html HTTP 404 | MedlinePlus curl 56 |
| vascular-dementia | 2 | 1 | src-nhs-vascular-dementia | NG97, NG16, NG71, NG77 | matched, not cited | vascular-dementia/about/index.html HTTP 404 | MedlinePlus curl 56 |
| acute-kidney-injury | 5 | 2 | src-nhs-aki, src-nice-ng148 | NG148, QS76, NG45, NG254 | matched, not cited | acute-kidney-injury/about/index.html HTTP 404 | MedlinePlus curl 56 |
| lung-cancer | 5 | 3 | src-who-lung-cancer, src-nhs-lung-cancer, src-nice-ng122 | NG122, QS17, NG122/RESOURCES/TREATMENT-PATHWAYS-11189888173 | matched and cited | lung-cancer/about/index.html HTTP 200 | MedlinePlus curl 56 |
| hiv | 5 | 2 | src-who-hiv-aids, src-nhs-hiv-aids | QS23, NG57, QS157, CG89 | matched and cited | hiv/about/index.html HTTP 200 | MedlinePlus curl 56 |
| malaria | 4 | 2 | src-who-malaria, src-nhs-malaria | NG182, NG63 | matched and cited | malaria/about/index.html HTTP 200 | MedlinePlus curl 56 |
| hepatitis-b | 5 | 2 | src-who-hepatitis-b, src-nhs-hepatitis-b | CG165, PH43, QS65, QS23 | matched and cited | hepatitis-b/about/index.html HTTP 200 | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'bronchiectasis': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/bronchiectasis/about/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'vascular dementia': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/vascular-dementia/about/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'acute kidney injury': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/acute-kidney-injury/about/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'lung cancer': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'HIV AIDS': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'malaria': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'hepatitis B': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy, all records): see the run line below.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=719 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=719 below 0.6=48.

## Sources read

NICE NG148, NG122 (recommendations chapters); WHO fact sheets lung-cancer, hiv-aids, malaria, hepatitis-b; NHS pages bronchiectasis, vascular-dementia, acute-kidney-injury, lung-cancer, hiv-and-aids, malaria, hepatitis-b. All HTTP 200 (cached in scratchpad/cache).

## Corrections in this batch

- WHO index matches that a record does not cite are worded "(not cited; not read)" in the limitation text (vascular-dementia and acute-kidney-injury matched the WHO dementia and kidney-disease fact sheets; neither was read).
- The suffix pass was first run across all records; it changed 24 older record files (candidate pages from the A-B.7 pass, which were read, carry "(read)"). Those 24 files were restored to the committed text, and the pass now applies to the new records only.

## Remaining

Batch Q3 next: A15 hepatitis C, A16 STIs, A17 COVID-19, A18 dengue, A19 Lyme disease, A20 neglected tropical diseases, A21 vaccine-preventable overview.
