# B_GAP_B72

Agent B. 2026-12-04. Queue rows: research/batches/B_GAP_QUEUE.md (generated at cef4a4e; rows are queue rows, not B-GAP item numbers). Pages cached in scratchpad/cache.

| Queue row | Title | Result | Record | Pages read (cache) | Failed pages (exact error) |
|---|---|---|---|---|---|
| 107 | Acute pancreatitis | Written (NHS) | research/records/gastroenterology/med-acute-pancreatitis-nhs.json | cache 1322 | none |
| 108 | Acute respiratory distress syndrome (ARDS) | Open: NHS page returned only a short body (4 sentences, intro-level); no equivalent fetched | - | cache 1323 | none |
| 109 | Addison Disease | Written (MedlinePlus) | research/records/endocrinology/med-addison-disease-medlineplus.json | cache 1324 | none |
| 110 | Addison's disease | Written (NHS) | research/records/endocrinology/med-addisons-disease-nhs.json | cache 1325 | none |
| 111 | Adenoids | Written (MedlinePlus) | research/records/ear-nose-throat/med-adenoids-medlineplus.json | cache 1326 | none |
| 112 | Adenomyosis | Written (NHS) | research/records/womens-health/med-adenomyosis-nhs.json | cache 1327 | none |
| 113 | Adhesions | Written (MedlinePlus) | research/records/gastroenterology/med-adhesions-medlineplus.json | cache 1328 | none |
| 114 | Adrenal Gland Disorders | Written (MedlinePlus) | research/records/endocrinology/med-adrenal-gland-disorders-medlineplus.json | cache 1329 | none |

## Notes

- Rows 107, 109 to 114 were fetched with scratchpad/gap/rowfetch.py; each page had a usable body.
- Row 108 (ARDS, NHS) is left open: the fetched NHS page returned only four sentences, with no treatment or symptom sections in the body text. No equivalent page was fetched, and the page was not written from.
- Row 109 (MedlinePlus) and row 110 (NHS) are the same topic from two sources; both are written with distinct slugs because the queue URLs differ.
- Row 114 is a different topic from the existing adrenal gland cancer record (med:adrenal-gland-cancer-medlineplus); written as a separate record.
- Checked before writing: no existing record cites these queue URLs.
- Validator exit 0 (647 records inspected); claim checker: 4,093 claims checked, 0 with hits; url check missing 0.
- Proposed target folders: gastroenterology (107, 113), endocrinology (109, 110, 114), ear-nose-throat (111), womens-health (112).

