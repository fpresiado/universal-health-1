# CANONICAL MEDICAL COVERAGE CHECKLIST (Phase 1 draft)

## Status of this checklist

- Measured coverage: measured by tools/coverage_measure.py (research/COVERAGE_MEASURED.md; index pages fetched 2026-12-04; committed records at HEAD 1011b6b, 452 record files): NHS conditions A-Z 138 of 640 items cited by a record (150 of 640 with accepted aliases); WHO fact sheets 105 of 244 (107 of 244); MedlinePlus health topics 240 of 1005 (254 of 1005). ICD-11 not measured: four chapter names sourced, full chapter list not retrieved. Counting directories or files is not coverage (governance/COVERAGE.md: "Never calculate completeness from directory counts").
- Classification fetch attempted: WHO ICD-11, https://icd.who.int/browse/2024-01/mms/en. Result: `getaddrinfo ENOTFOUND icd.who.int`. The session's network does not resolve this host. Nothing was filled from memory as a fetched source. Fix: allow icd.who.int in the session network settings, then re-fetch and record the URL, date accessed and release version.
- Categories below come from two places only: (a) the owner brief, Phase 2 list (SOURCE = brief); (b) ICD-11 chapter names written from the assistant's own knowledge (PROPOSED-UNSOURCED, to be replaced by the fetched list).
- "Branch coverage" = content present on remote branches as of the heads in PHASE1_INVENTORY.md. "PARTIAL" means some files exist; "ABSENT" means no file found.

## A. Owner brief Phase 2 categories

| # | Category (SOURCE = brief) | Branch coverage found | Status |
|---|---|---|---|
| A1 | Anatomy and physiology | none as a section | ABSENT |
| A2 | All major body systems | pediatric and womens-health only, not a system-by-system structure | PARTIAL |
| A3 | All major specialties and subspecialties | OB/GYN, breast, mental health (womens), general peds, allergy, GI, derm, dentistry (peds), growth, injury | PARTIAL |
| A4 | Women's health | womens-health: gynaecology, obstetrics, REI, menopause, gyn-onc, breast, urogyn, mental health | PARTIAL (no cardiology, autoimmune, prenatal-genetics sections) |
| A5 | Men's health | none (README lists mens-health as planned; no branch) | ABSENT |
| A6 | Pregnancy, fertility, postpartum | obstetrics (20 conditions), postpartum, menopause, REI | PARTIAL (fertility section not in the file) |
| A7 | Neonatal and paediatric | pediatric-health (39 files) | PARTIAL |
| A8 | Adolescent | none as a section (immunisation and well-child touch it) | ABSENT |
| A9 | Adult (general) | none (general-medicine branch planned, not present) | ABSENT |
| A10 | Geriatric | none (geriatric-health planned, not present) | ABSENT |
| A11 | Genetic and congenital | BRCA and Lynch in gyn-onc and breast; Down syndrome delays; no genetic section | PARTIAL |
| A12 | Rare diseases | none (rare-diseases planned, not present) | ABSENT |
| A13 | Infectious diseases | immunisation only; no infectious-disease section | PARTIAL |
| A14 | Oncology | gynecologic and breast cancer only | PARTIAL |
| A15 | Mental and behavioural health | womens-mental-health (9 sections) and EPDS | PARTIAL (womens only) |
| A16 | Neurological | none (febrile seizure mentioned in fever file only) | ABSENT |
| A17 | Emergency medicine | red-flag sections in many files; triage rules NOT exported (pediatric README) | PARTIAL (red flags only) |
| A18 | Pharmacology and toxicology | drug-dose text in womens-health; poison-control numbers; no pharmacology section | PARTIAL (unstructured) |
| A19 | Nutrition and metabolic | lactation, feeding volumes (translations), food allergens | PARTIAL |
| A20 | Preventive | immunisation schedule, well-child visits, screening (cervical, breast, EPDS) | PARTIAL |
| A21 | Rehabilitation | none | ABSENT |
| A22 | Dental and oral | primary dentition, teething | PARTIAL (paediatric only) |
| A23 | Vision and hearing | mentioned in well-child and developmental files; no section | PARTIAL (minimal) |
| A24 | Environmental and occupational | none | ABSENT |
| A25 | Palliative and end-of-life | none | ABSENT |
| A26 | Global, traditional, complementary and integrative | intl-postpartum (Korea, Japan, Mexico); natural remedies (paediatric) | PARTIAL (no TCM, Ayurveda or Indigenous sections) |
| A27 | Cardiovascular | menopause CVD section, mens-cardiology planned; no section | PARTIAL (minimal) |
| A28 | Musculoskeletal, skin, respiratory, renal, endocrine (beyond gyn) | dermatology (infant), cry/cough (croup, asthma mention), GDM | PARTIAL (minimal) |

