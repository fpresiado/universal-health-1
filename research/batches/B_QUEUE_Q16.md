# B_QUEUE_Q16 - Batch Q16: named topics and folder coverage (medication safety, childhood immunisation schedules, CO and alcohol poisoning, food allergy, angioedema, coeliac disease, gallstones)

Queue items: medication safety overview; childhood immunisation schedules; carbon monoxide poisoning; alcohol poisoning; food allergy; angioedema; coeliac disease; gallstones in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| medication-safety-overview | 7 | 4 | src-mp-drug-information, src-nhs-medicines, src-mp-poisoning, src-nhs-poisoning | NG225, PH30, NG209, NG214 | matched, not cited | not probed | MedlinePlus curl 56 |
| childhood-immunisation-schedules | 5 | 3 | src-cdc-child-schedule, src-nhs-vaccinations, src-nhs-vaccination-schedule | no guidance links | matched, not cited | vaccines/hcp/imz-schedules/child-adolescent-age.html HTTP 200 | MedlinePlus curl 56 |
| carbon-monoxide-poisoning | 6 | 2 | src-nhs-carbon-monoxide, src-mp-carbon-monoxide | no guidance links | no match | carbon-monoxide/about/index.html HTTP 200 | MedlinePlus curl 56 |
| alcohol-poisoning | 3 | 1 | src-nhs-alcohol-poisoning | PH24, NG135, NG225, CG89 | matched, not cited | not probed | MedlinePlus curl 56 |
| food-allergy | 6 | 2 | src-nhs-food-allergy, src-mp-food-allergy | no guidance links | no match | not probed | MedlinePlus curl 56 |
| angioedema | 4 | 1 | src-nhs-angioedema | no guidance links | no match | not probed | MedlinePlus curl 56 |
| coeliac-disease | 5 | 2 | src-nhs-coeliac, src-mp-celiac | no guidance links | no match | not probed | MedlinePlus curl 56 |
| gallstones | 5 | 2 | src-nhs-gallstones, src-mp-gallstones | no guidance links | no match | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'medicine safety poisoning': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'childhood immunization schedule': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'carbon monoxide poisoning': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'alcohol poisoning': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'food allergy': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'angioedema': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'coeliac disease': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'gallstones': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy, all records): see the run line below.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=1043 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=1043 below 0.6=48.

## Validation and checks (Q16)

- Validator (scratch copy with all records): `Records inspected: 185`, exit 0.
- Claim checker (`check_claims.py`): `SUMMARY claims checked=1043 claims with hits=0`.
- Fidelity (`check_fidelity.py 0.6`): `SUMMARY claims scored=1043 below 0.6=48`; none of the Q16 claims is listed.
- Search statements: the CDC path cited in the immunisation record was reworded to 'read and cited as the CDC source for this record'. The medication-safety claim id typo was corrected.

## Source notes

- Medication safety: MedlinePlus drug information page (HTTP 200) states its prescription and OTC drug content is from AHFS Consumer Medication Information, copyrighted by ASHP; no AHFS text is used. No dose figure is written in any Q16 record; the claims cite the sites' statements about dosage, not dosage values.
- Immunisation: CDC schedule page (HTTP 200) read: 2025 title and addendum date. NHS vaccination pages read: entries set by date of birth; the NHS page carries no publication date in the text read. AAP immunisation schedule not retrieved in this batch (no allowed AAP schedule URL tried yet). CDC and NHS are different national schedules and were not compared item by item.
- Poisoning pages: MedlinePlus poisoning.html (HTTP 200) and NHS poisoning (HTTP 200), carbon monoxide NHS and MedlinePlus (HTTP 200 each), alcohol poisoning NHS (HTTP 200).
- Allergy and intestinal pages: NHS food allergy, angioedema, coeliac disease, gallstones (HTTP 200 each); MedlinePlus foodallergy.html, celiacdisease.html, gallstones.html (HTTP 200 each). MedlinePlus angioedema.html: HTTP 404 (angioedema record is single-source).

## Probe results added in Q16 (exact)

- https://medlineplus.gov/alcoholpoisoning.html: HTTP 404. (NHS alcohol-poisoning used, single source.)
- https://medlineplus.gov/angioedema.html: HTTP 404.
- https://medlineplus.gov/druginteractions.html: HTTP 404. https://medlineplus.gov/drugallergy.html: HTTP 404. https://www.nhs.uk/medicines/medicines-and-drugs-interactions/: HTTP 404. Drug interactions are therefore only stated as MedlinePlus's own description of its supplement pages (druginformation.html).
- https://www.nhs.uk/vaccinations/the-nhs-vaccinations-and-when-to-have-them/: HTTP 404. Used instead: https://www.nhs.uk/vaccinations/nhs-vaccinations-and-when-to-have-them/ (HTTP 200).
- https://www.cdc.gov/carbon-monoxide/about/index.html: probed by the record search (see the search table).

## Named items: status after Q16

- PCOS: already covered by an existing record, womens-health/med-polycystic-ovary-syndrome.json (not modified). MedlinePlus polycysticovarysyndrome.html (HTTP 200) and NHS polycystic-ovary-syndrome-pcos (HTTP 200) were probed in this batch; no new record written.
- Rare-disease overview: BLOCKED. MedlinePlus genetics (HTTP 200) and genetics/understanding (HTTP 200) read; they describe genetics content (more than 1,300 genetic conditions) but give no rare-disease definition, so no rare-disease claim is written. MedlinePlus rare-diseases.html: HTTP 404. NHS conditions/rare-conditions/: HTTP 404. WHO rare-disease pages: HTTP 404 (earlier phase). Orphanet: curl 000 (earlier phase). NIH GARD: not allowed.
- Infant fever: covered by existing med-fever-under-5s.json (not modified); NHS fever-in-children page (HTTP 200) not written as a second record in this batch.
- Medication-safety overview: written (emergency-poisoning). Allergy is covered by the existing med-drug-allergy.json and is not restated.

## Carried to Q17 (folder coverage)

- Gum disease (NHS conditions/gum-disease, HTTP 200, cache 367) and hives (NHS conditions/hives, HTTP 200, cache 362) were read but not written in Q16: they are planned for Q17. Atopic eczema exists (dermatology/med-atopic-eczema.json).
