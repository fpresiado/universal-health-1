# B_QUEUE_Q10 - Batch Q10: environmental, palliative, harmful practices, herbal, chest pain

Queue items: Lead poisoning; household air pollution; asbestos-related disease; palliative care overview; female genital mutilation; herbal medicines safety; chest pain in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| lead-poisoning | 3 | 1 | src-who-lead | QS107, NG225, PH30, CG89 | matched and cited | not probed | MedlinePlus curl 56 |
| household-air-pollution | 2 | 1 | src-who-household-air-pollution | NG149, NG6, NG90 | matched and cited | not probed | MedlinePlus curl 56 |
| asbestos-related-disease | 2 | 1 | src-who-asbestos | NG12 | matched and cited | not probed | MedlinePlus curl 56 |
| palliative-care-overview | 2 | 1 | src-who-palliative-care | CG140, NG142, NG61, QS160 | matched and cited | not probed | MedlinePlus curl 56 |
| female-genital-mutilation | 3 | 1 | src-who-fgm | NG76, CG110, QS178, NG4 | matched and cited | not probed | MedlinePlus curl 56 |
| herbal-medicines-safety | 3 | 1 | src-nhs-herbal-medicines | CG57, NG120, CG76, CG61 | matched, not cited | not probed | MedlinePlus curl 56 |
| chest-pain | 4 | 2 | src-nhs-chest-pain, src-nice-cg95 | CG95, CG126, QS58, NG12 | matched, not cited | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'lead poisoning': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'household air pollution': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'asbestos': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'palliative care': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'female genital mutilation': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'herbal medicines': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'chest pain': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 152`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=907 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=907 below 0.6=48.
- The WHO index-match suffix (fix_who_suffix.py, five WHO-sourced Q10 files) set 12 claims to "(cited)".
- Fidelity: no Q10 claim is below 0.6.

## Sources read

Each sentence below was grepped from a cached page this session and the record quotes or paraphrases it. All cited sources returned HTTP 200 with curl exit 0.

- WHO fact sheets: lead-poisoning-and-health (cache 252; "more than 3.5 million deaths globally in 2023"), household-air-pollution-and-health (456; "Each year, 2.9 million people die prematurely ... from illnesses attributable to the household air pollution caused by the incomplete combustion of solid fuels and kerosene used for cooking"; "estimated 2.9 million deaths per year in 2021, including over 309 000 deaths of children under the age of 5"), asbestos (458; "more than 200 000 deaths"; "more than 70% of all deaths from work-related cancers"), palliative-care (459; "56.8 million people, including 25.7 million in the last year of life"; "only about 14% of people who need palliative care currently receive it"), female-genital-mutilation (253; "More than 230 million girls and women alive today").
- NHS pages: herbal-medicines (376, conditions path; "Herbal medicines are not recommended for children"), chest-pain (303; "Most chest pain is not a sign of anything serious"; "Immediate action required: Call 999 if:").
- NICE CG95 (462; title "Chest pain of suspected cardiac origin: assessment and diagnosis"; title and headings only).

## Failed sources (exact)

- https://www.who.int/news-room/fact-sheets/detail/asbestos-elimination-and-health (cache 457): HTTP 404. Not used; the asbestos record uses the WHO asbestos fact sheet.
- https://www.nhs.uk/herbal-medicines/ (cache 460): HTTP 404. Not used; the herbal record uses the NHS conditions path (HTTP 200).
- wsearch.nlm.nih.gov (MedlinePlus search) for each Q10 term: curl exit 56, "CONNECT tunnel failed, response 403".

## Not used

- WHO palliative care: the percentages by disease (38.5%, 34%, 10.3%, 5.7%, 4.6%) were not written because the denominator is not stated in the sentence read.
- WHO household air pollution: the DALY figure (around 95 million) was not written because the year in the sentence was truncated in the cache.
- NICE searches for lead, household air, asbestos, palliative, FGM, herbal and chest pain returned codes (for example CG140, NG142, NG61, QS160 for palliative; CG95, CG126, QS58 for chest pain) that were not read for these claims; only CG95 (title) was cited.
- CDC: not probed for these topics.
- Search files for palliative-care-overview and herbal-medicines-safety are copies of palliative-care.json and herbal-medicines.json, made so the batch log could find them under the record slugs; the search results are the same.

## Corrections in this batch

- None to earlier records. The lead-poisoning and household-air claims were checked against the cached text before writing.
- The first batch-log attempt failed on the missing search file names (palliative-care-overview, herbal-medicines-safety); fixed by the copies above. No commit was made by the failed attempt.

## Remaining

Batch Q11 next (per B_QUEUE.md): G11 traditional medicine (WHO traditional medicine page; probe pending), G16 fever-adults (NHS fever-in-adults), G17 abdominal pain adults (NHS stomach-ache), G18 cough (NHS cough), plus the TCM, Ayurveda and Indigenous medicine items (WHO pages to probe), an anaphylaxis follow-up, a drug-safety and interaction overview (NICE BNF probe needed), and the 175 single-source claims item. Open blockers: choking (NHS 404 at two URLs); rare-disease overview (WHO and NHS pages 404); drowning NHS page 404; pertussis WHO page HTTP 500.
