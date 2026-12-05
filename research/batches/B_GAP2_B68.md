# B-GAP2 batch 68

Queue: research/batches/B_GAP_QUEUE.md (generated at e76e3b2). Items are GAP2 ids. Batch = six queue rows in order.

| GAP2 id | Item | Decision | Record | Reads | Notes |
|---|---|---|---|---|---|
| GAP2-0398 | Hair loss (NHS symptom page; equivalent of MedlinePlus Hair Problems, GAP2-0057) | record written (NHS symptom page). The MedlinePlus part stays on the no-body list; this NHS page is a separate official source | research/records/dermatology/med-hair-loss-nhs.json | NHS symptoms cache 2466 | Statements taken from the body sections, up to the table of other treatments (not recorded). |
| GAP2-0399 | Heel pain (NHS symptom page; equivalent of MedlinePlus Heel Injuries and Disorders, GAP2-0060) | record written (NHS symptom page). The MedlinePlus part stays on the no-body list; this NHS page is a separate official source | research/records/musculoskeletal/med-heel-pain-nhs.json | NHS symptoms cache 2467 | Statements taken from the body sections; the possible causes table is read as symptom and cause pairs. |

- Batch 68: two records written (hair loss and heel pain, both from NHS symptom pages added to the queue as GAP2-0398 and GAP2-0399). Both are other official source pages for rows on B_GAP_NO_BODY.md, so the rule against retrying no-body rows does not apply. No log-only rows.
