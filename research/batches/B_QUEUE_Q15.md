# B_QUEUE_Q15 - Batch Q15: named topics (contraception, breastfeeding, infant safe sleep, pregnancy care, hyperthyroidism, B12/folate anaemia, substance use)

Queue items: contraception overview; breastfeeding; infant safe sleep; pregnancy care overview; hyperthyroidism; vitamin B12 or folate deficiency anaemia; drug use, substance use disorders and addiction in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| contraception-overview | 5 | 3 | src-nhs-contraception, src-cdc-contraception, src-mp-birth-control | QS129, CG30, PH51, QS199 | matched, not cited | contraception/index.html HTTP 200 | MedlinePlus curl 56 |
| breastfeeding | 5 | 2 | src-mp-breastfeeding, src-nhs-breastfeeding-bottle-feeding | NG194, NG247, QS197, CG192 | no match | breastfeeding/index.html HTTP 200 | MedlinePlus curl 56 |
| infant-safe-sleep | 5 | 2 | src-aap-infant-sleep, src-nhs-sids | NG1, QS37, NG133, CG192 | no match | sids/index.html HTTP 404; safe-sleep/index.html HTTP 404 | MedlinePlus curl 56 |
| pregnancy-care-overview | 3 | 2 | src-nhs-pregnancy, src-cdc-pregnancy | NG126, NG201, CG192, NG3 | no match | pregnancy/index.html HTTP 200 | MedlinePlus curl 56 |
| hyperthyroidism | 5 | 2 | src-nhs-overactive-thyroid, src-mp-hyperthyroidism | NG145, CG185, NG259, NG127 | no match | hyperthyroidism/index.html HTTP 404 | MedlinePlus curl 56 |
| vitamin-b12-folate-deficiency-anaemia | 5 | 3 | src-nhs-b12-folate-anaemia, src-who-anaemia, src-mp-anemia | NG239, NG20, CG32 | matched and cited | not probed | MedlinePlus curl 56 |
| drug-use-and-addiction | 5 | 2 | src-mp-drug-use-addiction, src-mp-substance-use-disorders | CG120, CG113, CG159, QS188 | no match | drugoverdose/index.html HTTP 404 | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'contraception': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'breastfeeding': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'sudden infant death syndrome': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/sids/index.html: HTTP 404 (CDC topic probe)
- https://www.cdc.gov/safe-sleep/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'pregnancy care': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'hyperthyroidism': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/hyperthyroidism/index.html: HTTP 404 (CDC topic probe)
- wsearch.nlm.nih.gov (MedlinePlus search) for 'vitamin B12 folate deficiency anaemia': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'substance use disorder': curl exit 56, "CONNECT tunnel failed, response 403"
- https://www.cdc.gov/drugoverdose/index.html: HTTP 404 (CDC topic probe)

## Validation

- Validator (scratch copy, all records): see the run line below.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=1002 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=1002 below 0.6=48.

## Validation and checks (after the URL fix and CDC cache step)

- Validator (scratch copy with all records, `tools/validate_records.py`): `Records inspected: 177`, exit 0.
- Claim checker (`check_claims.py`), rerun after the URL fix: `SUMMARY claims checked=1002 claims with hits=0` (the first run had 6 'source-not-cached' hits: two MedlinePlus URLs used canonical names and the CDC pregnancy page was not in the cache; both fixed, not a content change).
- Fidelity (`check_fidelity.py 0.6`): `SUMMARY claims scored=1002 below 0.6=48`; none of the Q15 claims is listed. (preg-c3 scored 0.0 before the CDC page was cached; it is not listed after caching.)
- Pregnancy-care record: the CDC search note said 'not read for these claims' for a page the record cites; corrected to 'read and cited as the CDC source for this record'.

## GRADING lines (as written into each claim's limitations)

- GR_NHS: GRADING: source type: NHS England patient-information page (secondary; no evidence grade on the page read). Evidence grade stated by the cited source: none in the text read. Enum value 'insufficient' is the enum fallback for a claim whose cited source gives no grade; it does not state that the evidence is insufficient. Not independently graded.
- GR_MP: GRADING: source type: MedlinePlus health-topic summary (US National Library of Medicine; patient-information level; no evidence grade on the page read). Evidence grade stated by the cited source: none in the text read. Enum value 'insufficient' is the enum fallback for a claim whose cited source gives no grade; it does not state that the evidence is insufficient. Not independently graded.
- GR_CDC: GRADING: source type: CDC topic page (US federal agency page; no evidence grade on the page read). Evidence grade stated by the cited source: none in the text read. Enum value 'insufficient' is the enum fallback for a claim whose cited source gives no grade; it does not state that the evidence is insufficient. Not independently graded.
- GR_WHO: GRADING: source type: WHO fact sheet or page (secondary agency summary; no evidence grade on the page read). Evidence grade stated by the cited source: none in the text read. Enum value 'insufficient' is the enum fallback for a claim whose cited source gives no grade; it does not state that the evidence is insufficient. Not independently graded.
- GR_AAP: GRADING: source type: AAP parent-information page (US professional society; secondary; no evidence grade on the page read). Evidence grade stated by the cited source: none in the text read. Enum value 'insufficient' is the enum fallback for a claim whose cited source gives no grade; it does not state that the evidence is insufficient. Not independently graded.

