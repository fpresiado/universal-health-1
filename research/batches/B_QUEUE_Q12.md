# B_QUEUE_Q12 - Batch Q12: immunisation and infectious gaps

Queue items: Poliomyelitis; human papillomavirus; typhoid; cholera; diphtheria; tetanus in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| poliomyelitis | 4 | 2 | src-who-poliomyelitis, src-nhs-polio | no guidance links | matched and cited | not probed | MedlinePlus curl 56 |
| human-papillomavirus | 4 | 1 | src-who-hpv-cancer | NG221, NG218 | matched and cited | not probed | MedlinePlus curl 56 |
| typhoid | 3 | 1 | src-who-typhoid | no guidance links | matched and cited | not probed | MedlinePlus curl 56 |
| cholera | 4 | 2 | src-who-cholera, src-nhs-cholera | CG84 | matched and cited | not probed | MedlinePlus curl 56 |
| diphtheria | 4 | 2 | src-who-diphtheria, src-nhs-diphtheria | QS145 | matched and cited | not probed | MedlinePlus curl 56 |
| tetanus | 4 | 2 | src-who-tetanus, src-nhs-tetanus | PH52, QS145, NG184 | matched and cited | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'poliomyelitis polio': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'human papillomavirus HPV vaccination': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'typhoid': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'cholera': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'diphtheria': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'tetanus': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 162`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=940 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=940 below 0.6=48.
- The WHO index-match suffix (fix_who_suffix.py, six WHO-sourced Q12 files) set 23 claims to "(cited)".
- Fidelity: no Q12 claim is below 0.6.

## Sources read

Each sentence below was grepped from a cached page this session and the record quotes or paraphrases it. All cited sources returned HTTP 200 with curl exit 0.

- WHO fact sheets: poliomyelitis (cache 269; "Polio is a highly infectious disease caused by a virus ... total paralysis in a matter of hours"), human-papilloma-virus-and-cancer (475; "a group of 200 known viruses"; "In 2019, HPV caused an estimated 620 000 cancer cases in women and 70 000 cancer cases in men"; "Prophylactic vaccination against HPV can prevent these cancers"), typhoid (267; "As of 2019, an estimated 9 million people get sick from typhoid and 110 000 people die from it every year"), cholera (266; "1.3 to 4.0 million cases and 21 000 to 143 000 deaths"; "Severe cases need intravenous fluids, oral rehydration solution and antibiotics"), diphtheria (272; "around 30% of cases"), tetanus (470; "most cases occur within 14 days of infection"; "tetanus-toxoid-containing vaccines (TTCV)").
- NHS pages: polio (472; "no confirmed cases of paralysis due to polio caught in the UK since 1984"), cholera (395), diphtheria (474; "rare in the UK, but there's a small risk of catching it if you travel"), tetanus (473; "part of the routine vaccination schedule for many years").

## Failed sources (exact)

- https://www.nhs.uk/conditions/typhoid/ (cache 396): HTTP 404. NOT RETRIEVED. The typhoid record is WHO-only.
- https://www.nhs.uk/conditions/hpv-vaccine/ (cache 471): HTTP 404. NOT RETRIEVED. The HPV record is WHO-only.
- wsearch.nlm.nih.gov (MedlinePlus search) for each Q12 term: curl exit 56, "CONNECT tunnel failed, response 403".

## Existing records not changed

- Dementia (med-dementia.json), Parkinson's disease (med-parkinsons-disease.json), end-of-life care for adults (med-end-of-life-care-adults.json), anaphylaxis (med-anaphylaxis.json) and tuberculosis, measles and pneumonia already exist. They were not modified (older files are not edited in this batch).

## Not used

- WHO polio: the "5-10% die when their breathing muscles ..." sentence was not written because the cache text is truncated at that point.
- WHO cholera and typhoid NICE search codes (for example CG84 for cholera, which was not read) were not used.
- NICE search codes for HPV (NG221, NG218) were not read for these claims.
- CDC: not probed for these topics.

## Corrections in this batch

- A guessed WHO URL (human-papillomavirus-(hpv)-and-cervical-cancer, cache 469) returned a cervical-cancer page with no usable HPV text; it is not cited. The cited page is the HPV and cancer fact sheet (human-papilloma-virus-and-cancer, cache 475), which the per-record search returned.

## Blocked (external)

- Pharmacology and drug-interaction overview: BNF (https://bnf.nice.org.uk/ and https://bnf.nice.org.uk/drug-interactions/) returned curl exit 56, "CONNECT tunnel failed, response 403" (cache 467, 468). NOT RETRIEVED. No drug-interaction or dosing claim is written from it.
- Traditional, Ayurveda and Indigenous medicine (TCM, Ayurveda, Indigenous): no fact sheet or page with usable text on the allowed hosts has been found; only the WHO traditional medicine topic page (Q11) is written.

## Remaining

Open queue items: the drug-interaction overview (blocked, BNF 403 at CONNECT), TCM, Ayurveda and Indigenous medicine (no usable page found), choking (NHS 404 at two URLs), rare-disease overview (WHO and NHS pages 404). The 175 single-source claims item: a check of all 505 single-source claims in the current 156 records (before this batch) found that every one carries a second-authority search statement (none lacks it); the item is treated as addressed.
