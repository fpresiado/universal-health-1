# B_QUEUE_Q13 - Batch Q13: traditional medicine centre and NHS complementary medicine

Queue items: WHO Global Traditional Medicine Centre (names Ayurveda, TCM, Indigenous framework in lists only); NHS complementary and alternative medicine (acupuncture) in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| who-global-traditional-medicine-centre | 3 | 1 | src-who-gtmc | NG73, NG180, NG245, NG209 | no match | not probed | MedlinePlus curl 56 |
| complementary-and-alternative-medicine | 4 | 1 | src-nhs-cam | NG5, CG61, CG57, NG123 | no match | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'traditional medicine centre': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'complementary and alternative medicine': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 164`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=947 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=947 below 0.6=48.
- The WHO index-match suffix was not needed: neither claim cites a WHO fact-sheet URL.
- Fidelity: no Q13 claim is below 0.6 after two rewordings (cam-c4 quoted the NHS heading; the first wording scored 0.33 and the second 0.5).

## Sources read

- WHO Global Traditional Medicine Centre (cache 476, https://www.who.int/initiatives/who-global-centre-for-traditional-medicine, 14052 bytes): "The WHO Global Traditional Medicine Centre (GTMC) is a knowledge hub for traditional medicine ..."; the practice lists "Ayurveda, yoga, unani, nuad Thai" and "Traditional Chinese medicine, acupuncture, tuina"; the WHO Framework for Respectful Engagement with Indigenous Peoples on Biodiversity, Health and Traditional Knowledge Systems. The page gives no evidence or safety statement for any named practice in the text read.
- NHS complementary and alternative medicine (cache 478): "The NHS may offer some complementary therapies based on evidence on how well they work, and whether they're good value for money."; "acupuncture – needles are put in parts of the body to relieve pain"; "acupuncture for people with long-term pain, migraine-type headaches, or severe hiccups"; heading "Acupuncture may not be safe for you if:".

## Coverage of named traditional systems (honest status)

- TCM, Ayurveda and Indigenous medicine appear only as names in lists on the WHO centre page. No sentence about their evidence or safety was found on any allowed page read this session, so no claim about their effectiveness or safety is written.
- The WHO traditional medicine topic page (Q11) and this centre page are the only WHO pages used for traditional medicine; no WHO fact sheet exists on the index for it.

## Failed or unavailable (exact)

- https://www.who.int/publications/i/item/9789240033566 (cache 477): HTTP 404. Not used.
- https://www.nhs.uk/conditions/complementary-medicine/ (cache 479): HTTP 404. Not used.
- wsearch.nlm.nih.gov (MedlinePlus search) for each Q13 term: curl exit 56, "CONNECT tunnel failed, response 403".

## Not used

- NICE search codes for both slugs (NG73, NG180, NG245, NG209; NG5, CG61, CG57, NG123) were not read for these claims.
- CDC: not probed for these topics.

## Corrections in this batch

- cam-c4 was first written as "section headed ..." and scored 0.33, then "gives the heading" (0.33), then "includes" (passes). The quoted text is unchanged.

## Remaining (after this batch)

The queue is exhausted except for external blockers: drug-interaction overview (BNF curl 56, CONNECT tunnel failed, response 403; the NHS medicines index at https://www.nhs.uk/medicines/ (HTTP 200) has only one sentence on side effects and is not enough for a record); choking (NHS choking at https://www.nhs.uk/conditions/choking/ and https://www.nhs.uk/conditions/first-aid/choking/ HTTP 404, and https://www.nhs.uk/first-aid/choking/ HTTP 404); rare-disease overview (WHO and NHS pages 404); TCM, Ayurveda and Indigenous medicine beyond name lists (no usable page). The 175 single-source claims item was checked: all 505 single-source claims in the then-current records carry a second-authority search statement.
