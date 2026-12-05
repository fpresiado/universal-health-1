# B-GAP3 batch 1

Queue: research/batches/B_GAP3_QUEUE.md (f14a3ff). Items are queue ids (GAP2 ids as listed in the GAP3 queue). Batch = six queue rows in order.

| Queue id | Item | Decision | Record | Reads | Notes |
|---|---|---|---|---|---|
| GAP2-0001 | Penile cancer (NHS) | record written (NHS, 4 pages of the same topic) | research/records/oncology/med-penile-cancer-nhs.json | NHS cache 977, 2468, 2469, 2470 | Four NHS pages on the same topic, one source per URL. |
| GAP2-0002 | Guillain-Barre syndrome (WHO link is malformed; MedlinePlus page used) | existing record, no new record | research/records/neurological/med-guillain-barre-syndrome-medlineplus.json | MedlinePlus cache 1801 (record written in an earlier batch) | The WHO URL in the queue is malformed (guillain-barr%26). The MedlinePlus page for the same item already has a record from an earlier batch, which covers this row. |
| GAP2-0003 | Acute respiratory distress syndrome (ARDS) (NHS) | record written (NHS) | research/records/lungs-and-breathing/med-acute-respiratory-distress-syndrome-nhs.json | NHS cache 1323 | Whole body of the page read. |
| GAP2-0004 | Anal fissure (NHS) | record written (NHS) | research/records/gastroenterology/med-anal-fissure-nhs.json | NHS cache 1350 | Body of the page read to the causes section. |
| GAP2-0005 | Anatomy (MedlinePlus) | log-only | - | MedlinePlus cache 1352 | Index page. Its text describes the page and lists links to body-part pages; it contains no health statements. |
| GAP2-0006 | Arm Injuries and Disorders (MedlinePlus) | record written (MedlinePlus) | research/records/injury-and-poisoning/med-arm-injuries-and-disorders-medlineplus.json | MedlinePlus cache 1372 | Summary section only; the resource lists are not recorded. |

- Batch 1 (queue rows 1 to 6): four new records, one existing record (GAP2-0002), and one log-only row (GAP2-0005). Rows 1 to 6 are GAP2 ids in the GAP3 queue. Log-only: GAP2-0005 (index page with no health statements).
