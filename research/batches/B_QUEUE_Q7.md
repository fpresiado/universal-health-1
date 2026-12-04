# B_QUEUE_Q7 - Batch Q7: substance use, OCD, neurological

Queue items: Alcohol-use disorders; tobacco use; obsessive-compulsive disorder; multiple sclerosis; headache disorders in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| alcohol-use-disorders | 4 | 3 | src-nhs-alcohol-use-disorder, src-who-alcohol, src-nice-cg115 | QS11, PH24, CG100, CG115 | matched and cited | not probed | MedlinePlus curl 56 |
| tobacco-use | 3 | 2 | src-who-tobacco, src-nice-ng209 | QS82, NG209, QS207, PH55 | matched and cited | not probed | MedlinePlus curl 56 |
| obsessive-compulsive-disorder | 4 | 2 | src-nhs-ocd, src-nice-cg31 | CG31, QS53, CG170, CG192 | no match | not probed | MedlinePlus curl 56 |
| multiple-sclerosis | 5 | 3 | src-who-ms, src-nice-ng220, src-nhs-ms | QS108, NG220 | matched and cited | not probed | MedlinePlus curl 56 |
| headache-disorders | 5 | 3 | src-who-headache, src-nice-cg150, src-nhs-headaches | CG150, QS42, QS198, NG127 | matched and cited | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'alcohol use disorder': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'tobacco smoking': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'obsessive compulsive disorder': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'multiple sclerosis': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'headache': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 132`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=848 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=848 below 0.6=48.
- The WHO index-match suffix (fix_who_suffix.py, run on the five Q7 files only) set 17 claims to "(cited)".
- Fidelity: no Q7 claim is below 0.6 after one rewording (headache-disorders hd-c5 changed to quote the NHS headings; it scored 0.33 and then 0.5 before the quoted version).

## Sources read

Each sentence below was grepped from a cached page this session and the record quotes or paraphrases it. All sources returned HTTP 200 with curl exit 0.

- WHO fact sheets: alcohol (cache 262), tobacco (263), multiple-sclerosis (247), headache-disorders (173, full text 27145 bytes). Figures read: around 2.6 million alcohol deaths in 2019 worldwide; an estimated 400 million people, or 7% of the world's population aged 15 years and older, lived with alcohol use disorders; tobacco kills more than 7 million people each year, including over 1.6 million non-smokers exposed to second-hand smoke; over 1.8 million people have MS worldwide; headache disorders affect approximately 40% of the population, or 3.1 billion people, in 2021.
- NICE guidance: CG115 (443; title "Alcohol-use disorders", harmful drinking and alcohol dependence), NG209 (444; title "Tobacco: preventing uptake, promoting quitting and treating dependence"), CG31 (446; title "Obsessive-compulsive disorder and body dysmorphic disorder: treatment", CBT with exposure and response prevention), NG220 (447; title "Multiple sclerosis in adults: management"; "Offer people with confirmed MS information and advice on resources and support"), CG150 (107; title "Headaches in over 12s: diagnosis and management"; "Consider further investigations and/or referral ..." and headache diary statement).
- NHS pages: alcohol-use-disorder (442; also alcohol-misuse 385 with the same text), obsessive-compulsive-disorder-ocd (389), multiple-sclerosis (314), headaches (302).

## Not used

- NHS quit-smoking page (https://www.nhs.uk/better-health/quit-smoking/, cache 445, HTTP 200) was read but is not cited: the NHS source helper builds conditions URLs only, so tobacco uses WHO and NICE NG209. The tobacco record is therefore two sources.
- NICE NG209 recommendation sentences were not extracted (chapter text gave headings and one section statement); the tobacco record states headings only.
- CDC: not probed for these topics.
- MedlinePlus: search blocked on every record (see failed hosts above).
- WHO index: no OCD fact sheet matched; the OCD record states no matching WHO fact sheet on the index.

## Corrections in this batch

- hd-c5 was first written as a paraphrase ("lists when to see a GP ... call 999 or go to A&E") and scored 0.33, then 0.5; reworded to quote the two NHS headings.
- The NICE search result listed QS11 and PH24 etc. for alcohol; only CG115 was read and cited.

## Remaining

Batch Q8 next (per B_QUEUE.md): E-wave and F-wave items: F1 burns (WHO burns; NHS burns-and-scalds), F2 drowning (WHO drowning), F3 snakebite-envenoming (WHO), F4 road-traffic-injuries (WHO road-traffic-injuries), F5 choking (NHS choking not found; alternative slug or blocker). Open blockers: rare-disease overview (WHO and NHS pages 404); choking (NHS slug not found).
