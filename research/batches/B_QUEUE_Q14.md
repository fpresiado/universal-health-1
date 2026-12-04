# B_QUEUE_Q14 - Batch Q14: blocker workarounds and named coverage

Queue items: Choking (MedlinePlus direct; NHS choking not in NHS index); ovarian cancer; pancreatic cancer; osteoporosis; erectile dysfunction; enlarged prostate (benign prostate enlargement) in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| choking | 2 | 1 | src-mp-choking | QS107, NG1, QS112, NG42 | no match | not probed | MedlinePlus curl 56 |
| ovarian-cancer | 5 | 3 | src-nhs-ovarian-cancer, src-cdc-ovarian-cancer, src-mp-ovarian-cancer | CG122, NG241, QS18, NG12 | no match | ovarian-cancer/about/index.html HTTP 200 | MedlinePlus curl 56 |
| pancreatic-cancer | 4 | 2 | src-nhs-pancreatic-cancer, src-mp-pancreatic-cancer | NG85, QS177, NG104, NG12 | no match | not probed | MedlinePlus curl 56 |
| osteoporosis | 4 | 2 | src-nhs-osteoporosis, src-mp-osteoporosis | no guidance links | no match | not probed | MedlinePlus curl 56 |
| erectile-dysfunction | 4 | 2 | src-nhs-erectile-dysfunction, src-mp-erectile-dysfunction | NG131, QS91 | no match | not probed | MedlinePlus curl 56 |
| enlarged-prostate | 3 | 1 | src-nhs-enlarged-prostate | CG97 | no match | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'choking': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'ovarian cancer': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'pancreatic cancer': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'osteoporosis': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'erectile dysfunction': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'benign prostatic hyperplasia': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 170`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=969 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=969 below 0.6=48.
- WHO index-match suffix: not applicable (no Q14 claim cites a WHO fact-sheet URL).
- Fidelity: no Q14 claim is below 0.6 (check_fidelity.py output at 969 claims scored, below 0.6 = 48, all older).

## Blocker workarounds (this batch, exact results)

- MedlinePlus search: still blocked (curl exit 56, CONNECT tunnel failed, response 403). Direct topic pages load (HTTP 200): choking.html, ovariancancer.html, pancreaticcancer.html, osteoporosis.html, menopause.html, erectiledysfunction.html, endometriosis.html. Used instead of search.
- MedlinePlus topic pages carry long summary sentences that the awk-style filter reads (cache text); boilerplate is skipped.
- NHS choking: no 'choking' slug in the NHS conditions index (https://www.nhs.uk/conditions/, HTTP 200, 640 condition slugs); https://www.nhs.uk/first-aid/ returned HTTP 404; https://www.nhs.uk/conditions/first-aid/ returned curl exit 56 (CONNECT tunnel failed, response 403). Choking therefore rests on MedlinePlus only.
- NHS enlarged prostate: MedlinePlus pages https://medlineplus.gov/enlargedprostate.html, https://medlineplus.gov/benignprostatichyperplasia.html and https://medlineplus.gov/prostateenlargement.html returned HTTP 404. Single source (NHS).
- CDC: https://www.cdc.gov/ovarian-cancer/about/index.html HTTP 200 (read; cited). https://www.cdc.gov/endometriosis/about/index.html HTTP 404; https://www.cdc.gov/osteoporosis/about/index.html HTTP 404; https://www.cdc.gov/sids/index.html HTTP 404.
- CDC reuse terms: not verified. https://www.cdc.gov/other/policies.html (HTTP 200) has no reuse statement; https://www.cdc.gov/other/copyright.html HTTP 404. The ovarian cancer record carries the 'NOT VERIFIED' licence line.
- NICE search for osteoporosis: HTTP 500 (curl response code 500 from https://www.nice.org.uk/search?q=osteoporosis). Recorded; no NICE source used.
- Orphanet (https://www.orpha.net/): curl exit 56 (blocked). Not used.

## Sources read (sentences grepped from cached pages this session)

- Choking: MedlinePlus choking.html (cache 512): "Young children are at an especially high risk of choking. They can choke on foods like hot dogs, nuts and grapes, and on small objects like toy pieces and coins."; "quick action can be lifesaving. Learn how to do back blows, the Heimlich maneuver (abdominal thrusts), and CPR"; "(American College of Emergency Physicians)".
- Ovarian cancer: NHS (489) "The symptoms of ovarian cancer, such as bloating, are not always obvious."; "Ovarian cancer is often diagnosed late..."; CDC (510) "Ovarian cancer is a group of diseases that originates in the ovaries, fallopian tubes, or peritoneum."; MedlinePlus (514) "Ovarian cancer is a cancerous tumor that forms in the tissues of an ovary."; "The most common type is epithelial cancer."
- Pancreatic cancer: NHS (490) "Pancreatic cancer is a cancer that's found anywhere in the pancreas."; MedlinePlus (515) "It doesn't cause symptoms right away."; "yellowing of the skin and eyes, pain in the abdomen and back, weight loss and fatigue"; treatments "surgery, radiation, chemotherapy, and targeted therapy".
- Osteoporosis: NHS (312) "Osteoporosis is a condition that makes your bones weak."; MedlinePlus (516) "Osteoporosis is called a 'silent' disease because it doesn't usually cause symptoms."; "most common in the bones of your hip, vertebrae in the spine"; "more common in women, especially after menopause"; "most common in people over age 50".
- Erectile dysfunction: NHS (294) "Erectile dysfunction (impotence) is very common, particularly in men over 40."; "Healthy lifestyle changes can sometimes help with erectile dysfunction."; MedlinePlus (519) "It is when a man has trouble getting or keeping an erection."; "It may mean your blood vessels are clogged. It may mean you have nerve damage from diabetes."
- Enlarged prostate: NHS (493) "An enlarged prostate (sometimes called benign prostate enlargement) is when your prostate gets bigger."; "most common in men over 50 years old"; "The main symptoms of an enlarged prostate are problems with peeing".

## Named topics checked and not written (existing older records; not modified)

- Endometriosis: research/records/womens-health/med-endometriosis.json (older) exists. WHO endometriosis fact sheet (cache 540, HTTP 200) and MedlinePlus endometriosis (517) were read; the existing record was not changed.
- Menopause: med-menopause.json (older) exists. WHO menopause fact sheet (cache 541, HTTP 200) and MedlinePlus menopause (518) were read; not changed.

## Remaining in this list (Q15 onward)

BPH already has an alpha-blocker record (med-benign-prostatic-hyperplasia-alpha-blockers.json, older); the new enlarged-prostate record is the condition overview.
