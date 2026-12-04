# B_QUEUE_Q8 - Batch Q8: injuries and infections

Queue items: Burns; drowning; snakebite envenoming; road traffic injuries; meningitis; rabies; whooping cough in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| burns | 4 | 2 | src-who-burns, src-nhs-burns-and-scalds | CG89, PH30, NG189 | matched and cited | not probed | MedlinePlus curl 56 |
| drowning | 3 | 1 | src-who-drowning | PH30, QS107, PH29, CG89 | matched and cited | not probed | MedlinePlus curl 56 |
| snakebite-envenoming | 2 | 1 | src-who-snakebite | no guidance links | matched and cited | not probed | MedlinePlus curl 56 |
| road-traffic-injuries | 3 | 1 | src-who-road-traffic | PH31, NG70, PH29, QS158 | matched and cited | not probed | MedlinePlus curl 56 |
| meningitis | 5 | 3 | src-who-meningitis, src-nice-ng240, src-nhs-meningitis | NG240, QS19, NG195, NG143 | matched and cited | not probed | MedlinePlus curl 56 |
| rabies | 4 | 2 | src-who-rabies, src-nhs-rabies | NG184 | matched and cited | not probed | MedlinePlus curl 56 |
| whooping-cough | 2 | 1 | src-nhs-whooping-cough | NG120, QS22, NG218, NG201 | no match | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'burns scalds': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'drowning': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'snakebite': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'road traffic injuries': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'meningitis': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'rabies': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'whooping cough': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 139`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=871 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=871 below 0.6=48.
- The WHO index-match suffix (fix_who_suffix.py, run on the seven Q8 files only) set 21 claims to "(cited)".
- Fidelity: no Q8 claim is below 0.6.

## Sources read

Each sentence below was grepped from a cached page this session and the record quotes or paraphrases it. All sources cited returned HTTP 200 with curl exit 0.

- WHO fact sheets: burns (cache 249; "In 2023, an estimated 163 000 people died worldwide from exposure to fire, heat and hot substances"), drowning (250; "around 300 000 annual drowning deaths"; "Ninety-two percent of drowning deaths occur in low- and middle-income countries"), snakebite-envenoming (251; "5.4 million people ... bitten by snakes each year, with 1.8 to 2.7 million cases of envenomings"), road-traffic-injuries (275; "Approximately 1.16 million people die each year"), meningitis (268; 24 of the 26 countries, 21 526 suspected cases, 971 deaths, case fatality rate 4.5%), rabies (265; "tens of thousands of deaths annually, with 40% being children under 15"; "fatal in 100% of cases" once clinical symptoms appear).
- NICE: NG240 chapter (450; title "Meningitis and meningococcal septicaemia"; "Meningitis (bacterial) and meningococcal disease: recognition, diagnosis and management"). Title and headings only.
- NHS pages: burns-and-scalds (283; "if they're severe, you may need treatment in hospital"), meningitis (397; "infection of the protective layers that cover the brain and spinal cord"; "spots or a rash that does not fade when pressed with a glass"), rabies (392; "usually caught from a bite or scratch"), whooping-cough (382; "infection of the lungs and breathing tubes").

## Failed sources (exact)

- https://www.nhs.uk/conditions/drowning/ (NHS drowning page, cache 448): HTTP 404. No NHS drowning page was used. The drowning record is WHO-only.
- https://www.who.int/news-room/fact-sheets/detail/pertussis (WHO pertussis, cache 449): HTTP 500. NOT RETRIEVED. The whooping-cough record is NHS-only and says so in its limitations.
- wsearch.nlm.nih.gov (MedlinePlus search) for each Q8 term: curl exit 56, "CONNECT tunnel failed, response 403".
- NICE searches for burns, drowning, snakebite and road traffic returned codes (for example CG89, PH30, NG189; PH31, NG70, NG90) that were not read for these claims; none was cited.

## Not used

- NICE CG89, NG189, NG184, NG120 and PH31 appeared in search results or were fetched for titles only; none was cited (NG120 is acute cough, NG184 was not identified as relevant).
- CDC: not probed for these topics.
- Choking (F5): the NHS choking slug was not searched in this batch; it remains open.

## Corrections in this batch

- The first NHS drowning slug is a 404 (see failed sources); the record set uses WHO only.
- Whooping cough: the WHO pertussis page returned HTTP 500, so the record is NHS-only with the limitation stating it.

## Remaining

Batch Q9 next (per B_QUEUE.md): F5 choking (NHS choking slug to try, or record as blocker), G1 malnutrition (WHO malnutrition), G2 iron-deficiency-anaemia-adults (NHS), G3 hypothyroidism (NICE NG145; NHS underactive-thyroid-hypothyroidism), G4 cervical-screening (NHS), G5 bowel-cancer-screening (NHS), G6 nhs-health-check (NHS). Open blockers: rare-disease overview (WHO and NHS pages 404); drowning NHS page 404; pertussis WHO page HTTP 500.
