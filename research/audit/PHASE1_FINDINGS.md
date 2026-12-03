# PHASE 1 FINDINGS - audit of existing content

Nothing here is a medical conclusion. Each item is a record of what the file says, where, and why it cannot be accepted as it stands. "Verify" means a qualified check against a primary source is needed; no check was done in this phase. Items are not corrected or deleted (owner brief: preserve existing research).

## 1. Duplicated and overlapping content

- D-1 README.md on main, womens-health and future/medical-governance: identical blob 0f346ac.
- D-2 pediatric-health/README.md root copy differs from main by one table cell (pediatric-health "Active" vs "Planned").
- D-3 Postpartum and perinatal content appears on womens-health (postpartum-mood.md, intl-postpartum.md, perinatal EPDS) and again in every translation (postpartum-depression-de/fil/ja/ko entries). The pediatric README says postpartum "lives on womens-health", so the translations duplicate it.
- D-4 Fever, cold, diaper rash, vomiting, cry and cough, dehydration, teething, stool colours, skin products and milk allergy each appear in English on pediatric-health and again in the de, fil, ja and ko translations. The translations are not mirrors: entries differ in wording and in some doses (see section 3).
- D-5 The EPDS appears as a full instrument in perinatal-screening-epds/README.md and its thresholds appear again in womens-mental-health/README.md (consistent, 10 and 13 cut-offs).
- D-6 Safe sleep appears in pediatric safe-sleep/, in home-environment-sleep.md, in the Child Safety Reference (sleep section), in womens-health intl-postpartum.md, and in the translations. The room-temperature advice differs between them (section 3).

## 2. Safety-critical text (flagged, not endorsed)

Ranked by risk. Each needs qualified clinical review before any use.

- S-1 (CRITICAL) constipation.md: juice (100% apple, pear or prune) recommended for babies over about one month. Contradicts the file's own "check before treating a baby under 1" line and advice against juice before 12 months.
- S-2 (CRITICAL) natural-remedies.md and the Filipino translation: eucalyptus oil recommended "outside the clothing" (fil). The English file says to avoid essential oils near infants.
- S-3 (CRITICAL) fever-basics.md and the German translation: ibuprofen from 3 months (de fever entry) against 6 months (English; German teething entry). The dose text itself is not given in the English file ("dose by weight"); no dose is verified here.
- S-4 (CRITICAL) immunization/README.md: the routine schedule omits HPV, MenACWY, Tdap at 11-12 years, and infant RSV immunisation; the COVID-19 rules are flagged by the file as needing a check; the stated verification is against the 2024-2025 schedule (superseded).
- S-5 (HIGH) safe-sleep/README.md: room-temperature table labels 70-72 F as "AAP recommended" while its own AAP note says 68-72 F; TOG breakpoints marked TODO: verify. A swaddle-type TOG row conflicts with AAP swaddling guidance once a baby can roll (verify).
- S-6 (HIGH) fever-basics.md: "fevers do NOT cause brain damage from infection (only above about 108 F)". Unsourced; verify.
- S-7 (HIGH) cry-cough.md: "any fever under 3 months = 911". Overstates the file's own threshold of calling the pediatrician; verify the wording.
- S-8 (HIGH) cold-congestion, translations de, fil, ko: OTC cough and cold medicines not under 6 years; the English file says under 4. Different age limits for the same warning.
- S-9 (HIGH) dehydration-signs.md: "at least 6 wet diapers a day" (English); fil says fewer than 4 is the threshold. Different warning thresholds.
- S-10 (HIGH) natural-remedies.md: honey 2-5 mL from age 1 for cough (dose UNVERIFIED; honey before 12 months is correctly warned against).
- S-11 (HIGH) womens-health obstetrics/README.md: MgSO4 loading and maintenance doses; labetalol threshold 150/100; dexamethasone 10 mg 12-hourly (the file itself says "evidence base contested"); aspirin 150 mg; antidote given as "calcium gluconate 10 mL of 10%" and "calcium gluconate 1 g IV" (same quantity, different wording). All UNVERIFIED.
- S-12 (HIGH) womens-health menstrual-disorders, ovarian-conditions, menopause, urogynecology: many drug doses (TXA, NSAIDs, norethisterone, MPA, letrozole, clomiphene, spironolactone, HRT, SSRIs/SNRIs, botulinum toxin). All UNVERIFIED.
- S-13 (HIGH) womens-mental-health: lithium prophylaxis from 34 weeks; citalopram and PPHN statement with risk figures. UNVERIFIED.
- S-14 (MEDIUM) well-child-visits: "universal dyslipidaemia screening at 4 years" (verify against AAP); "M-CHAT required at 18 months" (verify).
- S-15 (MEDIUM) child-safety-reference: sunscreen "no sunscreen on newborns; SPF over 6 months" is stricter than AAP nuance (verify).
- S-16 (MEDIUM) Feeding-volume tables in de and ko translations (ml per feed by age). UNVERIFIED; hyponatraemia warning in ko ("no plain water under 6 months") is consistent with common guidance (verify).
- S-17 (MEDIUM) Japanese two-month vaccine list (PCV13 or PCV15, Hib, HB, rotavirus): current Japanese schedule not checked.

## 3. Contradictions (within a file or between files)

