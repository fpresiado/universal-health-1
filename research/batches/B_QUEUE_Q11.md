# B_QUEUE_Q11 - Batch Q11: symptom pages, traditional medicine overview

Queue items: Fever in adults; abdominal pain (stomach ache) in adults; cough; traditional medicine (WHO topic page). Anaphylaxis: existing record med-anaphylaxis.json, not modified in research/batches/B_QUEUE.md.

Status: draft records only. Each title carries "[AI-assisted draft]", status "draft", no review object, "Not clinically reviewed" in every limitation, GRADING on every claim, evidence "insufficient" (no grade stated by the cited pages). Licence text: NICE open licence, WHO copyright notice, NHS Open Government Licence (as in existing records).

## Records

| id | claims | sources | source ids | NICE search (codes listed, not all read) | WHO index | CDC probe | MedlinePlus |
|---|---|---|---|---|---|---|---|
| fever-adults | 3 | 1 | src-nhs-fever-in-adults | NG84, CG151, NG240, CG183 | matched, not cited | not probed | MedlinePlus curl 56 |
| abdominal-pain-adults | 3 | 1 | src-nhs-stomach-ache | NG12, NG104, CG61, NG147 | matched, not cited | not probed | MedlinePlus curl 56 |
| cough | 3 | 2 | src-nhs-cough, src-nice-ng120 | NG120, CG163, NG42, NG115 | matched, not cited | not probed | MedlinePlus curl 56 |
| traditional-medicine-who-overview | 1 | 1 | src-who-tcim-topic | NG184, NG180, NG141, CG98 | no match | not probed | MedlinePlus curl 56 |

## Failed hosts and probe results (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for 'fever adults': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'abdominal pain': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'cough': curl exit 56, "CONNECT tunnel failed, response 403"
- wsearch.nlm.nih.gov (MedlinePlus search) for 'traditional medicine': curl exit 56, "CONNECT tunnel failed, response 403"

## Validation

- Validator (scratch copy of research/records, all records): `Records inspected: 156`, exit 0.
- Claim checker (check_claims.py), output:

```

SUMMARY claims checked=917 claims with hits=0
```

- Content-word fidelity (check_fidelity.py, threshold 0.6): SUMMARY claims scored=917 below 0.6=48.
- The WHO index-match suffix was not applied: none of the Q11 WHO claims cites a fact-sheet URL (the traditional-medicine record cites a WHO health topic page, and the index has no matching fact sheet).
- Fidelity: no Q11 claim is below 0.6.

## Sources read

Each sentence below was grepped from a cached page this session and the record quotes or paraphrases it. All cited sources returned HTTP 200 with curl exit 0.

- NHS fever-in-adults (cache 306): "A high temperature is usually considered to be 38C or above. This is sometimes called a fever."; "you may have a high temperature even if a thermometer says your temperature is below 38C".
- NHS stomach-ache (361): "There are many possible causes for a stomach ache. They are not always a sign of anything serious and some go away after a few days."; "But see a GP if you're unsure and worried."
- NHS cough (305): "A cough will usually clear up on its own within 3 to 4 weeks."; "There's usually no need to see a GP if you have a cough."
- NICE NG120 (453): title "Acute cough associated with an upper respiratory tract infection"; title only, recommendations not restated.
- WHO traditional, complementary and integrative medicine topic page (463, full text 13342 bytes): "Traditional medicine refers to codified or non-codified systems for healthcare and well-being, comprising practices, skills, knowledge and philosophies originating in different historical and cultural contexts, which are distinct from and pre-date biomedicine ...".

## Existing record not changed

- Anaphylaxis: research/records/immunology-allergy/med-anaphylaxis.json already exists (older record). The NHS anaphylaxis page (cache 333, HTTP 200; "Anaphylaxis is a life-threatening allergic reaction that happens very quickly") was read, but no new anaphylaxis record was written and the older file was not modified (older files are not edited in this batch).

## Not used

- NICE search codes for fever (NG84, CG151), abdominal pain (NG12, NG104, CG61, NG147), anaphylaxis (NG258, QS119, CG183, QS97) and traditional medicine (NG184, NG180, NG141, CG98) were not read for these claims. NG184 and NG180 were fetched for titles only earlier and are not cited.
- WHO health topic pages are not fact sheets; the traditional-medicine record uses a topic page and says so in its limitation.
- CDC: not probed for these topics.
- MedlinePlus: search blocked on every record (see failed hosts below).

## Failed hosts (exact)

- wsearch.nlm.nih.gov (MedlinePlus search) for each Q11 term: curl exit 56, "CONNECT tunnel failed, response 403".

## Corrections in this batch

- None to earlier records.

## Remaining

Batch Q12 next: the TCM, Ayurveda and Indigenous medicine items (WHO topic pages to probe; the WHO traditional-medicine topic page supports only a definition), a drug-safety and interaction overview (NICE BNF probe needed), chest pain already done (Q10), G13 herbal done (Q10), and the 175 single-source claims item (leave untouched with a note, or add the per-record search result). Open blockers: choking (NHS 404 at two URLs); rare-disease overview (WHO and NHS pages 404); drowning NHS page 404; pertussis WHO page HTTP 500.