## Licence strings used

- NHS: NHS_LIC (lib2, as in existing records).
- MedlinePlus: MP_LIC (lib3, as in med-depression.json).
- WHO (anaemia fact sheet): WHO_LIC (lib2).
- CDC (contraception, pregnancy care): CDC reuse terms NOT VERIFIED: the CDC policies page read 2026-12-04 (https://www.cdc.gov/other/policies.html) has no reuse statement, and https://www.cdc.gov/other/copyright.html returned HTTP 404. Treat as non-commercial pending owner decision. Attribution: "Source: Centers for Disease Control and Prevention, accessed 2026-12-04."
- AAP (infant safe sleep): AAP reuse terms NOT VERIFIED: the AAP homepage read 2026-12-04 (https://www.healthychildren.org/English/Pages/default.aspx) links to a Terms of Use page and shows a copyright notice ("All rights reserved"); the guessed URL https://www.healthychildren.org/English/Pages/Terms-of-Use.aspx returned HTTP 404 and the linked page was not located. Treat as non-commercial pending owner decision. Attribution: "Source: American Academy of Pediatrics, HealthyChildren.org, accessed 2026-12-04."

## Probe results added in this batch (exact)

- https://www.nhs.uk/start-for-life/breastfeeding/: HTTP 404. https://www.nhs.uk/start-for-life/baby/breastfeeding/: HTTP 404. Used instead: https://www.nhs.uk/conditions/baby/breastfeeding-and-bottle-feeding/ (HTTP 200, index page).
- https://www.who.int/news-room/fact-sheets/detail/breastfeeding: HTTP 200, but the captured text is a navigation shell with no body text (no 'breast' in the text). Not cited.
- https://www.healthychildren.org/English/Pages/Terms-of-Use.aspx: HTTP 404. The AAP homepage (HTTP 200) links to a Terms of Use page, which was not located; AAP licence recorded as NOT VERIFIED.
- https://www.cdc.gov/sids/index.html: HTTP 404; https://www.cdc.gov/safe-sleep/index.html: HTTP 404; https://www.cdc.gov/hyperthyroidism/index.html: HTTP 404; https://www.cdc.gov/drugoverdose/index.html: HTTP 404.
- https://www.cdc.gov/pregnancy/index.html: HTTP 200 and read (section list cited). https://www.cdc.gov/contraception/index.html and https://www.cdc.gov/breastfeeding/index.html: HTTP 200 (probed; not cited).
- MedlinePlus: fetch addresses medlineplus.gov/drugabuse.html and /substanceabuse.html redirected to druguseandaddiction.html and substanceuseanddisorders.html; the locators record the canonical names. Source URLs in the records use the fetch addresses so the cache check resolves.
- https://medlineplus.gov/anemia.html: HTTP 200 and read (cited as src-mp-anemia). https://www.who.int/news-room/fact-sheets/detail/anaemia: read (cited as src-who-anaemia).
- MedlinePlus search wsearch.nlm.nih.gov: curl exit 56, CONNECT tunnel failed, response 403 for every term in this batch (see the search table).
- Earlier-phase failures still apply and are not retried: NHS addiction and drug-misuse pages (HTTP 404); NHS breastfeeding 404 URLs in the earlier phase; BNF curl 56; Orphanet curl 000.
- Existing older records not modified: med-fever-under-5s.json (covers infant fever), med-hypothyroidism.json, med-iron-deficiency-anaemia-*.json.

## Not done in Q15 (carried to the next batch)

- Medication-safety overview: MedlinePlus druginformation (cache 524, HTTP 200), DailyMed (529) and FDA drugs (530) are cached; every dose statement must be read from the label page; not written yet.
- Childhood immunisation schedules by authority and date: CDC child-adolescent-age (cache 503, HTTP 200) is available; NHS vaccinations pages (370, 488) are available; not written yet.
- Rare-disease overview: MedlinePlus genetics (525, 526) cached; Orphanet curl 000; WHO rare-disease pages 404 (earlier phase). Not written yet.
- PCOS and the folder-coverage items (+2 per folder under 5 records): queued for the next batch.