- C-1 safe-sleep/README.md: 70-72 F "AAP recommended" vs own note 68-72 F.
- C-2 constipation.md: "check before treating a baby under 1" vs juice advice from one month.
- C-3 Ibuprofen age: English fever and teething 6 months; de fever entry 3 months; de teething entry 6 months (within de).
- C-4 OTC cough and cold: English 4 years; de, fil, ko 6 years.
- C-5 Dehydration threshold: English 6 wet diapers a day; fil under 4.
- C-6 Essential oils: English avoid; fil recommends eucalyptus outside clothing.
- C-7 Branch status: the pediatric-health branch's root README.md marks pediatric-health "Active"; main's README.md marks it "Planned". The two copies otherwise differ only in this cell.
- C-8 Verification claims: the root README says all content is consultant-level and medically verified; pediatric-health/README.md says content is "patient-education grade, not consultant-reviewed"; governance README says existing content is unverified.
- C-9 Immunization header: "VERIFIED 2026-05-11" against the 2024-2025 schedule, and a Red Book 2021 citation. Both are superseded; the stamp is not evidence.
- C-10 Endometriosis header: "FIGO/ASRM" classification authority, but the r-ASRM staging named in the same file is an AFS/ASRM system. Verify the attribution.
- C-11 Cervical screening: NICE NG12 cited (suspected-cancer guideline as believed; verify).
- C-12 Stool-colour files: Kasai window and "liver failure by age 2" claims are UNVERIFIED; the stool-colour README says HSV colour ranges are TODO.
- C-13 EPDS labelling: items 1 and 2 labelled "reverse-scored" while the option mapping gives 0 to the top option (verify with Cox 1987).

## 4. Unsupported claims (no source given, or no retrievable source)

- U-1 README.md (main, womens-health, governance copies): "All content peer-reviewed at consultant/attending-physician level"; "Every condition ... is medically verified"; "All information must be referenced to peer-reviewed sources". No review evidence exists in the repository. Recorded as unsupported. Not edited.
- U-2 womens-health/README.md and disease files: "Content accurate as of 2025", "All content evidence-based", "No fabricated medical information". No evidence.
- U-3 Statistics without sources: baby blues "up to ~75%"; postpartum depression "about 1 in 7"; postpartum psychosis "about 1 in 1,000"; CMPA "about 2.5% of children under 3"; baked-milk tolerance "~75%"; fibroid, ovarian and endometriosis prevalence figures; adenomyosis co-existence 20-30%.
- U-4 Source URLs listed on file level (AAP healthychildren.org, NHS, FDA, CDC, Mayo, Cleveland Clinic, Seattle Children's, KidsHealth, PMC, JOGNN, LLLI, CHOP, AAD, NEA): none retrieved in this phase. Listed as "cited, not checked".
- U-5 The "VERIFIED" and "Verified against" stamps inside data files (immunization) and the "Classification authority" lines are assertions by the export, not evidence.
- U-6 Claim-level source references are absent across womens-health and pediatric-health. Source lists are per file.

## 5. Outdated or doubtful guidance (dates shown in the files themselves)

- O-1 Immunization: 2024-2025 CDC schedule and 2021 Red Book (both superseded by later editions named in the sources, to verify). COVID-19 rules explicitly "evolve".
- O-2 Womens-health cited guidance: ACOG PB 168 (2016, reaffirmed 2022), ACOG PB 114 (2010, reaffirmed 2022), NICE NG73 (2017, updated 2024), ESHRE PCOS 2023. Currency to verify.
- O-3 Pediatric well-child: AAP Bright Futures 4th edition (2017) and "AAP Periodicity Schedule (2024)". Currency to verify.
- O-4 Pediatric safe-sleep: AAP 2022 policy cited; the file's TOG note says TODO. Verify against the current AAP policy.
- O-5 Food allergen introduction: NIAID 2010 guidance and LEAP 2015 cited with 2017 addendum; AAP 2019 statement cited. Verify currency.

## 6. Missing references and checks run

Missing references: per-claim source identifiers (none in womens-health or pediatric-health); DOIs for most cited guidelines; retrieval evidence for every URL (none retrieved); licence status for content exported from the GuardianNest app; reviewer identities (none; no review evidence).

### 6.1 Checks run on the research files (real output)

Check A - inventory completeness: every path in the three branches listed in PHASE1_INVENTORY.md, and every inventory path exists on its branch.
Check B - internal links in research/*.md and BLUEPRINT.md resolve to files that exist.
Check C - required fields present in state.json (project, data_mode, research_branch, current_phase, phase_1_status, next_action).

Output (python3 -I, script kept in the session scratchpad, not in the repository):

```
CHECK A: inventory rows parsed = 66
  origin/womens-health: tree=17 inventory=17 not_in_inventory=0 inventory_not_on_branch=0
  origin/pediatric-health: tree=39 inventory=39 not_in_inventory=0 inventory_not_on_branch=0
  origin/future/medical-governance: tree=10 inventory=10 not_in_inventory=0 inventory_not_on_branch=0
CHECK A RESULT: PASS
CHECK B: references checked=22 broken=0
CHECK B RESULT: PASS
CHECK C: required fields present: 7 of 7 missing= []
CHECK C RESULT: PASS
```

Scope of these checks: they prove the inventory matches the branch trees and that referenced files exist. They do NOT prove the audit's medical content is correct.

### 6.2 Not run

- tools/validate_records.py from future/medical-governance: it expects a records/ directory, which does not exist on that branch, so it has nothing to validate. The validator's own message is "No structured records; coverage and release readiness NOT established." Not run on this branch.
- ICD-11 and any WHO or national classification check: UNAVAILABLE (host not resolvable).
- Clinical verification of any claim: UNAVAILABLE (no clinician in this session; not in scope for Phase 1).
