# B_QUEUE_Q5 - batch Q5 (7 records: infant and young child feeding, Down syndrome, cystic fibrosis, haemophilia, thalassaemia, congenital anomalies, cervical cancer)

Queue items: B8, B9, B10, B11, B12, B13 (replaced, see below), C1 in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| infant-young-child-feeding | 4 | 1 | src-who-iycf | NG75, NG1, QS112, NG247 | matched and cited | not probed | MedlinePlus curl 56 |
| down-syndrome | 3 | 1 | src-nhs-downs-syndrome | NG54, NG202, CG143, NG137 | no match | not probed | MedlinePlus curl 56 |
| cystic-fibrosis | 4 | 1 | src-nhs-cystic-fibrosis | NG78, QS168, NG117 | no match | not probed | MedlinePlus curl 56 |
| haemophilia | 3 | 1 | src-nhs-haemophilia | no guidance links | no match | not probed | MedlinePlus curl 56 |
| thalassaemia | 3 | 1 | src-nhs-thalassaemia | CG143, NG203, NG247, NG201 | no match | not probed | MedlinePlus curl 56 |
| congenital-anomalies | 4 | 1 | src-who-congenital-anomalies | QS109, CG128, CG71 | no match | not probed | MedlinePlus curl 56 |
| cervical-cancer | 5 | 3 | src-who-cervical-cancer, src-nhs-cervical-cancer, src-nice-ng12 | QS146, NG36, NG140, NG232 | matched and cited | cervical-cancer/about/index.html HTTP 200 | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'infant and young child feeding breastfeeding': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'Down syndrome': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'cystic fibrosis': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'haemophilia': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'thalassaemia': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'congenital anomalies birth defects': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'cervical cancer': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy, all records): see the run line below.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=798 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=798 below 0.6=48.

## Rare-disease overview (B13): not written, external gap

- https://www.who.int/news-room/fact-sheets/detail/rare-diseases: HTTP 404.
- https://www.who.int/health-topics/rare-diseases: HTTP 404.
- https://www.nhs.uk/conditions/genetic-disorders/: HTTP 404.
- https://www.nhs.uk/conditions/rare-diseases/: HTTP 404.
- No rare-disease overview page was found on the allowed hosts. The congenital-anomalies record (WHO fact sheet) is written in its place. The rare-disease overview remains open and is listed as a blocker in B_CHECKPOINT.md.

## Sources read

WHO fact sheets infant-and-young-child-feeding, down-syndrome not used (NHS), congenital-anomalies, cervical-cancer; NICE NG12 (recommendations chapter); NHS pages downs-syndrome (alternative slug, HTTP 200), cystic-fibrosis, haemophilia, thalassaemia, cervical-cancer. All HTTP 200.

## Corrections in this batch

- The WHO index matched "cystic-fibrosis" to two unrelated fact sheets (polycystic ovary syndrome and taeniasis cysticercosis, substring match on "cystic"); both are discarded and the record states no matching fact sheet.
- NHS Down's syndrome: the slug down-s-syndrome returned HTTP 404; downs-syndrome (HTTP 200) is used.

## Remaining

Batch Q6 next: C2 melanoma (NICE NG14), C3 chronic lymphocytic leukaemia (NHS), D1 bipolar disorder, D2 schizophrenia, D3 PTSD, D4 eating disorders, D5 suicide prevention overview.