## B. ICD-11 chapters (PROPOSED-UNSOURCED, from assistant knowledge, NOT fetched)

Replace with the fetched list from icd.who.int when reachable. Mapping is coarse and for planning only.

| # | ICD-11 chapter (PROPOSED-UNSOURCED) | Branch coverage found | Status |
|---|---|---|---|
| B1 | 01 Certain infectious or parasitic diseases | immunisation only | PARTIAL |
| B2 | 02 Neoplasms | gyn-onc, breast | PARTIAL |
| B3 | 03 Diseases of the blood | none | ABSENT |
| B4 | 04 Diseases of the immune system | food allergy, lupus (womens mental health mentions) | NAME SOURCED (WHO fact sheet 10 Feb 2022: new core chapter); number 04 not read; coverage PARTIAL |
| B5 | 05 Endocrine, nutritional or metabolic | PCOS, menopause, GDM (obstetrics) | PARTIAL |
| B6 | 06 Mental, behavioural or neurodevelopmental | womens-mental-health; developmental milestones | PARTIAL |
| B7 | 07 Sleep-wake disorders | safe sleep (infant), not a sleep-disorder section | NAME SOURCED (WHO fact sheet 10 Feb 2022: new core chapter); number 07 not read; coverage PARTIAL |
| B8 | 08 Diseases of the nervous system | none | ABSENT |
| B9 | 09 Diseases of the visual system | none | ABSENT |
| B10 | 10 Diseases of the ear | none (hearing screening mention) | ABSENT |
| B11 | 11 Diseases of the circulatory system | hypertension in pregnancy; CVD menopause | PARTIAL |
| B12 | 12 Diseases of the respiratory system | croup, cough (paediatric) | PARTIAL |
| B13 | 13 Diseases of the digestive system | infant GI (stool, vomiting, constipation, reflux, milk allergy) | PARTIAL |
| B14 | 14 Diseases of the skin | diaper rash, infant skin | PARTIAL |
| B15 | 15 Musculoskeletal or connective tissue | none | ABSENT |
| B16 | 16 Diseases of the genitourinary system | urogyn, uterine, ovarian, cervical | PARTIAL |
| B17 | 17 Conditions related to sexual health | none as a section | NAME SOURCED (WHO fact sheet 10 Feb 2022: new core chapter); number 17 not read; coverage ABSENT |
| B18 | 18 Pregnancy, childbirth or puerperium | obstetrics, postpartum | PARTIAL |
| B19 | 19 Conditions originating in perinatal period | prematurity (Fenton, corrected age) | PARTIAL |
| B20 | 20 Developmental anomalies | Down syndrome (delays); Mullerian anomalies | PARTIAL |
| B21 | 21 Symptoms, signs or findings | red-flag sections | PARTIAL |
| B22 | 22 Injury, poisoning | child-safety reference, poison control | PARTIAL |
| B23 | 23 External causes | none as a section | ABSENT |
| B24 | 24 Factors influencing health status | none as a section | ABSENT |
| B25 | 25 Special purpose codes | none | ABSENT |
| B26 | 26 Traditional medicine (supplementary chapter) | intl-postpartum and natural remedies (not coded) | NAME SOURCED (WHO classification page: supplementary chapter 'Traditional medicine conditions', optional, not for mortality reporting); number 26 not read; coverage PARTIAL |

