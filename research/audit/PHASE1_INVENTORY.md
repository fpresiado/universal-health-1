# PHASE 1 INVENTORY - every file on every remote branch

Read-only inventory. Nothing deleted. Branch heads as fetched by name on 2026-12-03:
- womens-health = 46d24c2 (3 commits; tip "Add postpartum knowledge entries and EPDS screening instrument (from GuardianNest app)")
- pediatric-health = 5ca8ade (tip "Add pediatric-health branch content exported from GuardianNest app")
- future/medical-governance = f65003b (10 commits total; tip "Add governance/COVERAGE.md")
- main = f5fe7eb (README.md only)

Status key: CONTENT = medical or patient-education text; INDEX = index or stub with links only; POLICY = governance text or schema; UNREVIEWED = no clinician review evidence in file or repository. Every file: UNVERIFIED for claims unless stated otherwise (see PHASE1_FINDINGS.md).

Scope of reading: "full" = read in full line by line. "structure+scan" = all headings read, plus every line matching dose, threshold, timing or statistic patterns; the remaining prose was not read line by line. "full (stub)" = read in full, index only.

## Branch womens-health (17 files)

| # | Path | Bytes | Status | Scope of reading | Notes |
|---|---|---|---|---|---|
| 1 | README.md | 2978 | POLICY/OVERVIEW | full | Identical blob to main README.md (0f346ac). Claims "medically verified"-style language. |
| 2 | womens-health/README.md | 2813 | CONTENT (overview) | full | Division table; lists classifications (FIGO, ICD-11, DSM-5-TR, ESHRE, ACOG, NICE). Says "All content evidence-based" with no evidence. |
| 3 | womens-health/breast-medicine/README.md | 18953 | CONTENT | structure+scan | 12 sections (benign, malignant, BRCA, screening). "Content accurate as of 2025" unverified. Dose lines: evening primrose 240-320 mg, tamoxifen 10 mg/day. |
| 4 | womens-health/gynecologic-oncology/README.md | 22201 | CONTENT | structure+scan | Endometrial, ovarian, cervical, vulvar, vaginal, GTD. FIGO 2023 / 2014 / 2018 / 2021 staging named. "accurate as of 2025" unverified. |
| 5 | womens-health/gynecology/cervical-conditions/README.md | 30909 | CONTENT | structure+scan | CIN, polyps, cancer summary, screening by NHS, ACOG, ASCCP, Australia. NICE NG12 cited for screening (suspected mis-citation, N-008). ICD-11 codes like XH5EV3 unverified. |
| 6 | womens-health/gynecology/endometriosis/README.md | 29916 | CONTENT | structure+scan | ESHRE 2022, ACOG PB 114, NICE NG73. Header says "FIGO/ASRM" but r-ASRM is an AFS/ASRM classification. Adenomyosis co-existence 20-30% unsourced. |
| 7 | womens-health/gynecology/ovarian-conditions/README.md | 29943 | CONTENT | structure+scan | PCOS thresholds (ESHRE 2023 AFC >= 20 or volume >= 10 mL), letrozole 2.5-7.5 mg, clomiphene 50-150 mg, spironolactone 25-100 mg, MPA 10 mg x 10 days, cyproterone 2 mg. All UNVERIFIED dose text. |
| 8 | womens-health/gynecology/uterine-conditions/README.md | 31927 | CONTENT | structure+scan | Fibroids (FIGO PALM-COEIN), adenomyosis, polyps, EH/EIN (WHO 2014), Asherman, Mullerian anomalies. LNG-IUD 52 mg, dienogest 2 mg, GnRH agonist. UNVERIFIED. |
| 9 | womens-health/menopause-medicine/README.md | 32772 | CONTENT | structure+scan | HRT regimens and doses (patches 25-100 mcg, Estring 7.5 mcg/day), SSRI/SNRI doses (venlafaxine 37.5-75 mg, paroxetine 7.5-20 mg), denosumab, FSH > 30 IU/L threshold, "HRT does not increase CVD if started < 60" claim. UNVERIFIED. |
| 10 | womens-health/obstetrics/README.md | 36829 | CONTENT (high risk) | structure+scan | 20 conditions (hyperemesis, pre-eclampsia, eclampsia, HELLP, GDM, PPH, puerperal sepsis, VTE). MgSO4 4 g load and 1-2 g/h maintenance; labetalol at BP >= 150/100; dexamethasone 10 mg 12-hourly (file itself says contested); aspirin 150 mg. Dose text UNVERIFIED. Antidote wording conflict (N-009). |
| 11 | womens-health/obstetrics/postpartum/README.md | 552 | INDEX | full (stub) | Links two entries; lists US crisis lines (988, 1-833-852-6262, PSI 1-800-944-4773, Poison Control 1-800-222-1222). US numbers only. |
| 12 | womens-health/obstetrics/postpartum/intl-postpartum.md | 2071 | CONTENT (patient education) | full | Korea, Japan, Mexico practices. Provenance: exported from GuardianNest app. Claims miyeok-guk "very high iodine"; bed-sharing conflicts with AAP; cites PMC, JOGNN and AAP 2022 URLs, none retrieved. |
| 13 | womens-health/obstetrics/postpartum/postpartum-mood.md | 2030 | CONTENT (patient education) | full | Statistics "baby blues up to ~75%", "PPD about 1 in 7", "postpartum psychosis ~1 in 1,000" UNVERIFIED. US resources. Provenance: GuardianNest. |
| 14 | womens-health/reproductive-endocrinology/menstrual-disorders/README.md | 23530 | CONTENT | structure+scan | FIGO PALM-COEIN AUB; HMB treatments (TXA 1 g TDS-QDS, mefenamic 500 mg TDS, ibuprofen 400 mg TDS, norethisterone 5 mg TDS, MPA 150 mg IM); PMDD; postmenopausal bleeding 2WW rule. UNVERIFIED doses. |
| 15 | womens-health/urogynecology/README.md | 26014 | CONTENT | structure+scan | POP (POP-Q), SUI, OAB, mixed UI, fistula, IC/BPS, rUTI. Botulinum toxin 100/200 units; NICE NG123 cited. UNVERIFIED. |
| 16 | womens-health/womens-mental-health/README.md | 23002 | CONTENT | structure+scan | Perinatal anxiety, depression, postpartum psychosis, PMDD, PTSD, eating disorders, menopause depression, lupus, somatic. EPDS thresholds 10/13; NICE CG192 timing; lithium prophylaxis from 34 weeks ("Austin 2016" unsourced). UNVERIFIED. |
| 17 | womens-health/womens-mental-health/perinatal-screening-epds/README.md | 5201 | CONTENT (screening instrument) | full | Full 10-item EPDS text and scoring. "Reverse-scored" label for items 1 and 2 conflicts with the option mapping (N-011). Crisis text 988, 741741 (US). Licence and "public domain" claim UNVERIFIED. |

