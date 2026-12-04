# B_QUEUE_Q17 - Batch Q17: folder coverage (gum disease, mouth ulcers, hives, rosacea, gout, frozen shoulder, prostatitis, epididymitis)

Queue items: gum disease; mouth ulcers; hives; rosacea; gout; frozen shoulder; prostatitis; epididymitis in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| gum-disease | 5 | 2 | src-nhs-gum-disease, src-mp-gum-disease | no guidance links | no match | not probed | MedlinePlus curl 56 |
| mouth-ulcers | 4 | 1 | src-nhs-mouth-ulcers | NG20, QS134, NG104, NG211 | no match | not probed | MedlinePlus curl 56 |
| hives | 4 | 2 | src-nhs-hives, src-mp-hives | CG183, CG116, QS97, NG182 | no match | not probed | MedlinePlus curl 56 |
| rosacea | 5 | 2 | src-nhs-rosacea, src-mp-rosacea | no guidance links | no match | not probed | MedlinePlus curl 56 |
| gout | 5 | 2 | src-nhs-gout, src-mp-gout | NG219, QS170, NG19, QS5 | no match | not probed | MedlinePlus curl 56 |
| frozen-shoulder | 3 | 1 | src-nhs-frozen-shoulder | NG24, NG101 | no match | not probed | MedlinePlus curl 56 |
| prostatitis | 3 | 1 | src-nhs-prostatitis | NG110, CG97, QS45, NG109 | no match | not probed | MedlinePlus curl 56 |
| epididymitis | 4 | 1 | src-nhs-epididymitis | NG110 | no match | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'gum disease': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'mouth ulcer': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'hives': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'rosacea': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'gout': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'frozen shoulder': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'prostatitis': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'epididymitis': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy, all records): see the run line below.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=1076 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=1076 below 0.6=48.

## Validation and checks (Q17)

- Validator (scratch copy with all records): `Records inspected: 193`, exit 0.
- Claim checker (`check_claims.py`): `SUMMARY claims checked=1076 claims with hits=0`.
- Fidelity (`check_fidelity.py 0.6`): `SUMMARY claims scored=1076 below 0.6=48`; none of the Q17 claims is listed.

## Source notes and probe results (exact)

- MedlinePlus pages probed: mouthulcers.html HTTP 404; frozenshoulder.html HTTP 404; prostatitis.html HTTP 404; epididymitis.html HTTP 404; peyroniesdisease.html HTTP 404. Records with a single NHS source say so in each claim's limitation.
- NHS testicular-cancer page (https://www.nhs.uk/conditions/testicular-cancer/) returned HTTP 200 but only 181 bytes of text (a heading and one definition line); not used. MedlinePlus testicularcancer.html (HTTP 200) was read but no testicular cancer record was written in Q17.
- NHS Peyronie's disease page (https://www.nhs.uk/conditions/peyronies-disease/) returned HTTP 200 and was read; not written in Q17 (MedlinePlus address returned HTTP 404). Planned for a later batch, single source.
- MedlinePlus gumdisease.html, rosacea.html, gout.html and hives.html (HTTP 200 each) were read and cited as second sources.
- Each record's MedlinePlus search (wsearch.nlm.nih.gov) returned curl 56 (CONNECT tunnel failed, response 403) as in earlier batches; NICE search and WHO index checks are as in the search table.
