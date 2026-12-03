# CANONICAL MEDICAL COVERAGE CHECKLIST (Phase 1 draft)

## Status of this checklist

- Measured completeness: UNAVAILABLE. No recognised classification could be fetched, so no denominator exists. Counting directories or files is not coverage (governance/COVERAGE.md: "Never calculate completeness from directory counts").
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
| B4 | 04 Diseases of the immune system | food allergy, lupus (womens mental health mentions) | PARTIAL |
| B5 | 05 Endocrine, nutritional or metabolic | PCOS, menopause, GDM (obstetrics) | PARTIAL |
| B6 | 06 Mental, behavioural or neurodevelopmental | womens-mental-health; developmental milestones | PARTIAL |
| B7 | 07 Sleep-wake disorders | safe sleep (infant), not a sleep-disorder section | PARTIAL |
| B8 | 08 Diseases of the nervous system | none | ABSENT |
| B9 | 09 Diseases of the visual system | none | ABSENT |
| B10 | 10 Diseases of the ear | none (hearing screening mention) | ABSENT |
| B11 | 11 Diseases of the circulatory system | hypertension in pregnancy; CVD menopause | PARTIAL |
| B12 | 12 Diseases of the respiratory system | croup, cough (paediatric) | PARTIAL |
| B13 | 13 Diseases of the digestive system | infant GI (stool, vomiting, constipation, reflux, milk allergy) | PARTIAL |
| B14 | 14 Diseases of the skin | diaper rash, infant skin | PARTIAL |
| B15 | 15 Musculoskeletal or connective tissue | none | ABSENT |
| B16 | 16 Diseases of the genitourinary system | urogyn, uterine, ovarian, cervical | PARTIAL |
| B17 | 17 Conditions related to sexual health | none as a section | ABSENT |
| B18 | 18 Pregnancy, childbirth or puerperium | obstetrics, postpartum | PARTIAL |
| B19 | 19 Conditions originating in perinatal period | prematurity (Fenton, corrected age) | PARTIAL |
| B20 | 20 Developmental anomalies | Down syndrome (delays); Mullerian anomalies | PARTIAL |
| B21 | 21 Symptoms, signs or findings | red-flag sections | PARTIAL |
| B22 | 22 Injury, poisoning | child-safety reference, poison control | PARTIAL |
| B23 | 23 External causes | none as a section | ABSENT |
| B24 | 24 Factors influencing health status | none as a section | ABSENT |
| B25 | 25 Special purpose codes | none | ABSENT |
| B26 | 26 Traditional medicine (supplementary chapter) | intl-postpartum and natural remedies (not coded) | PARTIAL |

## C. Next steps (Phase 1 close and Phase 2 entry)

1. Owner allows icd.who.int (and the chosen WHO or national classification); re-fetch; replace section B; record URL, date accessed, release version. Record the exact error if it fails again.
2. Owner decides the schema (OWNER_QUESTIONS.md item 2) before any record is written.
3. Owner decides whether pediatric-health and womens-health are merged or kept (item 3).
4. Measured completeness stays UNAVAILABLE until a denominator (fetched classification) and a per-item record ID exist.