## Branch pediatric-health (39 files)

| # | Path | Bytes | Status | Scope of reading | Notes |
|---|---|---|---|---|---|
| 18 | README.md | 2977 | POLICY/OVERVIEW | full | Differs from main README.md by one cell: pediatric-health marked "Active" (main: "Planned") (N-013). |
| 19 | pediatric-health/README.md | 2484 | CONTENT (index + provenance) | full | States content is "patient-education grade, not consultant-reviewed"; says triage rules, wake windows and about 1,000 inline screen texts were NOT exported. Contradicts the root README claim. |
| 20 | allergy-immunology/food-allergens/README.md | 7394 | CONTENT | full | FDA top 9, introduction windows, LEAP/NIAID peanut advice, FPIES signs. "Baked milk tolerated by ~75%" UNVERIFIED. Advice to introduce early (4-6 months) reflects NIAID/AAP as cited, verify. |
| 21 | allergy-immunology/milk-allergy-and-intolerance/README.md | 128 | INDEX | full (stub) | Index only. |
| 22 | allergy-immunology/milk-allergy-and-intolerance/lactose-vs-cmpa.md | 1858 | CONTENT | full | Lactose vs CMPA. "CMPA ~2.5% of children under 3" UNVERIFIED. Advice not to change formula without clinician: sound. |
| 23 | dermatology/README.md | 165 | INDEX | full (stub) | Index only. |
| 24 | dermatology/baby-skin-products.md | 1837 | CONTENT | full | Bathing 3x/week, soak and seal, avoid fragrance. Consistent with sources cited (AAD, NEA, AAP) which were NOT retrieved. |
| 25 | dermatology/diaper-rash.md | 2209 | CONTENT | full | Barrier care, yeast red flags, prescription antifungal. Cited sources NOT retrieved. |
| 26 | gastroenterology/stool-and-bowel/README.md | 178 | INDEX | full (stub) | Index only. |
| 27 | gastroenterology/stool-and-bowel/constipation.md | 2502 | CONTENT (UNSAFE) | full | Recommends 100% apple, pear or prune juice for babies over ~1 month and prune/pear purees. Contradicts "check before treating a baby under 1" in the same file and conflicts with AAP advice against juice before 12 months (N-007). |
| 28 | gastroenterology/stool-and-bowel/stool-colors.md | 2168 | CONTENT | full | Stool colour norms; biliary atresia warning; "liver failure by age 2" UNVERIFIED. |
| 29 | gastroenterology/stool-color/README.md | 4690 | CONTENT | full | Colour table; biliary atresia (Narkewicz 2019 cited); Kasai window 60-90 days UNVERIFIED. Source says HSV ranges are TODO. |
| 30 | gastroenterology/vomiting-and-reflux/README.md | 113 | INDEX | full (stub) | Index only. |
| 31 | gastroenterology/vomiting-and-reflux/vomit-spitup.md | 1958 | CONTENT | full | Green or bloody vomit = urgent; pyloric stenosis; dehydration signs. Consistent with cited AAP pages (not retrieved). |
| 32 | general-pediatrics/common-illness/README.md | 159 | INDEX | full (stub) | Index only. |
| 33 | general-pediatrics/common-illness/cold-congestion.md | 2494 | CONTENT | full | OTC cough/cold not under 4 years; honey not under 12 months; acetaminophen over 3 months; ibuprofen over 6 months. Translations (de, fil, ko) give 6 years (N-002). |
| 34 | general-pediatrics/common-illness/dehydration-signs.md | 2281 | CONTENT | full | "At least 6 wet diapers a day". Filipino translation says fewer than 4 is the threshold (conflict, N-002). |
| 35 | general-pediatrics/cry-and-cough/README.md | 91 | INDEX | full (stub) | Index only. |
| 36 | general-pediatrics/cry-and-cough/cry-cough.md | 2474 | CONTENT | full | Colic rule of 3s; 5 S's including swaddle (swaddling conflicts with AAP advice once rolling; verify); cough types; "any fever under 3 months = call 911" overstates the guidance (verify). |
| 37 | general-pediatrics/fever/README.md | 79 | INDEX | full (stub) | Index only. |
| 38 | general-pediatrics/fever/fever-basics.md | 2230 | CONTENT (safety-critical) | full | Thresholds 100.4 F under 3 months (emergency), 101 F at 3-6 months, 103 F over 6 months. "Fevers do NOT cause brain damage (only above ~108 F)" unsourced and questionable (verify). Dosing "by weight" without doses. German translation gives ibuprofen from 3 months (N-002). |
| 39 | general-pediatrics/home-remedies/README.md | 120 | INDEX | full (stub) | Index only. |
| 40 | general-pediatrics/home-remedies/natural-remedies.md | 2255 | CONTENT (safety-critical) | full | Honey 2-5 mL from age 1 (dose UNVERIFIED); essential-oil and menthol warnings; benzocaine under 2 avoided; Filipino translation recommends eucalyptus oil outside clothing (conflict, N-002). |
| 41 | growth-and-development/growth-standards/README.md | 16446 | CONTENT (numeric data) | structure+scan | WHO 2006 0-24 months (weight, length, head circumference, -2SD to +2SD) and Fenton 2013 preterm 22-50 weeks. Transcribed tables; no spot-check evidence (S004, N-010). |
| 42 | growth-and-development/developmental-milestones/README.md | 16783 | CONTENT | structure+scan | CDC milestones (89 entries), corrected-age table, Down syndrome delay table. Claims about atlantoaxial evaluation and hearing loss rate UNVERIFIED. |
| 43 | injury-prevention/child-safety-reference/README.md | 18279 | CONTENT | structure+scan | Choking, burns, falls, water, poison, sleep, car seat, first aid. Sunscreen "no sunscreen under 6 months" is stricter than AAP nuance (verify). Car seat stage ages UNVERIFIED. |
| 44 | injury-prevention/safe-sleep/README.md | 2424 | CONTENT (safety-critical) | full | TOG and room temperature table: 70-72 F labelled "AAP recommended" conflicts with file's own AAP note of 68-72 F (N-006). File says "TODO: verify TOG breakpoints". Swaddle-type TOG rows (verify). |
| 45 | injury-prevention/safe-sleep/home-environment-sleep.md | 1973 | CONTENT (safety-critical) | full | Back to sleep, firm flat surface, room-share without bed-share, nothing in crib. "Room-share ideally 6 months" and humidity 30-50% UNVERIFIED. UK 16-20 C unverified. |
| 46 | nutrition-and-lactation/lactation/README.md | 90 | INDEX | full (stub) | Index only. |
| 47 | nutrition-and-lactation/lactation/milk-supply.md | 1982 | CONTENT | full | Demand supply, 8-12 feeds/day first month, galactagogues not recommended, domperidone not FDA approved. Consistent with cited LLLI/AAP pages (not retrieved). |
| 48 | pediatric-dentistry/primary-dentition/README.md | 3246 | CONTENT (data table) | full | 20 primary teeth, ADA universal letters A-T, eruption and shed months. Values UNVERIFIED against AAPD/ADA. |
| 49 | pediatric-dentistry/teething/README.md | 85 | INDEX | full (stub) | Index only. |
| 50 | pediatric-dentistry/teething/teething.md | 2444 | CONTENT | full | Benzocaine avoided under 2; amber necklaces; fever not from teething; ibuprofen over 6 months. Consistent with cited FDA/AAP pages (not retrieved). |
| 51 | preventive-care/immunization/README.md | 7300 | CONTENT (SAFETY-CRITICAL, OUTDATED) | full | 31 routine dose entries; catch-up intervals; header "VERIFIED 2026-05-11" against the 2024-2025 CDC schedule (superseded). Red Book 2021 (31st ed.) cited (superseded). Omits HPV, MenACWY, Tdap (11-12 years), infant RSV (N-005). COVID-19 rules flagged by the file as needing check. |
| 52 | preventive-care/well-child-visits/README.md | 6695 | CONTENT | full | AAP Bright Futures schedule by visit, 3 days to 9 years. "Universal dyslipidaemia screening at 4 years" UNVERIFIED (AAP guidance as commonly cited uses 9-11 and 17-21 years; verify). M-CHAT at 18 months "required" UNVERIFIED. |
| 53 | translations/de/README.md | 52147 | CONTENT (translation, not clinically reviewed) | structure+scan | 31 headings, about 25 entries. Emergency numbers 112, 030 19240, 116 117 (verify). Internal conflict: fever entry ibuprofen from 3 months vs teething entry from 6 months (N-002). Cough and cold under 6 years (conflict). Feeding volumes table (ml per feed) UNVERIFIED. |
| 54 | translations/fil/README.md | 58243 | CONTENT (translation, not clinically reviewed) | structure+scan | 31 headings. Emergency 911, DOH 1555, NCMH 1553 (verify). Wet-diaper threshold below 4 (conflict with English 6). Cough and cold under 6 years (conflict). Eucalyptus oil outside clothing (conflict, safety). |
| 55 | translations/ja/README.md | 58061 | CONTENT (translation, not clinically reviewed) | structure+scan | 30 headings. Header: "Japanese Knowledge Base for Oracle+REM RAG System" (data-flow question, open item 6). Two-month vaccine list (Hib, PCV13 or PCV15, HB, rotavirus) UNVERIFIED against current Japanese schedule. |
| 56 | translations/ko/README.md | 51189 | CONTENT (translation, not clinically reviewed) | structure+scan | 31 headings. Emergency 119, 1339, 1588-1500 (verify). Cough and cold under 6 years (conflict). Feeding volumes UNVERIFIED. |

