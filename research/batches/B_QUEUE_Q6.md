# B_QUEUE_Q6 - Batch Q6: oncology, haematology, mental health

Queue items: Melanoma skin cancer; chronic lymphocytic leukaemia; bipolar disorder; schizophrenia; PTSD; eating disorders; suicide and self-harm overview in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| melanoma-skin-cancer | 6 | 3 | src-nice-ng14, src-who-uv-radiation, src-nhs-melanoma | QS130, NG14, PH32, NG34 | matched and cited | not probed | MedlinePlus curl 56 |
| chronic-lymphocytic-leukaemia | 1 | 1 | src-nhs-cll | no guidance links | no match | not probed | MedlinePlus curl 56 |
| bipolar-disorder | 5 | 3 | src-who-bipolar, src-nhs-bipolar, src-nice-cg185 | CG185, QS95, QS102, CG192 | matched and cited | not probed | MedlinePlus curl 56 |
| schizophrenia | 5 | 3 | src-who-schizophrenia, src-nhs-schizophrenia, src-nice-cg178 | CG178, CG155, QS80, QS102 | matched and cited | not probed | MedlinePlus curl 56 |
| ptsd | 4 | 3 | src-nice-ng116, src-who-ptsd, src-nhs-ptsd | NG116, CG83, CG192, CG159 | matched and cited | not probed | MedlinePlus curl 56 |
| eating-disorders | 4 | 2 | src-nice-ng69, src-nhs-eating-disorders | NG69, QS175, NG183, CG192 | no match | not probed | MedlinePlus curl 56 |
| suicide-prevention-overview | 4 | 4 | src-who-suicide, src-nice-ng105, src-nice-ng225, src-nhs-self-harm | NG105, NG225, QS189, NG248 | matched and cited | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'melanoma skin cancer': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'chronic lymphocytic leukaemia': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'bipolar disorder': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'schizophrenia psychosis': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'post-traumatic stress disorder PTSD': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'eating disorders anorexia bulimia': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'suicide prevention self-harm': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 127`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=827 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=827 below 0.6=48.

- The WHO index-match suffix (fix_who_suffix.py, run on the seven Q6 files only) set 24 claims to "(cited)".
- Fidelity: no Q6 claim is below 0.6.

## Sources read

Each sentence below was grepped from a cached page this session and the record quotes or paraphrases it. All sources returned HTTP 200 with curl exit 0 (scratchpad/cache/status.tsv).

- WHO fact sheets: ultraviolet-radiation (cache 243), schizophrenia (244), suicide (245), bipolar-disorder (246), post-traumatic-stress-disorder (441). Figures read: over 1.5 million skin cancer cases and over 120 000 deaths in 2020 (243); more than 740 000 suicide deaths per year (245); 3.9% of the world population has had PTSD at some point (441, the denominator is the world population).
- NICE recommendations chapters: NG14 (434), CG185 (435), CG178 (436), NG116 (437), NG69 (438), NG105 (439), NG225 (440). Recommendation sentences quoted in the records were read on these pages.
- NHS pages: melanoma-skin-cancer (369, ld+json: "Ultraviolet light is the main cause of melanoma."), leukaemia-chronic-lymphocytic (358), bipolar-disorder (316), schizophrenia (315), post-traumatic-stress-disorder-ptsd (317), eating-disorders (318), self-harm (387).

## Not used

- NICE QS and other codes listed in the table came from the NICE search result only; none of them was read or cited.
- CDC: not probed for these topics (no CDC topic page was guessed for Q6).
- MedlinePlus: search blocked on every record (see failed hosts above); no MedlinePlus page is cited.

## Corrections in this batch

- A substring match on "ng14" in the cache lookup returned ng143; the NICE melanoma source is the NG14 recommendations chapter (cache 434), confirmed separately.
- The NICE NG105 and NG225 sources were read only for chapter headings; the suicide-prevention claims state headings only and say so.

## Remaining

Batch Q7 next (per B_QUEUE.md): D6 alcohol-use-disorders (NICE CG115; WHO alcohol; NHS alcohol-use-disorder), D7 tobacco-use, D8 obsessive-compulsive-disorder, E1 multiple-sclerosis, E2 headache-disorders. Open blockers: rare-disease overview (WHO and NHS pages 404); F5 choking (NHS slug not found).
