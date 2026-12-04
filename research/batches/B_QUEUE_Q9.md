# B_QUEUE_Q9 - Batch Q9: nutrition, haematology, endocrine, screening

Queue items: Malnutrition; iron deficiency anaemia; hypothyroidism; cervical screening; bowel cancer screening; NHS Health Check (choking not written: blocked) in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| malnutrition | 3 | 1 | src-who-malnutrition | QS24, CG32, NG69, QS89 | matched and cited | not probed | MedlinePlus curl 56 |
| iron-deficiency-anaemia-adults | 3 | 1 | src-nhs-iron-deficiency-anaemia | QS138, NG106, NG180, NG203 | matched, not cited | not probed | MedlinePlus curl 56 |
| hypothyroidism | 3 | 2 | src-nhs-hypothyroidism, src-nice-ng145 | NG145, CG99, NG257 | matched, not cited | not probed | MedlinePlus curl 56 |
| cervical-screening | 3 | 1 | src-nhs-cervical-screening | NG137, QS156, NG140, NG232 | matched, not cited | not probed | MedlinePlus curl 56 |
| bowel-cancer-screening | 2 | 1 | src-nhs-bowel-cancer-screening | NG12, QS156, QS54, QS177 | matched, not cited | not probed | MedlinePlus curl 56 |
| nhs-health-check | 3 | 1 | src-nhs-health-check | QS84, PH38, NG16, PH56 | matched, not cited | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'malnutrition': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'iron deficiency anaemia': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'hypothyroidism': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'cervical screening': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'bowel cancer screening': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'NHS health check': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 145`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=888 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=888 below 0.6=48.
- The WHO index-match suffix (fix_who_suffix.py, malnutrition only) set 3 claims to "(cited)".
- Fidelity: no Q9 claim is below 0.6.

## Sources read

Each sentence below was grepped from a cached page this session and the record quotes or paraphrases it. All cited sources returned HTTP 200 with curl exit 0.

- WHO malnutrition (cache 257): "In 2022, 2.5 billion adults were overweight, including 890 million who were living with obesity, while 390 million were underweight"; "149 million children under 5 were estimated to be stunted ..., 45 million were estimated to be wasted ..., and 37 million were overweight or living with obesity".
- NHS iron-deficiency-anaemia (365), underactive-thyroid-hypothyroidism (366), cervical-screening (371), bowel-cancer-screening (373; "It's offered to people aged 50 to 74."), nhs-health-check (374; "free check-up of the health of your heart and blood vessels"; "aged 40 to 74 who do not have any of the following pre-existing conditions").
- NICE NG145 (455; title "Thyroid disease: assessment and management"). Title only; recommendations not read.

## Blocked (external)

- Choking (F5): https://www.nhs.uk/conditions/choking/ (cache 284): HTTP 404. https://www.nhs.uk/conditions/first-aid/choking/ (cache 360): HTTP 404. NOT RETRIEVED. No WHO fact sheet on the index matches choking; NICE searches returned guidance codes (NG42, NG233, NG236, CG32, NG252, NG119) that were not read for this topic. No choking record was written. Choking remains open.

## Failed hosts (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for each Q9 term: curl exit 56, "CONNECT tunnel failed, response 403".

## Not used

- NICE search codes listed in the table came from the search result only; none was read or cited, except NG145 (title only).
- CDC: not probed for these topics.
- Iron deficiency anaemia and cervical screening, bowel cancer screening and NHS Health Check are NHS-only (no WHO index match); the limitations say so.

## Corrections in this batch

- The first Q9 run stopped at the iron record because its search file was named for the queue slug (iron-deficiency-anaemia-adults); the record slug was changed to match, and the partly written malnutrition file was removed and rewritten by the full re-run.

## Remaining

Batch Q10 next (per B_QUEUE.md): G7 lead-poisoning (WHO lead-poisoning-and-health), G8 household-air-pollution (WHO), G9 asbestos-related-disease (WHO asbestos), G10 palliative-care-overview (WHO palliative-care probe pending), G11 traditional-medicine-who-overview (WHO probe pending), G12 female-genital-mutilation (WHO), G13 herbal-medicines-safety (NHS herbal-medicines), G14 chest-pain (NICE CG95; NHS chest-pain), G16 fever-adults (NHS fever-in-adults), G17 abdominal-pain-adults (NHS stomach-ache), G18 cough (NHS cough). Open blockers: choking (NHS 404 at two URLs); rare-disease overview (WHO and NHS pages 404); drowning NHS page 404; pertussis WHO page HTTP 500.