## Branch future/medical-governance (10 files)

| # | Path | Bytes | Status | Scope of reading | Notes |
|---|---|---|---|---|---|
| 57 | README.md | 2978 | POLICY | full | Identical to main README.md (0f346ac). Still carries "medically verified" wording (N-004). |
| 58 | CONTRIBUTING.md | 513 | POLICY | full | Separate research branch and PR; never claim clinician approval without documented review; no patient information. |
| 59 | governance/README.md | 1689 | POLICY | full | "Status: proposed; not clinical approval." Ownership split; release gates (research, source checked, clinical review, qualified review, safety test, release approval). |
| 60 | governance/COVERAGE.md | 779 | POLICY (register) | full | Coverage status per domain: women's health and pediatrics "existing branch; review required"; others "inventory required". No measured completeness. |
| 61 | governance/MIGRATION.md | 704 | POLICY | full | Migration protocol; "No migration has yet been verified." Its change history since 5700c41 was not compared in this phase. |
| 62 | governance/RELEASE.md | 599 | POLICY | full | Default deny for approved retrieval; drafts and legacy isolated; release manifests pin record hashes; no patient data. |
| 63 | governance/SAFETY-QUEUE.md | 901 | POLICY (queue) | full | S001 to S008 open queue (fever, safe sleep, immunisation, growth charts, endometriosis, urogynecology, medication, translations). No clinical approval implied. |
| 64 | requirements-validation.txt | 27 | TOOL CONFIG | full | Pins jsonschema[format]==4.25.1. |
| 65 | schemas/medical-record.schema.json | 3898 | SCHEMA (PROPOSED) | full | JSON Schema 2020-12. Required: id, title, status, claims, sources. Status enum draft, source_checked, clinical_review_required, clinically_reviewed, safety_tested, approved. Review object required when status is clinically_reviewed, safety_tested or approved. Not adopted (owner decision). |
| 66 | tools/validate_records.py | 1994 | TOOL | full | Structural validator. Blocks advanced review states with "until independent approval verification is implemented". Expects records/ directory (absent). Not run here (no records). |

## Totals

- Files inventoried: 66 (womens-health 17, pediatric-health 39, future/medical-governance 10).
- Index or stub READMEs: 11 (10 on pediatric-health, 1 on womens-health).
- Files read in full: all governance files, all pediatric small files, womens-health small files (rows 2, 11, 12, 13, 17, and the postpartum index).
- Files read by structure plus scan: rows 3-10, 14-16, 41-43, 53-56 (the large disease and translation files). These are the largest files; a line-by-line read of them was not done in this phase and is listed as remaining work.
- Files deleted: 0. Files modified on any remote branch: 0.
