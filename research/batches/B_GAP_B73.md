# B_GAP_B73

Agent B. 2026-12-04. Queue rows: research/batches/B_GAP_QUEUE.md (generated at cef4a4e; rows are queue rows, not B-GAP item numbers). Pages cached in scratchpad/cache.

| Queue row | Title | Result | Record | Pages read (cache) | Failed pages (exact error) |
|---|---|---|---|---|---|
| 115 | After Surgery | Written (MedlinePlus) | research/records/perioperative-care/med-after-surgery-medlineplus.json | cache 1330 | none |
| 116 | Air Pollution | Written (MedlinePlus) | research/records/environmental-health/med-air-pollution-medlineplus.json | cache 1331 | none |
| 117 | Albinism | Written (NHS) | research/records/genetics/med-albinism-nhs.json | cache 1332 | none |
| 118 | Alcohol | Written (MedlinePlus) | research/records/substance-use/med-alcohol-medlineplus.json | cache 1333 | none |
| 119 | Alcohol Use Disorder (AUD) | Written (MedlinePlus) | research/records/substance-use/med-alcohol-use-disorder-medlineplus.json | cache 1334 | none |
| 120 | Alcohol Use Disorder (AUD) Treatment | Written (MedlinePlus) | research/records/substance-use/med-alcohol-use-disorder-treatment-medlineplus.json | cache 1335 | none |
| 121 | Alcohol-related liver disease (ARLD) | Written (NHS) | research/records/gastroenterology/med-alcohol-related-liver-disease-nhs.json | cache 1336 | none |
| 122 | Allergic rhinitis | Written (NHS) | research/records/allergy/med-allergic-rhinitis-nhs.json | cache 1337 | none |

## Notes

- Rows 115 to 122 were fetched with scratchpad/gap/rowfetch.py; each page had a usable body.
- Rows 119 and 120 are the MedlinePlus AUD and AUD treatment pages; the existing alcohol-use-disorders record (med:alcohol-use-disorders) is a separate topic record and is not repeated.
- Row 122 is the NHS page; the existing allergic rhinitis record (med:allergic-rhinitis) is not repeated. Homemade saline rinse steps on the page are not written as claims.
- Checked before writing: no existing record cites these queue URLs. A pattern match against the WHO ambient air pollution record was a substring of a 404 probe URL (ambientoutdoorairpollution.html), not a citation of the queue URL.
- Validator exit 0 (655 records inspected); claim checker: 4,147 claims checked, 0 with hits; url check missing 0.
- Proposed target folders: perioperative-care (115), environmental-health (116), genetics (117), substance-use (118, 119, 120), gastroenterology (121), allergy (122).

