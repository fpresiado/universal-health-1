# B_QUEUE_Q3 - batch Q3 (7 records: hepatitis C, STIs, COVID-19, dengue, Lyme disease, neglected tropical diseases, vaccine-preventable overview)

Queue items: A15, A16, A17, A18, A19, A20, A21 in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| hepatitis-c | 5 | 2 | src-who-hepatitis-c, src-nhs-hepatitis-c | PH43, QS23, CG165, PH52 | matched and cited | hepatitis-c/about/index.html HTTP 200 | MedlinePlus curl 56 |
| sexually-transmitted-infections | 4 | 2 | src-who-stis, src-nhs-stis | NG68, NG221, QS178, QS156 | matched and cited | std/about/index.html HTTP 404 | MedlinePlus curl 56 |
| covid-19 | 5 | 2 | src-who-covid-19, src-nhs-covid-19 | NG191, NG188, NG164 | matched and cited | covid-19/about/index.html HTTP 404 | MedlinePlus curl 56 |
| dengue | 4 | 2 | src-who-dengue, src-nhs-dengue | no guidance links | matched and cited | dengue/about/index.html HTTP 200 | MedlinePlus curl 56 |
| lyme-disease | 4 | 2 | src-nice-ng95, src-nhs-lyme | NG95, QS186, NG182, NG127 | no match | lyme-disease/about/index.html HTTP 404 | MedlinePlus curl 56 |
| neglected-tropical-diseases | 3 | 3 | src-who-ntd-topic, src-who-rabies, src-who-trachoma | no guidance links | no match | not probed | MedlinePlus curl 56 |
| vaccine-preventable-diseases-overview | 4 | 2 | src-who-immunization-coverage, src-nhs-vaccinations | NG218, PH36 | matched and cited | vaccines/index.html HTTP 200 | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'hepatitis C': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'sexually transmitted infections': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/std/about/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'COVID-19 coronavirus': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/covid-19/about/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'dengue': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'Lyme disease': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/lyme-disease/about/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'neglected tropical diseases': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'vaccine preventable diseases immunisation': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy, all records): see the run line below.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=748 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=748 below 0.6=48.

## Sources read

WHO fact sheets hepatitis-c, sexually-transmitted-infections-(stis), coronavirus-disease-(covid-19), dengue-and-severe-dengue, rabies, trachoma, immunization-coverage; WHO health-topic page neglected-tropical-diseases; NICE NG95 (recommendations chapter); NHS pages hepatitis-c, sexually-transmitted-infections-stis, coronavirus-covid-19, dengue, lyme-disease, vaccinations. All HTTP 200.

## Not used, and why

- NICE NG191 (COVID-19 rapid guideline: managing COVID-19): the overview and recommendations chapter were read (HTTP 200); the chapter read contained research recommendations and no treatment recommendation sentence, so no NICE claim was written for COVID-19. The NICE search returned NG191 as a listed code only.
- MedlinePlus search: blocked for all records (see the failed-hosts list).

## Corrections in this batch

- The vaccine-preventable record was first written to the immunology-allergy folder and moved to research/records/immunisation/ (new folder, same schema).

## Remaining

Batch Q4 next: B1 gestational diabetes, B2 antenatal care, B3 postnatal care, B4 infertility, B5 PCOS, B6 neonatal jaundice, B7 child mortality under 5.
