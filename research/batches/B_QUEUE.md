# B_QUEUE - agent B work queue (built 2026-12-04 from the coverage checklist and the WHO index)

Written after the coordinator's message "Build your own next work queue now and keep going until it is empty".

## Inputs read

- research/COVERAGE_CHECKLIST.md (agent A): categories A1 to A28 and ICD-11 rows B1 to B26. Categories with 0 records in agent B's tree at the start of this queue: rare disease (A12), adult general (A9), anatomy and physiology (A1, no record type in the brief's list; not created here, see Notes), and the new required categories listed below.
- WHO top 10 causes of death, fetched 2026-12-04 from https://www.who.int/news-room/fact-sheets/detail/the-top-10-causes-of-death (HTTP 200; page dated 2 October 2026 on the page). Order used for this queue: ischaemic heart disease (1st, 16% of deaths in 2023), stroke (2nd), COPD (3rd), lower respiratory infections (4th), Alzheimer disease and other dementias (5th), diabetes (6th), tracheal, bronchus and lung cancers (7th), kidney diseases (9th; rose 86% from 2000 to 2023). The page also states that HIV and AIDS moved from 7th in 2000 to 22nd in 2023.
- WHO fact-sheet index, fetched 2026-12-04 from https://www.who.int/news-room/fact-sheets (HTTP 200; 243 detail links). Used for the topics that have a WHO fact sheet.
- Probes of NICE, WHO and NHS candidate pages on 2026-12-04 (all HTTP 200 unless stated in the batch log).

## Known fetch gaps (exact)

- NHS: https://www.nhs.uk/conditions/down-s-syndrome/ returned HTTP 404; choking, abdominal-pain-in-adults, urticaria, typhoid, lewy-body-dementia, palliative-care, advance-decisions-and-advance-care-planning, drug-addiction, breast-screening-mammograms, rare-diseases, vitamin-d-deficiency, skin-cancer-melanoma, kidney-failure, periodontitis, anaemia, hypothyroidism, neonatal-jaundice, melanoma, skin-cancer returned HTTP 404 (alternative slugs in the batch log when used).
- WHO: no fact sheet in the index for haemophilia, thalassaemia, Down syndrome, cystic fibrosis, leukaemia, traditional medicine, rare diseases, neglected tropical diseases (as a single page). Alternatives are named per record.

## Queue (ordered by WHO burden, then the brief's categories). Batch sizes 5 to 8.

### Wave A: WHO top 10 causes, then major infectious burden

| Q | Folder | Slug | Topic | Primary authorities |
|---|---|---|---|---|
| A1 | cardiovascular | acute-coronary-syndromes | heart attack and ACS (ischaemic heart disease, rank 1) | NICE NG185; WHO heart-attack fact sheet; NHS heart-attack |
| A2 | cardiovascular | stroke-and-tia | stroke and TIA (rank 2) | NICE NG128; WHO stroke fact sheet; NHS stroke |
| A3 | cardiovascular | cvd-prevention-risk-assessment | CVD risk assessment and lipid modification | NICE NG238; NHS heart failure page (not used for this record) |
| A4 | respiratory | pulmonary-embolism | pulmonary embolism | NICE NG158 |
| A5 | respiratory | bronchiectasis | bronchiectasis | NHS bronchiectasis |
| A6 | adolescent-paediatric | bronchiolitis-children | lower respiratory infection in infants (rank 4 category) | NICE NG9; NHS bronchiolitis |
| A7 | neurological | alzheimers-disease | Alzheimer disease (rank 5 category) | NHS Alzheimer's disease; NICE NG97 |
| A8 | geriatric | vascular-dementia | vascular dementia | NHS vascular dementia; NICE NG97 |
| A9 | endocrine-metabolic | obesity-adults | obesity in adults (diabetes and CVD risk, rank 6) | NICE NG246; WHO obesity and overweight |
| A10 | renal-urological | acute-kidney-injury | acute kidney injury (kidney diseases, rank 9) | NICE NG148; NHS acute kidney injury; WHO kidney disease |
| A11 | oncology | lung-cancer | lung cancer (rank 7 category) | NICE NG122; WHO lung cancer; NHS lung cancer |
| A12 | infectious-disease | hiv | HIV and AIDS (rank 22 in 2023, down from 7 in 2000) | WHO HIV and AIDS; NHS HIV and AIDS |
| A13 | infectious-disease | malaria | malaria | WHO malaria; NHS malaria |
| A14 | infectious-disease | hepatitis-b | hepatitis B | WHO hepatitis B; NHS hepatitis B |
| A15 | infectious-disease | hepatitis-c | hepatitis C | WHO hepatitis C; NHS hepatitis C |
| A16 | infectious-disease | sexually-transmitted-infections | STIs | WHO STIs; NHS STIs |
| A17 | infectious-disease | covid-19 | COVID-19 (14th in 2023 per the WHO top-10 page) | WHO COVID-19; NHS COVID-19 |
| A18 | infectious-disease | dengue | dengue | WHO dengue; NHS dengue |
| A19 | infectious-disease | lyme-disease | Lyme disease | NICE NG95; NHS Lyme disease (probe pending) |
| A20 | infectious-disease | neglected-tropical-diseases | neglected tropical diseases overview | WHO NTD page (probe pending); WHO trachoma; WHO rabies |
| A21 | immunisation | vaccine-preventable-diseases-overview | vaccine-preventable diseases and coverage | WHO immunization coverage; NHS vaccinations |
| A22 | infectious-disease | meningitis | meningitis (vaccine-preventable) | WHO meningitis; NHS meningitis |
| A23 | infectious-disease | rabies | rabies | WHO rabies; NHS rabies |
| A24 | infectious-disease | whooping-cough | whooping cough (pertussis) | NHS whooping cough |