## C. Next steps (Phase 1 close and Phase 2 entry)

1. Owner allows icd.who.int (and the chosen WHO or national classification); re-fetch; replace section B; record URL, date accessed, release version. Record the exact error if it fails again.
2. Owner decides the schema (OWNER_QUESTIONS.md item 2) before any record is written.
3. Owner decides whether pediatric-health and womens-health are merged or kept (item 3).
4. Measured coverage now exists for three indexes (section C, item 1 and research/COVERAGE_MEASURED.md), each with its own denominator. ICD-11 stays unmeasured until the full chapter list is fetched (D-021, D-029).

## D. Counts at this checkpoint (agent A, Phase 1 close; integrates agent B output)

Counts are real counts from the files on this branch. They are not coverage. Measured coverage is stated only as n of denominator in the status section and in research/COVERAGE_MEASURED.md.

| Item | Count | Where |
|---|---|---|
| Structure-scan files read line by line | 18 of 18 (womens-health 11, pediatric 3, translations 4) | research/audit/PHASE1_STRUCTURE_SCAN_READ.md, sections 1-18 |
| Mechanical checks run | 12 growth tables (sequence, order, monotonicity); 3 milestone tables (89, 70, 35 rows; domain match) | sections 12-13 |
| Safety register rows | 17 (S-1 to S-17) plus 15 proposed candidates (S-18 to S-29, S-31 to S-33; S-30 unused) | research/safety/SAFETY_AUDIT.md |
| Clinical review queue | 47 entries (CRQ-001 to CRQ-047); reviewers assigned 0 | research/governance/CLINICAL_REVIEW_QUEUE.md |
| Internal and cross-file contradictions recorded | 35 within-file (IC-01 to IC-35); 17 cross-file (XC-01 to XC-17) | research/governance/CORRECTION_NOTES.md |
| Source register | 25 entries; retrieved 0; citations validated 0 | research/sources/SOURCE_REGISTER.md |
| Unresolved register | UR-01 to UR-23 | research/governance/UNRESOLVED_REGISTER.md |
| Agent B condition records | 0 (batch 0 blocked; 11 hosts unreachable) | research/batches/B_SOURCE_ACCESS.md; research/batches/B_CHECKPOINT.md |
| Agent B traditional-medicine tier mapping | written (TIER_MAPPING.md); no records | research/records/traditional/TIER_MAPPING.md |
| Validator on records | "Records inspected: 0"; vacuous pass, labelled | research/CHECKPOINT_LATEST.md |

Translation entry sets (not a coverage measure): each of the four translations has 25 entry headings, but the sets differ. ja and fil cover the same 25 topics. de has no colic or international-postpartum entry and adds reflux and foreign-body entries. ko has no cry-cough, postpartum-mood or international-postpartum entry and adds reflux, foreign-body and sleep-training entries. The translations are not mirrors of each other or of the English file (MIGRATION_COORDINATION M-10).

Effect on the checklist categories in section A:
- A7 (neonatal and paediatric): the read confirms the translation coverage differences above; no new category added.
- A17 (emergency medicine) and A18 (pharmacology and toxicology): the read shows poison-centre coverage differs by country (CRQ-035) and red-flag wording conflicts in the same file (CRQ-032 to CRQ-034).
- A15 (mental and behavioural health): the read shows a perinatal crisis-pathway gap (CRQ-036) and screening cut-off conflicts (CRQ-031).
- No category changed status to PRESENT. Status changes need a classification fetch (section C, item 1).

## E. Integration of agent B output and ICD-11 attempt (2026-12-04)

