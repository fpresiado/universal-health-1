# B_QUEUE_Q4 - batch Q4 (7 records: gestational diabetes, antenatal care, postnatal care, infertility, PCOS, neonatal jaundice, child mortality under 5)

Queue items: B1, B2, B3, B4, B5, B6, B7 in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| gestational-diabetes | 6 | 2 | src-nice-ng3, src-nhs-gestational-diabetes | NG3, QS109, NG247, NG201 | no match | diabetes/about/index.html HTTP 200 | MedlinePlus curl 56 |
| antenatal-care | 4 | 1 | src-nice-ng201 | NG201, CG110, QS22, NG3 | matched, not cited | not probed | MedlinePlus curl 56 |
| postnatal-care | 3 | 1 | src-nice-ng194 | NG194, QS37, NG4, QS115 | no match | not probed | MedlinePlus curl 56 |
| infertility | 2 | 1 | src-nhs-infertility | NG257, QS73, NG73, QS55 | matched, not cited | infertility/about/index.html HTTP 404 | MedlinePlus curl 56 |
| polycystic-ovary-syndrome | 4 | 2 | src-who-pcos, src-nhs-pmos | NG198, PH38, QS212, NG88 | matched and cited | pcos/about/index.html HTTP 404 | MedlinePlus curl 56 |
| neonatal-jaundice | 3 | 2 | src-nhs-jaundice-newborn, src-nice-cg98 | QS57, CG98, QS75, NG195 | no match | not probed | MedlinePlus curl 56 |
| child-mortality-under-5 | 2 | 1 | src-who-child-mortality | NG258, CG151, NG61, NG250 | matched and cited | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'gestational diabetes pregnancy': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'antenatal care pregnancy': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'postnatal care': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'infertility fertility problems': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/infertility/about/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'polycystic ovary syndrome': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/pcos/about/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'neonatal jaundice newborn': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'child mortality under 5': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy, all records): see the run line below.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=772 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=772 below 0.6=48.

## Sources read

NICE NG3, NG201, NG194 (recommendations chapters) and CG98 (overview); WHO fact sheets polycystic-ovary-syndrome, child-mortality-under-5-years; NHS pages gestational-diabetes, infertility, polycystic-ovary-syndrome-pcos (titled PMOS), jaundice-newborn. All HTTP 200.

## Not used, and why

- NICE CG156 (fertility problems): the overview and recommendations chapter returned 15 and 0 matching sentences; no recommendation text was readable, so infertility claims cite the NHS page only.
- WHO infertility fact sheet (https://www.who.int/news-room/fact-sheets/detail/infertility): HTTP 200, but the extracted text contains only page navigation; no claim was written from it and it is not cited.

## Remaining

Batch Q5 next: B8 infant and young child feeding, B9 Down syndrome (NHS alternative slug needed), B10 cystic fibrosis, B11 haemophilia, B12 thalassaemia, B13 rare diseases overview, C1 cervical cancer.