### Wave B: maternal, neonatal, child, congenital and genetic

| Q | Folder | Slug | Topic | Primary authorities |
|---|---|---|---|---|
| B1 | reproductive-maternal-neonatal | gestational-diabetes | gestational diabetes | NICE NG3; NHS gestational diabetes |
| B2 | reproductive-maternal-neonatal | antenatal-care | antenatal care | NICE NG201 |
| B3 | reproductive-maternal-neonatal | postnatal-care | postnatal care | NICE NG194 |
| B4 | womens-health | infertility | infertility | NICE CG156; NHS infertility |
| B5 | womens-health | polycystic-ovary-syndrome | PCOS | NHS PMOS page; WHO PCOS |
| B6 | adolescent-paediatric | neonatal-jaundice | neonatal jaundice | NHS jaundice in babies |
| B7 | adolescent-paediatric | child-mortality-under-5 | child mortality under 5 | WHO child mortality under 5 years |
| B8 | nutrition | infant-young-child-feeding | infant and young child feeding | WHO infant and young child feeding |
| B9 | congenital-genetic (new folder) | down-syndrome | Down syndrome | NHS Down's syndrome (alternative slug, see batch log) |
| B10 | congenital-genetic | cystic-fibrosis | cystic fibrosis | NHS cystic fibrosis |
| B11 | congenital-genetic | haemophilia | haemophilia | NHS haemophilia |
| B12 | congenital-genetic | thalassaemia | thalassaemia | NHS thalassaemia |
| B13 | rare-disease (new folder) | rare-diseases-overview | rare diseases overview | NHS rare conditions (probe pending) |

### Wave C: cancers beyond those done

| Q | Folder | Slug | Topic | Primary authorities |
|---|---|---|---|---|
| C1 | oncology | cervical-cancer | cervical cancer | WHO cervical cancer; NHS cervical cancer; NICE NG12 |
| C2 | oncology | melanoma-skin-cancer | melanoma (skin cancer) | NICE NG14; NHS melanoma skin cancer; WHO ultraviolet radiation |
| C3 | haematology | leukaemia-chronic-lymphocytic | leukaemia (chronic lymphocytic leukaemia) | NHS chronic lymphocytic leukaemia (other leukaemia types: probe pending) |

### Wave D: mental and behavioural conditions

| Q | Folder | Slug | Topic | Primary authorities |
|---|---|---|---|---|
| D1 | mental-health | bipolar-disorder | bipolar disorder | NICE CG185; WHO bipolar disorder; NHS bipolar disorder |
| D2 | mental-health | schizophrenia | schizophrenia | NICE CG178; WHO schizophrenia; NHS schizophrenia |
| D3 | mental-health | ptsd | post-traumatic stress disorder | NICE NG116; NHS PTSD |
| D4 | mental-health | eating-disorders | eating disorders | NICE NG69; NHS eating disorders |
| D5 | mental-health | suicide-prevention-overview | suicide and self-harm prevention overview | WHO suicide; NICE NG105; NICE NG225; NHS self-harm |
| D6 | mental-health | alcohol-use-disorders | alcohol-use disorder (substance use) | NICE CG115; WHO alcohol; NHS alcohol-use disorder |
| D7 | mental-health | tobacco-use | tobacco and nicotine (substance use) | WHO tobacco and nicotine; NICE PH5 (smoking, not used for claims unless read) |
| D8 | mental-health | obsessive-compulsive-disorder | OCD | NHS OCD |