- ICD-11 (section B above stays PROPOSED-UNSOURCED): no row replaced. The browser page https://icd.who.int/browse/2024-01/mms/en was fetched (HTTP 200, 20,887 bytes) but holds no chapter text; the chapter data loads from the API at id.who.int, which is not on the owner's list (the egress proxy refused it), and the API needs a bearer token. No token was requested or used. Result: ICD-11 chapters remain UNSOURCED. Owner item: .futureai/DECISIONS_AND_BLOCKED.md (D-021) and research/OWNER_QUESTIONS.md.
- Agent B records (committed, batches 1 to 4): 13 records (cardiovascular 4, respiratory 3, endocrine-metabolic 3, infectious-disease 3); 98 claims. research/records/mental-health (1 record, med-depression) is uncommitted at this run and is not counted.
- Agent B sources: 24 unique URLs (research/sources/CITATION_VALIDATION.md section 5): 24 HTTP 200; page dates confirmed for 13 of 24.
- Agent B contradictions: 3 recorded in UR-24 to UR-26 (one is a confirmed factual difference between two pages: atrial fibrillation age).
- Measured coverage: measured by tools/coverage_measure.py (research/COVERAGE_MEASURED.md; index pages fetched 2026-12-04; committed records at HEAD 1011b6b, 452 record files): NHS conditions A-Z 138 of 640 items cited by a record (150 of 640 with accepted aliases); WHO fact sheets 105 of 244 (107 of 244); MedlinePlus health topics 240 of 1005 (254 of 1005). ICD-11 not measured: four chapter names sourced, full chapter list not retrieved. The counts above are counts, not coverage.

## F. Second pass, 2026-12-04 (agent A; supersedes the ICD-11 status in sections B and E)

- ICD-11 chapter and block listing: NOT RETRIEVED. Section B stays PROPOSED-UNSOURCED. Nothing in section B was replaced, because no chapter or block list was actually fetched. Exact results are in research/sources/CITATION_VALIDATION.md section 6.4 (browser shells HTTP 200; id.who.int HTTP 401 without bearer token; icdcdn HTTP 000; API docs and token paths HTTP 404). No credential requested, no account created. Owner item D-021.
- Measured coverage: see the status section (n of denominator per index). The counts below are counts of files and records, not coverage.
- Agent B output (committed through batch 15): 50 records; 323 claims; 104 unique source URLs (all validated, section 7 of CITATION_VALIDATION.md: 90 with the recorded date visible on the page; 14 PubMed pages read through E-utilities). Evidence values across claims: insufficient 310, conflicting 8, traditional_only 3, known_harm 2.
- Records by system: research/INDEX.md "Records by system".
- Agent B mental-health batch: uncommitted at this checkpoint; not counted.

## G. ICD-11 via www.who.int and grading status, 2026-12-04 (agent A, coordinator gap 1 and 2)

- ICD-11 section B: four rows now carry a chapter NAME from a WHO page read (B4, B7, B17, B26). The other 21 rows stay PROPOSED-UNSOURCED. Chapter numbers in the table are not confirmed by any page read, except that WHO states core chapters are numbered 1 to 24.
- Full chapter listing: NOT RETRIEVED. Status: EXTERNALLY BLOCKED (owner decision D-021 and D-029). Details and each URL tried: research/sources/CITATION_VALIDATION.md section 8.
- Evidence grading: the 323 claims are audited in research/governance/EVIDENCE_GRADING_AUDIT.md. 308 insufficient (fallback, mandatory grading line), 10 conflicting (2 new), 3 traditional_only, 2 known_harm. Enum gap raised as M-12. Records are agent B's files; the line and the two value changes are applied by agent B (A-B.3).


## H. Phase 7 indexes, 2026-12-04 (agent A)

- Generated indexes: research/index/ (11 files). Generator tools/build_indexes.py; check tools/check_indexes.py. Check result at e01d7c4 records: OK (193 records; conditions 193; folders 193 entries; cross-references 28).
- Counts in this section are counts of record files, not coverage. Measured coverage is in the status section and research/COVERAGE_MEASURED.md (n of denominator per index).
