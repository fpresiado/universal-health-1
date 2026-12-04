# B_GAP_B74

Agent B. 2026-12-04. Queue rows: research/batches/B_GAP_QUEUE.md (generated at cef4a4e; rows are queue rows, not B-GAP item numbers). Pages cached in scratchpad/cache.

| Queue row | Title | Result | Record | Pages read (cache) | Failed pages (exact error) |
|---|---|---|---|---|---|
| 123 | Allergies | Written (NHS) | research/records/allergy/med-allergies-nhs.json | cache 1338 | none |
| 124 | Alpha-1 Antitrypsin Deficiency | Written (MedlinePlus) | research/records/genetics/med-alpha-1-antitrypsin-deficiency-medlineplus.json | cache 1339 | none |
| 125 | Altitude sickness | Written (NHS) | research/records/travel-medicine/med-altitude-sickness-nhs.json | cache 1340 | none |
| 126 | Alzheimer's Caregivers | Written (MedlinePlus) | research/records/geriatric/med-alzheimers-caregivers-medlineplus.json | cache 1341 | none |
| 127 | Alzheimer's Disease | Written (MedlinePlus) | research/records/geriatric/med-alzheimers-disease-medlineplus.json | cache 1342 | none |
| 128 | Amblyopia | Written (MedlinePlus) | research/records/ophthalmology/med-amblyopia-medlineplus.json | cache 1343 | none |
| 129 | Amblyopia, see Lazy eye | Written (NHS) | research/records/ophthalmology/med-lazy-eye-nhs.json | cache 1344 | none |
| 130 | Amino Acid Metabolism Disorders | Written (MedlinePlus) | research/records/metabolic/med-amino-acid-metabolism-disorders-medlineplus.json | cache 1345 | none |

## Notes

- Rows 123 to 130 were fetched with scratchpad/gap/rowfetch.py; each page had a usable body.
- Row 127 (MedlinePlus Alzheimer's disease) is a separate record from med:alzheimers-disease; no existing record cites this queue URL.
- Rows 128 and 129 are the same topic (amblyopia / lazy eye) from two sources, written as separate records; the claim checker flagged two coverage strings that cited row numbers, and those were reworded before committing.
- Row 123 NHS allergies page: the homemade and step-by-step auto-injector instructions are not repeated as claims.
- Validator exit 0 (663 records inspected); claim checker: 4,200 claims checked, 0 with hits; url check missing 0.
- Proposed target folders: allergy (123), genetics (124), travel-medicine (125), geriatric (126, 127), ophthalmology (128, 129), metabolic (130).