### Wave E: neurological

| Q | Folder | Slug | Topic | Primary authorities |
|---|---|---|---|---|
| E1 | neurological | multiple-sclerosis | multiple sclerosis | NICE NG220; WHO multiple sclerosis; NHS multiple sclerosis |
| E2 | neurological | headache-disorders | headache disorders and migraine (headache) | NICE CG150; WHO headache disorders; NHS headaches |

### Wave F: emergency conditions and injury

| Q | Folder | Slug | Topic | Primary authorities |
|---|---|---|---|---|
| F1 | emergency-poisoning | burns | burns | WHO burns; NHS burns and scalds |
| F2 | emergency-poisoning | drowning | drowning | WHO drowning |
| F3 | emergency-poisoning | snakebite-envenoming | snakebite envenoming | WHO snakebite envenoming |
| F4 | emergency-poisoning | road-traffic-injuries | road traffic injuries | WHO road traffic injuries |
| F5 | emergency-poisoning | choking | choking (first aid) | NHS choking (alternative slug, probe pending) |

### Wave G: nutrition, preventive, environmental, palliative, global and traditional, symptoms

| Q | Folder | Slug | Topic | Primary authorities |
|---|---|---|---|---|
| G1 | nutrition | malnutrition | malnutrition | WHO malnutrition |
| G2 | nutrition | iron-deficiency-anaemia-adults | iron deficiency anaemia in adults | NHS iron deficiency anaemia |
| G3 | endocrine-metabolic | hypothyroidism | hypothyroidism | NICE NG145; NHS underactive thyroid |
| G4 | preventive | cervical-screening | cervical screening | NHS cervical screening; WHO cervical cancer |
| G5 | preventive | bowel-cancer-screening | bowel cancer screening | NHS bowel cancer screening |
| G6 | preventive | nhs-health-check | NHS Health Check | NHS NHS Health Check |
| G7 | environmental-occupational | lead-poisoning | lead poisoning | WHO lead poisoning and health |
| G8 | environmental-occupational | household-air-pollution | household air pollution | WHO household air pollution |
| G9 | environmental-occupational | asbestos-related-disease | asbestos | WHO asbestos |
| G10 | palliative-care | palliative-care-overview | palliative care overview | WHO palliative care (probe pending) |
| G11 | traditional | traditional-medicine-who-overview | global traditional medicine | WHO traditional medicine (probe pending) |
| G12 | traditional | female-genital-mutilation | FGM (harmful practice) | WHO female genital mutilation |
| G13 | traditional | herbal-medicines-safety | herbal medicines: safety and interactions | NHS herbal medicines and complementary therapies |
| G14 | symptoms (new folder) | chest-pain | chest pain (symptom) | NICE CG95; NHS chest pain |
| G15 | symptoms | headache-red-flags | headache (symptom red flags) | NICE CG150; NHS headaches |
| G16 | symptoms | fever-adults | fever in adults | NHS high temperature in adults |
| G17 | symptoms | abdominal-pain-adults | abdominal pain in adults | NHS stomach ache (alternative slug) |
| G18 | symptoms | cough | cough (symptom) | NHS cough |

## Notes

- Anatomy and physiology (A1) has no WHO or NICE guideline source; it is not drafted in this queue. Where a claim would be anatomical, the record would have to cite a textbook or a licensed reference that is not on an allowed host; no such source is recorded here.
- Pharmacology and toxicology (A18): drug-dose claims are written only from a page that states the dose (none is planned in the first pass). The BNF (bnf.nice.org.uk) is probed in a later batch if it is reachable.
- Symptom pages (wave G) overlap with condition records: each symptom record cites only the sentences that are about the symptom, and links to the condition record by id in its claim text.
- Batch logs: research/batches/B_QUEUE_1.md onward, one per batch.
