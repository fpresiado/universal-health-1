# Phase 1 leftovers: line-by-line read of the 18 structure-scan files (agent A)

Purpose: close the gap from PHASE1_INVENTORY.md, where these files were read by structure and by dose, threshold and timing scans only. This is a read of what each file says, with the lines that need a source or a clinical review. Nothing here is a medical conclusion. No file is edited. No claim is verified: no source host was reachable (research/sources/SOURCE_REGISTER.md).

Method per file: every line read (cat -n from the branch blob via git show). Findings listed by line number. Categories: UNSOURCED (figure or claim with no source), UNVERIFIED-DOSE (a dose, threshold or age), INTERNAL-CONFLICT (the same file contradicts itself), STALE (a date or edition that is out of date by the file's own statement), CODE (an ICD code that cannot be checked without the classification).

Status: each file marked "read" when all lines were read in this session. Files are added to this record one at a time.

---

## 1. womens-health/breast-medicine/README.md (310 lines) - read

- L3 "Content accurate as of 2025" and the source list at L310: UNSOURCED currency claim. STALE relative to 2026-12-04.
- L11, L15-16, L36, L52, L67, L70, L74, L132, L139-145, L183, L196, L267, L270-273, L277, L283-285, L305, L306: numeric prevalence, risk ratios and percentages with no source (UNSOURCED). Examples: fibroadenoma "~69%" of masses; "85% find reassurance helpful" (L74); cyclical "~67%" and "resolves in ~30% within 3 months" (L70); DCIS "~20-25%" (L183); "~8-10x" LCIS risk (L196); BRCA lifetime risks 72%, 44%, 69%, 17%, 40%, 7% (L270-273); PALB2 53%, ATM 30%, CHEK2 25% (L283-285); RRM "~95%" (L277); MRI sensitivity "71-100%" (L306).
- L21, L30, L46, L82, L101, L192: ICD-11 codes (XH7YX2, FB91.0, FB91.1, FB91.10, 2E65.0) cannot be checked (CODE; classification not fetched).
- L26: "lesions under 3 cm in women under 35 ... USS at 6 months, then annual x2": management instruction, UNVERIFIED-DOSE/clinical. Flag for review.
- L44, L76: evening primrose oil "240-320 mg/day" and "first-line in NICE due to safety": UNVERIFIED-DOSE; the NICE safety claim is UNSOURCED.
- L78: tamoxifen "10 mg/day" for severe mastalgia, "off-label" (L44): UNVERIFIED-DOSE.
- L99: cabergoline described as "dopamine agonist of choice": UNSOURCED clinical claim.
- L166-170: Nottingham grade score bands: UNVERIFIED (not checked against the source).
- L187: "2 mm widely accepted as clear" margin: UNVERIFIED clinical threshold.
- L188: "whole breast radiotherapy ... reduces ipsilateral recurrence by ~50%": UNSOURCED figure.
- L190: tamoxifen "5 years" for DCIS (NSABP B-24) cited by trial name only: UNVERIFIED.
- L215: whole breast RT "40-42.5 Gy in 15 fractions ... 50 Gy/25#": UNVERIFIED-DOSE (radiotherapy schedule). Add to CRQ review list (dose class).
- L230: tamoxifen "5-10 years" and "ovarian suppression + AI (SOFT/TEXT)": UNVERIFIED.
- L236: trastuzumab "12 months adjuvant": UNVERIFIED-DOSE (duration).
- L250: atezolizumab "FDA approval later withdrawn": STALE-risk regulatory claim; not verified against FDA.
- L253: sacituzumab "doubled PFS" (ASCENT): UNVERIFIED figure.
- L267: BRCA1 "1/500" and "1/40 Ashkenazi": UNSOURCED.
- L275: "NICE DG27; NICE CG164" for BRCA management: citations not checked.
- L276 vs L294 INTERNAL-CONFLICT: L276 states "mammography 40-60 (national programme)" for BRCA carriers, while L294 states the NHS programme runs "Age 47-73". Both are presented as UK national programme ages in one file.
- L300-301: ACOG annual from 40; USPSTF 2024 "every 2 years for 40-74": cited, not checked; currency to verify.
- L297: "BSSA 2019 recommends consideration of USS or MRI" for dense breast: cited, not checked.
- L310: source list: NICE CG80, CG164, DG27, NG101; ASCO/NCCN 2024; ESMO 2023; AJCC 8th; WHO 5th ed. 2022; St. Gallen 2023: none retrieved (SR-level: not in SOURCE_REGISTER as separate entries; covered under NICE and ESMO rows if listed; to add).

Summary: 0 claims sourced at claim level; 1 INTERNAL-CONFLICT (screening ages, L276 vs L294); 5+ dose or duration items for CRQ review; 1 regulatory claim to check (L250).

---

## 2. womens-health/gynecologic-oncology/README.md (388 lines) - read

- L3 currency claim "Content accurate as of 2025": UNSOURCED; STALE relative to 2026-12-04.
- L9 (~66,000 USA cases, lifetime ~3%, median age 63), L28-31 (molecular subgroup prevalences 7/28/48/17%), L57 (BMI>30 RR 2-4; tamoxifen 2-3x), L62 (~10% of PMB), L92 (megestrol response ~70%), L101 (~315,000 ovarian cases; 5-year survival 93% and 29%), L109 (TP53 >95%, BRCA ~20%), L139 (CA125 80%), L146 (germline 15-20%, somatic 5-7%), L163 (SOLO-1 PFS 56% vs 13.8%), L181 (RRSO reduces ovarian risk 80-96%, breast ~50%), L190 (570,000 cases, 342,000 deaths), L193 (HPV 99.7%), L194 (HPV 16/18 ~70%), L196 (HIV 6x), L204 (60% CIN1 regression), L264/269 (mean ages 55 and 75), L275 (melanoma second most common vulvar), L338 (~1/714 births), L344-345 (CHM ~15%, PHM ~0.5% GTN), L375-376 (cure ~100% and ~95%): all UNSOURCED figures. L375 "cure rate ~100%" for low-risk GTN is an overstatement risk to review.
- L58, L74: Lynch lifetime endometrial risk "40-60%": UNSOURCED figure, repeated twice.
- L67: endometrial thickness cut-off 4 mm with "NPV ~99%": UNVERIFIED-DOSE/threshold.
- L68: Pipelle "~80% sensitivity": UNSOURCED.
- L71: "BRCA not routinely indicated" for endometrial: UNVERIFIED clinical rule.
- L74: "ESGO/ESMO 2020, SGO" universal MMR testing: cited, not checked.
- L86-89: regimens (carboplatin + paclitaxel; EBRT; pembrolizumab; lenvatinib + pembrolizumab) without doses; trial names only: UNVERIFIED.
- L92: levonorgestrel IUD "± oral progestogen (megestrol acetate)": dose absent; UNVERIFIED.
- L95, L184, L255, L303, L332, L384: ICD-11 codes 2C76, 2C73, 2C77, 2C78, 2C79, 2C82: CODE (not checked).
- L40: FIGO 2023 "IA POLE upgraded... regardless of other features": UNVERIFIED staging rule.
- L46: FIGO 2023 IIC "new in 2023": UNVERIFIED staging rule.
- L89: lenvatinib + pembrolizumab "Study 309/KEYNOTE-775": UNVERIFIED.
- L115 vs L105 and table L109-114 INTERNAL-CONFLICT: histology frequencies in the ovarian table sum to 98% for the invasive types (70 + 5 + 10 + 10 + 3) and borderline is given as ~15% in addition, so the figures cannot all be percentages of the same denominator.
- L124-134 FIGO 2014 ovarian staging: UNVERIFIED staging text.
- L138: Goff criteria stated as "symptoms present >12 days/month for <12 months": UNVERIFIED wording (criteria usually expressed as times per month); check against source.
- L141: RMI formula (menopausal status x ultrasound score x CA125): UNVERIFIED formula.
- L146, L275: NICE DG27 cited for ovarian germline testing here and for BRCA management in breast-medicine (L275 in that file): same citation used for two different topics; check (citation validity, not a claim).
- L158: carboplatin AUC 5-6 with paclitaxel 175 mg/m2 q3w x6: UNVERIFIED-DOSE.
- L159-166: IP chemotherapy (GOG 172), JGOG 3016, ICON8, SOLO-1, PRIMA, VELIA: trial names with figures, UNVERIFIED.
- L175: mirvetuximab "FDA approved 2023": regulatory claim, UNVERIFIED.
- L179-180: RRSO ages BRCA1 35-40, BRCA2 40-45: UNVERIFIED clinical thresholds (CRQ class).
- L182: sentence on HRT and BRCA1 breast risk reduction is garbled and clinically unclear: UNVERIFIED clinical claim.
- L201: small cell cervical "etoposide + cisplatin": UNVERIFIED regimen.
- L233-235: UK Gardasil 9 "gender-neutral since 2019"; WHO SAGE 1-2 dose (9-14) and 2-3 doses (15+); catch-up to 25 in UK: UNVERIFIED schedule and date claims (vaccine schedule class; cross-check with S-4 domain).
- L238-241: UK cervical screening "25-49 every 3 years; 50-64 every 5 years"; triage "colposcopy if cytology abnormal or HPV 16/18 regardless of cytology": UNVERIFIED thresholds and currency.
- L242: US ACOG/ASCCP 2020 "co-test q5y or Pap alone q3y ages 21-65": UNVERIFIED-DOSE class (interval) and currency.
- L246-248: treatment by stage (cone; hysterectomy; radical trachelectomy for IB1 up to 2 cm): UNVERIFIED clinical rules.
- L249: CCRT with "concurrent cisplatin 40 mg/m2 weekly": UNVERIFIED-DOSE.
- L251-253: KEYNOTE-826 (PD-L1 CPS 1), GOG 240, tisotumab (innovaTV): UNVERIFIED.
- L296-297: vulvar margins "1 cm" (IA) and "2 cm" (IB-II); "GROINSS-V safe for unifocal tumours up to 4 cm": UNVERIFIED-DOSE class (margins).
- L299: "GOG 37: RT superior to pelvic node dissection": UNVERIFIED.
- L313: DES prescribed "1940-1971"; daughters "14-25": UNVERIFIED date and age claims.
- L353-356: molar pregnancy: "AVOID medical management", "do NOT use oxytocics before cervix dilated", "anti-D if Rh-negative": UNVERIFIED clinical instructions; CRQ.
- L359: UK GTD centres named (Charing Cross, Sheffield, Dundee): centre roles can change; UNVERIFIED currency. Note L359 names "Sheffield" without the hospital, while L381 names Weston Park Hospital.
- L360: hCG follow-up schedule "2, 4, 6, 8, 10, 12, 16, 20 weeks; then monthly to 6 months (CHM if normalised by 56 days) or 6 months (PHM)": INTERNAL-AMBIGUOUS. The CHM and PHM endpoints are not stated consistently; the "56 days" and "6 months" criteria are not reconciled. Clinical review.
- L366-369: FIGO GTN criteria (plateau +/-10%; rise >10%; hCG at 6 months): UNVERIFIED-DOSE class (thresholds).
- L375-376: prognostic score cut-offs 0-6 and >=7: UNVERIFIED threshold.
- L388: sources list (FIGO 2014, 2018, 2021, 2023; ESGO 2020/2023; NCCN 2024; RCOG GTD 2020; WHO 5th ed 2020): none retrieved.

Summary: 1 INTERNAL-CONFLICT (ovarian histology percentages), 1 INTERNAL-AMBIGUOUS (hCG follow-up endpoints), 1 mis-citation check (NICE DG27), about 20 UNVERIFIED-DOSE or threshold items (CRQ-011/012 class), and about 30 UNSOURCED figures.

---

## 3. womens-health/gynecology/cervical-conditions/README.md (491 lines) - read

- L4 and L491 INTERNAL-CONFLICT: NICE NG12 is given two titles in the same file ("Cervical Screening" at L4; "Cervical Cancer Evidence Review" at L491). Phase 1 C-11 flagged this citation as possibly mis-cited. Verify against NICE; do not repair from memory.
- L6 INTERNAL-CONFLICT: the header "ICD-11 Block" lists N72, N84.1, N88 (ICD-10 style codes) with ICD-11 codes. Code system mixed (CODE).
- L45 INTERNAL-AMBIGUOUS: "Cold coagulation or diathermy (cold coagulation)" uses two different thermal modalities as one term.
- L63 (~70-80% asymptomatic chlamydia), L64 (~25% co-infection), L120 (70-90% of hrHPV cleared in 12-24 months), L124-130 (CIN regression and progression percentages; 10-15 years), L159 (~90% of genital warts), L161 (HPV 16 55-60%, 18 15-20%, 16+18 70-75%), L201 (margins ~5% vs ~15%), L202 (haemorrhage <1% / 2-5%; preterm RR 1.5-2), L255 (~14% co-existence), L258 (0.2-0.5%), L267 (~15% recurrence), L282 (stenosis 0.5-2%), L331 (~80%), L347 (30-60% recurrence), L404-406 (SCC ~70%, adeno ~25%, adenosquamous 3-5%), L411-413 (90% of deaths LMIC; UK 3,300 cases, 900 deaths; median age 45-49), L480 (~2028 elimination), L381 (Australia <4/100,000): UNSOURCED figures.
- L86: "> 30 PMNs/HPF = MPC criterion": UNVERIFIED threshold.
- L97-102 STI treatment table: doxycycline 100 mg BD x7; azithromycin 1 g; ceftriaxone 1 g IM (cited "BASHH UK 2022"); M. genitalium moxifloxacin 400 mg OD x7 or azithromycin 1 g then 500 mg OD x2; metronidazole 2 g stat or 400 mg BD x5-7; aciclovir 400 mg TDS x5; valaciclovir 500 mg BD x5: UNVERIFIED-DOSE. These are treatment doses; they go to the clinical review queue (CRQ-022, new).
- L105: test of cure "NAAT at 2 weeks": UNVERIFIED.
- L153: p16 interpretation: UNSOURCED clinical statement.
- L173: acetic acid "3-5%": UNVERIFIED-DOSE class (concentration).
- L167 INTERNAL-CONFLICT with L463: L167 triggers colposcopy on "persistent hrHPV positivity on two consecutive screening tests (3-5 years apart)"; L463 (UK protocol) triggers colposcopy after persistent hrHPV at 24 months (repeat at 12 and 24 months). Two different colposcopy rules for persistent HPV in one file.
- L186-192: CIN1 and CIN2 surveillance thresholds (persistent >2 years; under 25; 6-month colposcopy for 2 years): UNVERIFIED thresholds.
- L199 "2.5 cm loop": UNVERIFIED device parameter.
- L212 cold coagulation "100 C, 20 s x 3" and "comparable efficacy per TOMBOLA trial": UNVERIFIED-DOSE (procedure parameter) and trial claim.
- L215-218 test of cure at 6 months (NHS) and ASCCP co-testing at 1 and 3 years: UNVERIFIED.
- L220-225 ICD-11: XH5EV3, XH8ZM5, XH1Y69, XH3EV4, 2F73.0: CODE (not checked).
- L302 Hegar dilators "3 to 8 mm": UNVERIFIED device size.
- L305 topical oestrogen after dilation: UNVERIFIED clinical instruction.
- L323 low-risk genotypes "6, 11, 40, 42, 43, 44": UNVERIFIED list.
- L324 vs L160 vs L325 INTERNAL-CONFLICT on HPV risk groups: L160 lists high-risk as 16, 18, 31, 33, 45 plus 52, 58, 35, 39, 51, 56, 59, 66, 68; L324 places the IARC Group 1 list at 16, 18, 31, 33, 45, 52, 58 (35, 39, 51, 56, 59 absent); L325 puts 66 and 68 in "probable high-risk". 66 and 68 are high-risk in L160 and probable in L325. Verify against IARC; not checked.
- L327-328: HPV 16 "~60%" of SCC (vs L161 55-60% of cervical cancers); HPV 18 "~40% of adenocarcinomas": UNSOURCED.
- L333 INTERNAL-CONFLICT with L120: "cleared within 6-18 months (~90%)" here vs "12-24 months (70-90%)" at L120.
- L344-347: podophyllotoxin 0.5%; imiquimod 5%; TCA 80-90%: UNVERIFIED-DOSE; L346 pregnancy rules UNVERIFIED.
- L358-361 vaccine: "All 9 types ~90% of cervical cancers" (L361) vs L385 "residual 25-30% of cancers from non-vaccine types". Within one file the stated coverage conflicts (about 90% vs about 70-75%). INTERNAL-CONFLICT.
- L369-374 vaccine schedule: <15 years 2 doses (0, 6-12 months); >=15 years 3 doses; UK 12-13; Up to 26 (US catch-up); 27-45 shared decision. Cross-file CONFLICT with gyn-onc L234: WHO SAGE "1-2 dose for aged 9-14; 2-3 doses age 15+" (the file gives no mention of 2 doses below 15 vs 1-2). Vaccine schedule class: CRQ-004 domain (immunisation).
- L381 Australia "first country to achieve this": UNVERIFIED claim.
- L410 "~604,000 new cases/year (WHO 2020)" vs womens-health gyn-onc L190 "~570,000 new cases/year ... ~342,000 deaths": CROSS-FILE numeric CONFLICT (same branch, two figures for the same statistic, both unsourced).
- L419 IA1 "depth <3 mm, width <=7 mm" and L420 IA2 "depth 3-5 mm" vs gyn-onc L212-213 (IA1 <=3 mm; IA2 >3 to <=5 mm): width condition appears only here; cross-file staging description differs. UNVERIFIED staging.
- L442-441: ICD-11 2F73, 2F73.0, 2F73.1, 2F73.2, 2F73.Y: CODE (not checked).
- L450-454 UK screening table consistent with gyn-onc L239. L454 "65+ cease if 3 negative screens": UNVERIFIED.
- L465-472 US table: <21 no screening; 21-29 cytology q3y; 30-65 options with hrHPV alone (every 5 years) as "preferred"; CROSS-FILE CONFLICT: gyn-onc L242 "ACOG/ASCCP 2020: co-test q5y (preferred) or Pap alone q3y ages 21-65". Different preferred method (hrHPV alone here; co-test there), different year (2018/2019 here; 2020 there) and different age span (30-65 here; 21-65 there).
- L478 Australia "self-collection from 2022": UNVERIFIED date.
- L487 pregnancy colposcopy timing: UNVERIFIED clinical instruction.
- L491: "No fabricated content" and "All screening ages, intervals, classifications, and codes are per current published guidelines": UNSUPPORTED assertion (U-1 type); no source retrieved; STALE.

Summary: 5 INTERNAL-CONFLICT items (NG12 title, ICD code system, colposcopy triggers, HPV group lists, residual vaccine coverage) plus 1 INTERNAL-AMBIGUOUS (cold coagulation or diathermy) and 1 INTERNAL timing conflict (HPV clearance); 2 CROSS-FILE CONFLICTS with gyn-onc (cases/deaths figure; screening method and years; vaccine dose schedule); about 12 UNVERIFIED-DOSE items (treatment and device parameters); about 30 UNSOURCED figures.

---

## 4. womens-health/gynecology/endometriosis/README.md (484 lines) - read

- L3, L34: staging attributed to "FIGO / ASRM" while the staging text is the Revised American Fertility Society (r-ASRM) classification. Already logged as Phase 1 C-10; re-confirmed.
- L6 and L251, L389-397 INTERNAL-CONFLICT (code system): the header gives "ICD-11 Block: N80". L221 calls N80.0 an ICD-10 code. L251 and the "ICD-11 Codes" table (L389-397) present N80.0-N80.9 as ICD-11. Code system unresolved; CODE check needed.
- L221 vs L251 INTERNAL-CONFLICT (classification): L221 says adenomyosis is now classed as a distinct uterine condition in some systems; L251 and L389 list adenomyosis as "Endometriosis of uterus (adenomyosis)" under endometriosis.
- L169 vs L367 INTERNAL-CONFLICT (figures): MRI for bowel DIE sensitivity "~83-88%, specificity ~93-96%" (L169) vs "sensitivity ~83-94%; specificity ~94-98%" (L367). Same file, two ranges for the same test.
- L121, L358: TVS sliding sign / posterior compartment "sensitivity ~85%, specificity ~96%" cited to an ESHRE systematic review (not retrieved): consistent between the two places, but unverified.
- L360 endometrioma "sensitivity ~93%, specificity ~97%": UNSOURCED.
- L359 "IOPIs protocol (International Deep Endometriosis Analysis)": acronym expansion needs checking against the source.
- L15-18, L64, L89, L104, L119, L127, L159, L181, L188, L196, L221 (20-30% co-existence), L268 (>90% right-sided), L289 (~4% vs ~28% recurrence), L315 (<1%), L339, L375 (PPV ~90%), L434 (75-80% pain improvement), L452, L475: UNSOURCED figures.
- L108-110 and L454: expectant management for endometrioma under 3 cm; surgery at 3 cm or symptomatic: UNVERIFIED clinical thresholds (CRQ class).
- L176 disc resection "<3 cm and <50% circumference": UNVERIFIED threshold.
- L201 "unilateral silent hydronephrosis = ureteral DIE until proven otherwise": UNVERIFIED clinical rule (strong statement).
- L230-233 MRI junctional-zone thresholds (12 mm; difference 5 mm; ratio 40%): UNVERIFIED thresholds.
- L247-422 hormonal table: dienogest 2 mg "licensed specifically for endometriosis" (L416), elagolix "licensed in USA/EU" (L419): regulatory claims UNVERIFIED; LNG-IUD 52 mg "5-year device" (L417); GnRH add-back "max 6 months without add-back" (L418); aromatase inhibitor doses not given; "Strong" and "Moderate" evidence grades without a stated grading system (UNSOURCED grading).
- L444 post-operative therapy "18-24 months": UNVERIFIED-DOSE class (duration).
- L449 "HRT does not appear to stimulate recurrence ... at standard doses": UNVERIFIED clinical claim (cross-check with menopause file).
- L455 EFI thresholds (>=7; <4) and the 6-12 month natural-conception advice: UNVERIFIED thresholds.
- L468 RCOG Green-top No. 24 "2006, under review": currency to verify.
- L480 "ultra-low doses preferred" HRT: UNSOURCED clinical claim.
- L484 "No fabricated content" and "All ... current as of guideline issue dates": UNSUPPORTED assertion (U-2 type).

Summary: 3 INTERNAL-CONFLICT (code system; adenomyosis classification; bowel MRI figures), 1 classification attribution already logged (C-10), 1 acronym to check, about 25 UNSOURCED figures, about 8 UNVERIFIED-DOSE or threshold items.

---

## 5. womens-health/gynecology/ovarian-conditions/README.md (487 lines) - read

- L4 vs L487 INTERNAL-CONFLICT (citation title): NICE CG156 is titled "(POI)" at L4 and "(Fertility, 2013/2023 update)" at L487. Verify; do not repair from memory.
- L6, L186, L203, L254, L390 INTERNAL-CONFLICT (code system and assignment): header "ICD-11 Block: 5A80, LA91, MA23"; L203 gives "N80.1 Endometriosis of ovary" (ICD-10 style, inside an ICD-11 file); L186 "5A80.1 PCOS" and L390 "5A80.0 premature menopause" (ICD-11 style). Also LA91.0 is "corpus luteum cyst" (L74) but LA91.0Z is "Ovarian cyst, unspecified" (L75) and "Torsion of ovary ..." (L254): the same code carries two descriptions. CODE check required.
- L227 "Absence of absence: Doppler flow does not exclude torsion": garbled heading wording; reword needed when reviewed.
- L4 citations: RCOG Green-top No. 62 (ovarian torsion), RCOG Green-top No. 5 (OHSS, 2016, L487), ACOG PB 194 (PCOS, 2018), ESHRE PCOS 2023, ESHRE POI 2016: not retrieved.
- L27 (>90% resolve in 1-3 cycles), L49 (CL cyst 4-8 weeks), L68 (10-15 cm), L85 (PCOS prevalence 8-13%), L132 (AMH 2-3x), L138-143 (metabolic syndrome 30-40%; T2D 4x; IGT 35%; endometrial hyperplasia 2-6x), L148 (5% weight loss restores ovulation ~50%), L213 (~2-3% of gynaecological emergencies), L224 (nausea ~70%), L233-234 (Doppler sensitivity 60-74%, specificity ~97%; whirlpool ~60%), L242 (>90% recovery of necrotic-appearing ovary), L250-251 (>85-90% preservation; recurrence 10-15%), L264-267 (dermoid 20-25%, 60%, 10-15% bilateral), L289 (~15% of torsion), L291 (<2% malignancy; 75% over 45), L293 (>50% thyroid), L314 (5-10% spontaneous return), L324-325 (POI prevalence, 5-10%), L331-336 (aetiology proportions), L354 and L376 (spontaneous pregnancy 5-10%), L410 (AFC >20), L411 (AMH >3.5), L451-457 (strength grades; LH surge 36-38 h): UNSOURCED figures or grading.
- L25 torsion risk "if >5 cm" and L216 "over 5 cm (especially over 8 cm)": consistent with each other; UNVERIFIED threshold.
- L93 Rotterdam cycle criteria (<21 or >35 days; <8 cycles/year) and L95 Ferriman-Gallwey thresholds (>=4-6; >=4 Asian and >=6 Western per ESHRE 2023): UNVERIFIED thresholds; the population split at L121 is an ESHRE-cited claim not checked.
- L98-99 ESHRE 2023 PCOM threshold (>=20 follicles or ovarian volume >=10 mL) and the statement that Rotterdam used >=12: UNVERIFIED; this is a classification threshold with clinical effect on diagnosis.
- L106 testosterone 5 nmol/L (144 ng/dL): the unit conversion is consistent; the threshold is UNVERIFIED.
- L129-130 total testosterone (>2.5 nmol/L, >72 ng/dL) and FAI >5: UNVERIFIED thresholds (72 ng/dL is consistent with 2.5 nmol/L).
- L154 MPA "10 mg x 10 days every 3 months", L158 cyproterone acetate 2 mg, L159 spironolactone 25-100 mg/day ("teratogenic in males" stated as a contraception reason: UNVERIFIED clinical claim), L166 letrozole 2.5-7.5 mg, L167 clomiphene 50-150 mg, L172 LOD 4-8 punctures, L182-183 IVF measures, L339 estradiol <100 pmol/L, L369 "age 51", L373 estradiol 2 mg / 75-100 mcg patch, L374 micronised progesterone 200 mg 12 days, L380 calcium 1000-1200 mg/day, L454 cabergoline 0.5 mg x 8 days, L465 LMWH: UNVERIFIED-DOSE class. Menopause-file HRT doses to compare (see that file's section).
- L161 metformin "second-line to COCP" and L166 "superior to clomiphene for live births (NEJM PPCOS trial)": UNVERIFIED claims.
- L192 cross-reference to endometriosis file Section 3.2: the target section exists (endometriosis L83). Resolves on branch.
- L196 endometrioma sensitivity ~93%: duplicates endometriosis L360 (UNSOURCED in both).
- L199 malignancy 0.3-0.7%: duplicates endometriosis L104 (consistent).
- L317-321 POI FSH threshold: ">25 IU/L on two occasions 4 weeks apart" with the note "Earlier guidelines used >40": UNVERIFIED thresholds; the stated reason for the change is UNSOURCED.
- L369-376 HRT guidance: "HRT is mandatory", "continue to 51": strong clinical instruction, UNVERIFIED, cross-check against menopause file.
- L389-390, L482-483: ICD codes (5A80.0, MA23.0) CODE.
- L426-427: early OHSS <=9 days, late >9 days: UNVERIFIED.
- L421-424 OHSS grading thresholds: UNVERIFIED.
- L487: "No fabricated content" and "All diagnostic criteria, thresholds, and codes are per current published guidelines": UNSUPPORTED assertion; STALE (the same claim is in every file).

Summary: 2 INTERNAL-CONFLICT items (NICE CG156 title; LA91.0Z description), 1 garbled heading, 2 CODE-system conflicts (ICD-10 style N80.1 in an ICD-11 file; mixed block), about 40 UNSOURCED figures, about 25 UNVERIFIED-DOSE or threshold items (CRQ-012 class, including POI HRT doses and OHSS drugs).

---

## 6. womens-health/gynecology/uterine-conditions/README.md (468 lines) - read

- L6, L181, L224, L279-280, L329: INTERNAL-CONFLICT (code system). The header gives "ICD-11 Block: N80-N85, LA80". The body uses LA80.x for leiomyoma and Mullerian anomalies (ICD-11 style, L117-120, L390-395), but N80.0 (adenomyosis, L181), N84.0 (polyp, L224), N85.0, N85.1, N85.6 (hyperplasia and synechiae, L279-329) in ICD-10 form. CODE check required.
- L181 vs endometriosis file L221 (classification): this file codes adenomyosis as "Endometriosis of uterus" (N80.0), while the endometriosis file says adenomyosis is now often classed as a distinct condition. Classification conflict across files (not resolved).
- L346 INTERNAL-CONFLICT (table): the column header is "Estimated Prevalence (general population)" but the U2 cell reads "~35% of anomalies - most common", a share of anomalies, not a general-population prevalence. Units differ within one column.
- L363-364 INTERNAL-FORMAT: the outcomes table has two columns both headed as preterm birth risk ("Preterm Birth Risk" and "Preterm Birth"). Duplicate column.
- L413 vs L449-450 INTERNAL-CONFLICT (boundary): L413 defines IA as "<5 cm" and IB as ">=5 cm"; the staging table at L449-450 defines IA as "<=5 cm" and IB as ">5 cm". The boundary at exactly 5 cm is assigned to different stages.
- L259 Pipelle sensitivity "~80-90%" vs gyn-onc L68 "~80% sensitivity" (cross-file figure mismatch, both unsourced).
- L266-267 LNG-IUD "~90-95% complete regression at 6 months" and oral progestogens "~80%": UNSOURCED figures; doses L267 (norethisterone 10-15 mg/day; MPA 10-20 mg/day) UNVERIFIED-DOSE.
- L252 Lynch lifetime endometrial risk 40-60%: same figure as gyn-onc L58 and L74; UNSOURCED (three occurrences).
- L71 GnRH agonist shrinkage 35-65%, L88 myomectomy recurrence 27% (clinical) and 62% (ultrasound), L98 UAE volume reduction 40-50% (6 months), L101 post-embolisation syndrome ~40% and ovarian failure ~1%, L108 HIFU 20-30% and 70-80%, L172 adenomyomectomy recurrence ~50% at 5 years, L177 adenomyosis reduces IVF pregnancy by ~28%, L191 polyps 7-35%, L192 "~30% in tamoxifen users", L201, L217 (~25% spontaneous resolution), L237-238 (EH progression ~1-3% over 20 years; EIN carcinoma 25-33%; progression ~29%), L245-251 (risk factors), L273, L302-310 (AFS scores), L345-349 (MRKH and class prevalences), L368 (~3x miscarriage), L402 (sarcomas 3-5%), L407 (LMS 60-70%), L414 (5-year survival 50-70%, metastatic 10-25%), L419 (JAZF1-SUZ12 ~75%), L425 (LGESS 5-year ~90%; recurrences 10-20 years): UNSOURCED figures.
- L192 vs L201 INTERNAL-AMBIGUOUS: L192 gives "~30% in tamoxifen users" as a polyp risk factor with no unit. L201 gives "3-5% overall" malignancy for tamoxifen users. The 30% figure is not defined (prevalence or risk) and must be clarified.
- L409 Stanford criteria as written ("all 3 = LMS; 2 of 3 = STUMP"): UNVERIFIED clinical criteria; the rule is stated as a specific claim.
- L415 adjuvant gemcitabine + docetaxel for stage I-II LMS with no dose: UNVERIFIED regimen.
- L424 LGESS: "HRT contraindicated post-surgery" and aromatase-inhibitor use: UNVERIFIED clinical claims.
- L428 HGESS fusion genes (YWHAE-NUTM2; ZC3H7B-BCOR) and WHO 2020 labels: UNVERIFIED classification claims.
- L440 carcinosarcoma now "metaplastic carcinoma" by WHO 2020: UNVERIFIED classification claim.
- L86 laparoscopic myomectomy thresholds (3-4 fibroids; 8-10 cm; 16-17 weeks): UNVERIFIED thresholds. L60 endometrial biopsy "HMB in women >45": UNVERIFIED threshold.
- L73 ulipristal "temporarily suspended EU/UK (2020 EMA review)": regulatory status claim, dated; UNVERIFIED and may be out of date.
- L72 relugolix-estradiol-norethisterone "licensed EU/UK/USA; FDA/EMA approved": regulatory claim, UNVERIFIED.
- L89 "in-bag power morcellation ... mandatory ... per FDA/EMA guidance": regulatory claim, UNVERIFIED.
- L164 LNG-IUD "first-line per NICE/ESHRE" and L166 dienogest "strong evidence": UNVERIFIED clinical claims.
- L323 Asherman estrogen regimens (conjugated estrogen 2.5 mg; estradiol valerate 4-6 mg for 4-8 weeks): UNVERIFIED-DOSE.
- L338, L380 renal anomaly association ~30%: UNSOURCED (consistent in both places).
- L384 "no evidence for Strassman metroplasty improving outcomes" and L386 uterine transplantation claims: UNVERIFIED clinical claims.
- L4 NICE NG88 cited without title here; the title is given at L468 as "Heavy Menstrual Bleeding (2018/2021)": citation title check.
- L468 "No fabricated content" and "All clinical criteria, staging, and codes are per current published guidelines": UNSUPPORTED assertion (same as other files).

Summary: 3 INTERNAL-CONFLICT (code system; FIGO sarcoma boundary at 5 cm; prevalence header vs cell), 1 INTERNAL-FORMAT (duplicate preterm column), 1 INTERNAL-AMBIGUOUS (tamoxifen 30%), 1 cross-file classification (adenomyosis) and 1 cross-file figure (Pipelle), about 50 UNSOURCED figures, about 20 UNVERIFIED-DOSE or threshold items.

---

## 7. womens-health/menopause-medicine/README.md (458 lines) - read

- L60 vs L378 INTERNAL-CONFLICT (diagnostic threshold): L60 gives FSH ">30 IU/L on two measurements 4 weeks apart" as supporting "menopause/ovarian insufficiency"; L378 gives FSH ">25 IU/L on two measurements 4 weeks apart" for POI (ESHRE 2016). The same file uses two FSH thresholds for the same ovarian-insufficiency diagnosis. Safety-relevant (it changes who is diagnosed and who receives HRT). Queue for clinical review (CRQ-022).
- L278 vs L285 INTERNAL-CONFLICT (contraindication class): L278 lists "active or recent VTE" under ABSOLUTE contraindications but then says transdermal oestrogen can be used with haematology review. L285 lists personal history of VTE as RELATIVE and says to use transdermal with LMWH cover. The absolute/relative classification is inconsistent.
- L96 vs L373 INTERNAL-CONFLICT (code): ICD-11 GA30.03 is assigned to genitourinary syndrome of menopause (L96) and also to POI "(overlap with GSM)" (L373). One code is used for two conditions.
- L41 POI "~1% of women under 40, ~0.1% under 30" vs ovarian file L324 "~1-3% under 40; ~1 in 1,000 under 30": CROSS-FILE conflict on the under-40 prevalence (1% vs 1-3%).
- L383 idiopathic POI "50-70%" vs ovarian file L331 "~70-90%": CROSS-FILE conflict on proportion.
- L41 and L380 state that POI is a distinct term from "premature menopause"; ovarian file L390 labels 5A80.0 "Premature menopause (premature ovarian insufficiency)". Terminology conflict across the branch.
- L387 gene list (BMP15, FOXL2, FSHR, GDF9, NOBOX) vs ovarian file L332 (BMP15, FOXL2, FSHR, NOBOX, NR5A1, not GDF9): CROSS-FILE list difference (both unsourced).
- L426 NHS breast screening "ages 50-70 every 3 years; extended to 73 during rollout" vs breast file L294 "Age 47-73" and L276 "mammography 40-60 (national programme)": CROSS-FILE conflict on the NHS screening age range (three different ranges across the branch). Safety-relevant for screening decisions. Queue.
- L166 "HRT is the first-choice treatment ... under 60 ... (NICE NG23)": UNVERIFIED guidance claim.
- L196 "HRT does NOT increase cardiovascular risk when started in women aged <60 or within 10 years": categorical clinical claim, UNVERIFIED (CRQ-023).
- L192 WHI statements (mean age 63; HERS; "subsequent analyses ... ELITE trial support the timing hypothesis"): UNVERIFIED claims.
- L400 POI HRT "does NOT carry the same breast cancer risk implications": categorical claim, UNVERIFIED (CRQ-023).
- L274-282 absolute contraindications include "Rotor syndrome", "porphyria cutanea tarda", "stroke within 3-6 months": UNVERIFIED clinical lists.
- L234 "NO increase in VTE risk" with transdermal oestrogen (absolute wording), L294 "no increase in multiple large observational studies": UNVERIFIED; the absolute wording is a categorical claim.
- L254-260 progestogen and breast-cancer statements (CGHFBC 2019 with specific rank ordering of progestogens): UNVERIFIED; this is the statement most likely to be quoted in patient material.
- L293 "~2-fold" oral VTE and "~1 additional per 1,000 per year": UNVERIFIED figures.
- L304-305 venlafaxine 37.5-75 mg (hot flush reduction ~50-60%); paroxetine 7.5-20 mg (FDA approval claim; ~50%); L306 escitalopram 10-20 mg; L310 clonidine 25-75 mcg twice daily (~15-20%); L316 gabapentin 300 mg TDS: UNVERIFIED-DOSE and figures.
- L305 paroxetine-tamoxifen interaction ("avoid in tamoxifen users"): UNVERIFIED clinical rule.
- L321-329 fezolinetant: "licensed 2023 (EMA May 2023; FDA May 2023)", dose 45 mg daily, liver monitoring at baseline, 3 and 6 months, CrCl <15 not available, CYP1A2 interactions: UNVERIFIED-DOSE and regulatory claims. L327 "suitable ... breast cancer survivors, pending further safety data": UNVERIFIED and safety-relevant (CRQ-024).
- L332 MENOS trials and "published by NICE endorsement": UNVERIFIED.
- L336-338 phytoestrogens, black cohosh ("not recommended by MHRA/NICE"), evening primrose: UNVERIFIED regulatory/guidance claims.
- L344 testosterone decline "~50% from peak": UNSOURCED.
- L353 AndroFeme 1% cream "0.5 mL (5 mg testosterone) daily"; "available in UK as unlicensed"; L354 male testosterone gel "off-label at 1/10th male dose": UNVERIFIED-DOSE and product claims. Safety-relevant (off-label androgen dosing). CRQ-025.
- L357 physiological range "0.5-2.0 nmol/L": UNVERIFIED threshold. L359 monitoring at 6 weeks, 3 and 6 months, then annually: UNVERIFIED-DOSE class.
- L362 "no RCT data beyond 2 years": UNVERIFIED.
- L367 oral testosterone "hepatotoxic": UNVERIFIED.
- L385 "Addison's (~3-10% of women with adrenal autoimmunity have POI)": UNSOURCED; the ovarian file L333 gives "autoimmune ~4-5%": different measure, not reconciled.
- L344, L349, L423-427 statistics and trial results: UNSOURCED or UNVERIFIED.
- L426 "UK NHS breast screening ... extended to 73 during rollout": historical claim; UNVERIFIED.
- L444-458 references: several incomplete (e.g., "WHI Investigators. JAMA. 2002; 2004", "Re-analysis by age/timing: Rossouw et al." without a full citation): citation completeness issue. Not retrieved.
- L3 "Authority: Board-certified OB/GYN and Reproductive Endocrinologist": no named author or reviewer; unsupported authority claim.
- L5 "Last reviewed: 2026": unsupported date claim (no review record).

Summary: 2 INTERNAL-CONFLICT (POI FSH threshold; VTE class), 1 INTERNAL-CONFLICT (GA30.03 reuse), 4 CROSS-FILE conflicts (POI prevalence; idiopathic proportion; NHS screening age; POI terminology), about 35 UNSOURCED or UNVERIFIED figures, about 15 UNVERIFIED-DOSE items (HRT and off-label testosterone), 3 categorical clinical claims for CRQ.

---

## 8. womens-health/obstetrics/README.md (609 lines) - read. HIGHEST PRIORITY (S-11)

- L84 vs L109 INTERNAL-CONFLICT (MgSO4 loading infusion time): pre-eclampsia prophylaxis "loading dose 4 g IV over 15-20 min" (L84) vs eclampsia acute management "4 g IV over 5-10 min" (L109). Same drug, same dose, two infusion times. Both need source check; not resolved here. CRQ-011.
- L84 vs L115 INTERNAL-CONFLICT (antidote wording): "calcium gluconate 10 mL of 10% IV" (L84) and "calcium gluconate 1 g IV" (L115). Same quantity written two ways (already S-11 / N-009).
- L115 MgSO4 toxicity monitoring: "respiratory rate (>12/min)" and "urine output (>25 mL/h)". The direction of the respiratory-rate threshold is not stated as a limit (it reads as a target), which is unsafe for a monitoring instruction. Check against source before any use. CRQ-011 (urgent).
- L306 MgSO4 neuroprotection: "loading 4 g IV, maintenance 1 g/h for up to 24 h"; the pre-eclampsia maintenance (L84, L110) is 1-2 g/h. Different indications with different maintenance rates in one file; label each indication (CRQ-011).
- L306 vs L609 CITATION MISMATCH: L306 attributes the neuroprotection risk reduction ("~30%") to "Crowther/BEAM trials"; the reference list (L609) cites "Crowther et al. (MAGPIE Trial), Lancet 2002", which is the seizure-prophylaxis trial named at L84. Map each claim to its own trial.
- L124-125 INTERNAL-CONFLICT (Tennessee criteria): LDH >600 IU/L is listed under haemolysis (L124) and again under elevated liver enzymes (L125), with AST >70. A single criterion sits in two categories. Verify the criteria against the source (CRQ-011).
- L236-240 INTERNAL-AMBIGUOUS (APH causes): proportions are given as placenta praevia ~20%, abruption ~30%, cervical/lower-tract ~50%, unexplained ~50%. These sum to about 150% and the categories overlap, so the figures are not a distribution. Remove or restate.
- L304 vs L385 INTERNAL-AMBIGUOUS (betamimetics): tocolysis section says betamimetics (salbutamol/ritodrine) are "NOT recommended" (L304). Cord-prolapse section (L385) gives terbutaline 0.25 mg SC or salbutamol 0.25 mg SC for acute uterine relaxation. Different indications; the file does not say so. State the indication and the evidence for each. CRQ-011.
- L158 vs L597 CITATION INCONSISTENCY (GDM): the two-step approach is attributed to "ACOG 2018" (L158); the reference list cites "ACOG PB 230 (GDM), 2021" (L597). Check which bulletin supports each statement.
- L476 INTERNAL-CONFLICT (arithmetic across two statistics): "~80% return to euthyroid by 12 months" and "20-40% develop permanent hypothyroidism". If 80% are euthyroid at 12 months, at most 20% remain hypothyroid at 12 months. The file gives no time frame for the 20-40%. Restate with a time frame.
- L433-436 INTERNAL-AMBIGUOUS (4Ts): percentages (tone ~70-80%, trauma ~20%, tissue ~10%, thrombin ~1%) sum to 101% or more and the categories are not exclusive. Restate as ranges with sources, or remove.
- L439 "oxytocin 10 IU IM ... (WOMAN trial confirmed tranexamic acid reduces death from PPH)": a tranexamic-acid trial claim sits in an oxytocin sentence. Separate the two.
- L443-447 PPH drug regimens (oxytocin 10 IU; infusion 20-40 IU in 500 mL at 250 mL/h; ergometrine 500 mcg; carboprost 0.25 mg max 8 doses; misoprostol 800-1000 mcg; TXA 1 g repeated after 30 min): UNVERIFIED-DOSE (CRQ-011).
- L555-588 VTE: LMWH treatment-dose statements; "elective CS doubles risk"; left-leg anatomy claim; CTPA vs V/Q choice; "at least 6 weeks postpartum"; "postnatal LMWH >=10 days for all women after CS"; DOAC breastfeeding statements: UNVERIFIED clinical rules with dose or duration (CRQ-011 class; these are high-risk).
- L543-544 antibiotic doses: piperacillin-tazobactam 4.5 g 8-hourly; benzylpenicillin 2.4 g IV; clindamycin 900 mg IV; L538 crystalloid bolus 500 mL: UNVERIFIED-DOSE (CRQ-011).
- L503 lithium "therapeutic range 0.6-0.8 mmol/L": UNVERIFIED-DOSE; check against womens-mental-health file.
- L532 red-flag thresholds (temperature >38.5 or <36; HR >100; RR >20): UNVERIFIED thresholds, cross-check against MEOWS.
- L330 "erythromycin 250 mg four times daily for 10 days (ORACLE I)" and "do NOT use co-amoxiclav (increased NEC risk - ORACLE I)": UNVERIFIED-DOSE and safety claim (CRQ-011).
- L294 fFN NPV ">96%" and quantitative fFN >200 ng/mL; L295 cervical length <25 mm before 34 weeks; L308 cerclage CL <25 mm before 24 weeks: UNVERIFIED thresholds (note the different gestational limits for the same measurement).
- L305 betamethasone 12 mg IM x2; dexamethasone 6 mg IM x4; indications 24-34+6 weeks: UNVERIFIED-DOSE.
- L302 nifedipine 20 mg then 10-20 mg q6-8h: UNVERIFIED-DOSE.
- L309 vaginal progesterone 200 mg nightly ("OPPTIMUM"): UNVERIFIED-DOSE.
- L29, L30, L33, L111, L138, L139, L140: thiamine 100 mg; ondansetron 4-8 mg; pyridoxine; diazepam or thiopentone; dexamethasone 10 mg 12-hourly (S-11); platelet transfusion thresholds (<50 with bleeding; <20 pre-delivery): UNVERIFIED-DOSE.
- L54, L55, L57, L79, L80: labetalol threshold 150/100 (L54); aspirin 75-150 mg (L55) and 150 mg from 11-14 weeks (L79); calcium 1.5-2 g/day (L80); delivery at 37+0 (L57): UNVERIFIED-DOSE and thresholds.
- L65-76 pre-eclampsia organ thresholds (creatinine >=90 at L65 and >97 at L73; platelets <150 at L65 and <100 at L72): tiered, but the two creatinine values need to be checked against the source for each tier.
- L48, L64, L68 proteinuria: L48 "spot PCR <30 mg/mmol" (gestational hypertension) and L64 "spot PCR >=30 mg/mmol" are consistent; L68 "no longer required" is consistent with L64 only if read as one option among several. Restate.
- L149-156 IADPSG thresholds (FPG >=5.1; 1 h >=10.0; 2 h >=8.5) and overt-diabetes thresholds (FPG >=7.0; random >=11.1): UNVERIFIED thresholds.
- L162 "50% within 10 years" future type 2 diabetes after GDM: UNSOURCED figure.
- L168 NICE NG3 SMBG targets (fasting <5.3; 1 h <7.8; 2 h <6.4): UNVERIFIED thresholds.
- L171 delivery timing for GDM (40+0 diet; 38+0 to 39+0 on medication): UNVERIFIED timing rule.
- L181-183 placenta praevia classes (within 20 mm; at the os; covers the os): UNVERIFIED; L195 elective CS 36-37+0 for major praevia (RCOG GT 27): UNVERIFIED-DOSE class (timing).
- L213-216 abruption: fibrinogen <1 g/L "severe", <2 g/L replacement; "USS ~25% sensitivity"; "~80% painful bleeding": UNSOURCED or UNVERIFIED.
- L205, L236, L251-264, L291, L345, L374, L402, L428, L461, L469, L488, L516, L555: UNSOURCED figures (epidemiology, cause proportions, perinatal mortality 91/1000 to ~5/1000, classic-scar rupture 4-9%, PPH 27% of maternal deaths, UAE 85-95%, postpartum psychosis 1-2 per 1000 and bipolar 20-50%, VTE 1-2 per 1000).
- L3 "Authority: Board-certified OB/GYN and MFM classification"; L5 "Last reviewed 2026": unsupported authority and review claims (no named reviewer).
- L11 "This taxonomy follows ICD-11 Chapter JA-JB": code system claim; L18-L423 ICD-11 codes (JA60.0, JA22.0, JA24, JA24.1, JA24.2, JA63, JA03.1, JA03.0, JA26.1, JA00, JA01, JB1B.0, JB10.1, JB11, JA43, 5A00.1Y, 6E21, JB40, BD71): CODE (not checked; the classification was not fetched).

Summary: 6 INTERNAL-CONFLICT or AMBIGUOUS items (MgSO4 infusion time; antidote wording; Tennessee criteria duplication; APH proportions; betamimetic use; thyroid statistics), 1 citation mismatch (MgSO4 neuroprotection trial), 1 citation year mismatch (ACOG GDM), 1 monitoring-threshold phrasing risk (respiratory rate), about 45 UNVERIFIED-DOSE or threshold items (CRQ-011 covers these), about 30 UNSOURCED figures.

---

## 9. womens-health/reproductive-endocrinology/menstrual-disorders/README.md (322 lines) - read

- L188 INTERNAL-CONFLICT (boundary): oligomenorrhoea is "intervals >35 days (cycle length 35-180 days)". A 35-day cycle is inside the stated range but outside the ">35" definition. Fix the boundary.
- L188 vs ovarian file L93 CROSS-FILE conflict: "fewer than 9 periods per year" (oligomenorrhoea) vs "<8 cycles/year" (Rotterdam oligo-ovulation). Different thresholds for related definitions.
- L154 vs ovarian file L319 and menopause file L378 CROSS-FILE (diagnostic threshold): WHO Group III lists FSH ">30 IU/L"; the other two files use FSH ">25 IU/L" for POI. Branch-wide inconsistency (CRQ-022).
- L154 typo with clinical meaning: "fragile X permutation" should read "premutation" if the intended term is FMR1 premutation (the ovarian file says premutation). Correct wording when reviewed.
- L24, L24-L49 polyp malignancy "~1%" (L24) vs uterine file table (<1% to 3-5% by group): generic figure in one file, graded table in the other. Cross-file; unsourced.
- L81 LNG-IUD "reduces menstrual loss by 75-95%" vs uterine file L164 "reduces HMB by ~90%" and L266 "~90-95% regression": different figures for different outcomes; unsourced.
- L38 type 8 fibroid "(cervical, parasitic)" omits "broad ligament" given in the uterine file (L41): minor cross-file difference.
- L75 and L222: endometrial biopsy "all women >=45" (L75 says ">=45"; uterine file L60 says ">45"): minor cross-file threshold wording difference.
- L82-92 medical and surgical management figures: TXA 1 g TDS-QDS, reduces ~50% (L82); NSAIDs reduce 20-30% (L83); COCP ~50% (L84); MPA 150 mg amenorrhoea 50% (L86); ablation amenorrhoea 60-80% and satisfaction 80% (L89): UNSOURCED figures and UNVERIFIED-DOSE items (drug doses).
- L91 UAE "not recommended for women desiring future pregnancy (reduced ovarian reserve and obstetric risk)": this file says "not recommended", while the uterine file (L100) lists desire for pregnancy as a relative contraindication. Different strength of statement across files; reconcile.
- L92 hysterectomy "NICE recommends only after all alternatives" and NICE NG88 cited: UNVERIFIED guidance claim.
- L101-L133 dysmenorrhoea: NSAID doses (ibuprofen 400 mg TDS; naproxen 500 mg BD; mefenamic acid 500 mg TDS) and "NNT ~3" (L129): UNVERIFIED-DOSE and UNSOURCED figure.
- L133 GnRH add-back "if >6 months": UNVERIFIED threshold (cross-check the endometriosis file which gives a 6-month limit without add-back).
- L146-147 primary amenorrhoea (no menarche by 15, or by 13 without secondary sexual characteristics) and secondary amenorrhoea (3 months; 6 months in oligomenorrhoea): UNVERIFIED thresholds.
- L160 MRKH "second most common cause" of primary amenorrhoea: UNSOURCED claim.
- L161 AIS "gonadectomy recommended after puberty (malignancy risk)": UNVERIFIED clinical claim.
- L168 cabergoline "first-line" for hyperprolactinaemia: consistent with breast file L99; UNVERIFIED.
- L201 norethisterone 5 mg TDS for 10-14 days every 4-6 months: UNVERIFIED-DOSE.
- L233 PMB "~10% endometrial cancer; atrophy ~60-80%": UNSOURCED; consistent with gyn-onc L62 (~10%).
- L238 "complex hyperplasia with atypia ~30% cancer risk": consistent with uterine file EIN 25-33%; UNSOURCED.
- L248-251 TVS ET <=4 mm "<1%" risk; pipelle sensitivity ~80-90% and inadequate in 10-15%: UNSOURCED; the "<1%" figure is consistent with gyn-onc NPV ~99%.
- L253 2WW referral criteria (PMB >=55 years or any age with suspicion): UNVERIFIED referral threshold (NICE wording not checked).
- L255 FIGO 2023 staging and treatment with "pelvic/para-aortic lymph node assessment": consistent with gyn-onc file.
- L263-L281 PMDD criteria (>=5 symptoms; >=1 core affective symptom; prospective diary >=2 cycles): UNVERIFIED but internally consistent; DSM-5-TR cited.
- L290-L307 PMDD treatments: fluoxetine 20 mg; sertraline 50-100 mg; luteal dosing "14 days before menses"; Yaz (EE 20 mcg + drospirenone 3 mg) "FDA-approved specifically for PMDD"; spironolactone 100 mg/day luteal; venlafaxine: UNVERIFIED-DOSE and regulatory claims (CRQ-012).
- L302 oestradiol patches + progestogen "preferred if SSRIs contraindicated": UNVERIFIED clinical claim.
- L317 "ACOG Practice Bulletin No. 195 (PMDD), 2018": citation title to check against the bulletin (not checked here).
- L313-322 references: FIGO/Munro 2011/2018 (consistent with uterine file), NICE NG88 (consistent), NICE NG73 (consistent), RCOG GT 67 (PMB 2016), ASRM POI 2020, ESHRE endometriosis 2022: none retrieved.
- L3, L5 "Authority: Board-certified OB/GYN and RE classification" and "Last reviewed: 2026": unsupported authority and review claims (no named reviewer).
- ICD codes GA30.0, GA34, GA31, GA32, GA30.1, GA30.2, GA34.41 (L56-260): CODE (not checked). Note: GA30.03 is used for GSM in the menopause file; not a conflict across files unless the codes are checked.

Summary: 3 INTERNAL or CROSS-FILE threshold conflicts (oligomenorrhoea boundary; oligomenorrhoea 9 vs ovarian 8; FSH >30 vs >25 for WHO Group III / POI), 1 typo with clinical meaning (permutation), 1 cross-file statement strength (UAE), about 25 UNSOURCED figures, about 15 UNVERIFIED-DOSE items.

---

## 10. womens-health/urogynecology/README.md (331 lines) - read

- L105 vs L106 INTERNAL-CONFLICT (trial attribution): the SISTER trial is cited for Burch colposuspension ("equivalent to MUS at 2 years", L105) and "Stamey/SISTER trial evidence" for the autologous fascial sling (L106). One trial name is attached to two procedures. Verify each claim against its own source.
- L110 vs L166 vs L276 INTERNAL-CONFLICT (code): ICD-11 MF53 is assigned to SUI (L110), MF53.1 to OAB (L166) and MF53.1 to IC/BPS (L276). The file notes the overlap ("shares ICD-11 code space with OAB") but does not resolve it. Two different conditions with the same code.
- L323 vs L325 INTERNAL-CONFLICT (product identity): "Uromune" is listed as an OM-89 family product (L323) and as an oral SL43 product (L325); "SolcoUrovac" is described as a vaginal vaccine (L325). One product name is assigned to two different preparations. Verify product identity against the source.
- L327 INTERNAL-AMBIGUOUS (code): "XA8RE8 (recurrent bacterial cystitis) or GC08 in context": two codes offered with no rule for choosing between them.
- L308 vs menopause file L286 CROSS-FILE conflict (statement strength): this file says vaginal oestrogen is "safe in breast cancer survivors (BFS guidance 2022)"; the menopause file says topical oestrogen "may be cautiously used ... after specialist discussion" for a history of breast cancer. Different strength of claim on the same question. Queue (CRQ-024).
- L59 vs L62 vs L63: mesh and sacrocolpopexy statements are consistent (mesh suspended / not recommended outside research); however, "as of 2025" (L63) and "NHS England mesh pause guidance 2018-2025" (L331) are date-sensitive and the current status must be checked before reuse. STALE-risk.
- L104 MUS "SUSPENDED in UK NHS" and "can only be performed by named high-volume surgeons in approved centres ... with written patient consent": the paragraph states both suspension and conditional performance. Restate the current status with a date.
- L3 "Content accurate as of 2025" and L3 "IMMDS Review noted": STALE and unsupported currency claim.
- L9, L15, L74, L122, L174, L199, L206, L230, L233, L241, L245, L284, L287, L290, L293, L285 (plus L15 each vaginal delivery ~1.2x, L15 lifetime surgery 12-19%): UNSOURCED figures.
- L86 PVR ">150 mL abnormal": UNVERIFIED threshold.
- L93 PFMT "8 contractions x 3 sets/day; NNT 3-5"; L95 fluids "1.5-2 L/day"; L135 bladder training "6-week programme": UNVERIFIED-DOSE and UNSOURCED figures.
- L100 duloxetine: "licensed in UK for moderate-severe SUI", "reduces leakage ~50%", "second-line in NICE", "not FDA-approved for SUI": regulatory and guidance claims UNVERIFIED (CRQ-026). No dose given.
- L163 botulinum toxin "100 units for OAB; 200 units for neurogenic DO; ~20 sites; retention ~6%; NICE recommended; first-line in neurogenic DO with MS": UNVERIFIED-DOSE and figure (S-12 class; CRQ-012).
- L162 PTNS "12 weekly 30-minute sessions": UNVERIFIED-DOSE.
- L146-159 antimuscarinic and beta-3 agent statements (Beers criteria; MATCH study; vibegron FDA 2020; SYNERGY trial): UNVERIFIED claims.
- L213 VVF "presents 7-14 days post-op": UNVERIFIED clinical claim.
- L217 catheter drainage "4-6 weeks"; L218 "3-6 months" tissue maturation: UNVERIFIED-DOSE class (duration).
- L256 amitriptyline "10-75 mg nocte"; L257 hydroxyzine "25-50 mg nocte"; L258 pentosan "100 mg TDS" with ophthalmology monitoring "after 3 years"; L263 DMSO "50 mL" "6 weekly": UNVERIFIED-DOSE (CRQ-012 class; the pentosan maculopathy monitoring claim is safety-relevant).
- L258 "only FDA-approved oral treatment for IC/BPS": regulatory claim UNVERIFIED.
- L307 D-mannose 2 g daily ("equivalent to nitrofurantoin", Kranjcec 2014): UNVERIFIED-DOSE and comparison claim.
- L312-314 antibiotic prophylaxis doses (nitrofurantoin 50-100 mg nocte for 6-12 months; trimethoprim 100 mg nocte "where resistance <20%"; cefalexin 125-250 mg; post-coital single doses; 3-day self-start): UNVERIFIED-DOSE and duration (CRQ-027). The 6-12 month nitrofurantoin duration is safety-relevant.
- L318 methenamine 1 g BD (Lee BMJ 2022): UNVERIFIED-DOSE.
- L319 "requires acid urine (avoid sodium bicarbonate)": UNVERIFIED clinical rule.
- L331 sources: cited, none retrieved.
- L3, L331 IMMDS Review 2020 and NICE NG123 "2019 updated 2021": citation dates to check.

Summary: 3 INTERNAL-CONFLICT items (SISTER trial attribution; MF53 code reuse; Uromune identity), 1 code ambiguity, 1 cross-file statement-strength conflict (vaginal oestrogen in breast cancer), 3 date-sensitive policy statements (mesh, MUS), about 25 UNSOURCED figures, about 25 UNVERIFIED-DOSE items.

---

## 11. womens-health/womens-mental-health/README.md (297 lines) - read

- L3 "Content accurate as of 2025": unsupported currency claim (STALE-risk). Same pattern as urogynecology L3.
- L228 vs L297 INTERNAL-CONFLICT (guideline ID): body cites "NICE NG23 (Menopause, 2015; reviewed 2019)"; footer cites "NICE CG23 (Menopause)". One guideline, two IDs. Verify the ID against the source.
- L230 INTERNAL-AMBIGUOUS: "Oestrogen alone (combined transdermal)": "alone" and "combined" are contradictory terms in the same phrase. Restate the regimen.
- L145 INTERNAL-AMBIGUOUS: "norethisterone > dydrogesterone risk of re-trigger" has an unclear comparison direction. Restate.
- L281 vs L282 vs L273 INTERNAL-CONFLICT (code reuse): ICD-11 8E49 is assigned to ME/CFS (L281) and, as a range 8E49.0-8E49.2, to FND (L282); L273 gives FND as 8E49 separately. Two conditions share one code in the file. Verify against ICD-11.
- L102 ICD-11 "6E21" for postpartum psychosis: code not checked (CODE-UNVERIFIED).
- Other ICD-11 codes in the file (6B00, 6B01, 6B02, 6B20, 6B40, 6B80-6B84, GA34.41, 6C20, MG30.01, GA34.8, DA92, 8E49): all CODE-UNVERIFIED. DA92 for IBS and GA34.41 for PMDD are not checked against ICD-11.
- L212 fluoxetine 60 mg "FDA/NICE-approved for BN" and L213 lisdexamfetamine "FDA-approved for moderate-severe BED": regulatory and dose claims UNVERIFIED-DOSE; Yasmin/Yaz "FDA-approved for PMDD" (L140) is a regulatory claim UNVERIFIED.
- L290 duloxetine "FDA-approved" for fibromyalgia and "IBS"; milnacipran "FDA-approved" for fibromyalgia: regulatory claims UNVERIFIED (the IBS indication claim for duloxetine is the one to check first).
- L135 SSRI luteal dosing "day 14 to day 2 of next cycle": UNVERIFIED-DOSE schedule.
- L145 "addback HRT required beyond 6 months": UNVERIFIED clinical timing (CRQ class).
- L154 calcium carbonate "1200 mg/day"; L155 pyridoxine "<=100 mg/day"; L153-156 herbal (agnus castus): UNVERIFIED-DOSE and efficacy claims.
- L214 inpatient thresholds "BMI <13-14": UNVERIFIED clinical threshold; safety-relevant (admission decisions). Add to CRQ queue.
- L100 lithium prophylaxis "from 34 weeks or immediately post-delivery": UNVERIFIED-DOSE and timing claim (safety-relevant; citation "Austin 2016; NICE" not retrieved).
- L67 "Paroxetine: Avoid in first trimester (cardiac malformation signal, though weak)" and L68 "neonatal adaptation syndrome ... MUST inform neonatology": drug-safety statements with no source. Queue.
- L64 sertraline "preferred in UK (NICE CG192)": guidance attribution UNVERIFIED.
- L69 PPHN "~0.2-0.3% vs baseline 0.1%": UNSOURCED figure.
- L15 perinatal anxiety "15-20%"; L45 prenatal depression "10-15%"; L46 PND "10-15%" and "onset 2-8 weeks"; L47 baby blues "~50-70%" and "days 3-5": UNSOURCED figures.
- L79 PPP risk "~25-50%" for first-time mothers with bipolar; "previous PPP (50% recurrence)": UNSOURCED figures, safety-relevant (prophylaxis decisions).
- L80 "1-2 per 1,000 deliveries": UNSOURCED.
- L108 PMDD "2-5%"; L138 SSRI response "~60-70%"; L145 GnRH ">90%": UNSOURCED figures.
- L173 "Debriefing immediately post-birth: NOT recommended (Cochrane)": claim with no retrieved citation.
- L175 SSRI "NICE CG26" for PTSD: guideline number not in the footer; UNVERIFIED citation.
- L184 "SMR ~5.9" and "~5-10% mortality at 10 years": UNSOURCED figures.
- L193 "amenorrhoea in >80% of women with AN": UNSOURCED.
- L220 "2-4x more likely ... (SWAN study)": UNSOURCED figure with a study name only.
- L240 NPSLE "~50%" and "9:1": UNSOURCED. L243-L249 SLE neuropsychiatric percentages: UNSOURCED.
- L255 hydroxychloroquine "neuroprotective in NPSLE; reduces cognitive decline progression": UNVERIFIED clinical claim.
- L266 prevalence figures (fibromyalgia 3.4%, IBS 2:1, CFS 3:1, 2-10:1): UNSOURCED.
- L287 "CBT ... fibromyalgia, IBS, CFS (NICE CG53)": CG53 is the ME/CFS guideline in the file's own footer; citing it for SSD, fibromyalgia and IBS is over-broad. UNVERIFIED citation scope.
- L297 footer "SIGN 141 (Perinatal Mental Health)" and "NICE NG28 (FND)": guideline numbers not checked; SIGN number for perinatal mental health to be verified.
- Safety gap (not a correction): L49 lists self-harm and suicidal thoughts as presentation, but the file states no emergency or crisis pathway for suicidal ideation in perinatal depression or postpartum psychosis (L91 gives psychiatric emergency for PPP only). Record as CRQ item for owner decision on the pathway wording.

Summary: 2 INTERNAL-CONFLICT items (NICE menopause ID; ME/CFS and FND code reuse), 2 INTERNAL-AMBIGUOUS items, 1 over-broad citation scope (CG53), 1 date-sensitive currency claim, about 30 UNSOURCED figures, about 12 UNVERIFIED-DOSE or regulatory claims, 1 safety pathway gap, about 12 CODE-UNVERIFIED ICD-11 codes.

---

## 12. pediatric-health/growth-and-development/growth-standards/README.md (424 lines) - read

Method: prose read in full (lines 1-9, 190-197, 405-424); the twelve numeric tables (six WHO 0-24 months, six Fenton 22-50 weeks GA) were checked by script for: row count, age or GA sequence with no gaps, column order (-2SD < -1SD < median < +1SD < +2SD; P3 < P10 < P50 < P90 < P97), and row-to-row increase. Individual cell values were NOT compared with the published WHO or Fenton tables (no source retrieved; header L6 itself says a spot-check is recommended before clinical use).

- Structure: WHO tables 25 rows each (0-24 months); Fenton tables 29 rows each (22-50 weeks GA). No gaps, no column-order errors, no non-monotonic rows found. PASS on structure only.
- L6 provenance: "patient-education grade until clinician-reviewed"; "spot-check ... recommended before clinical use": the file says the numbers are unverified. Keep as UNVERIFIED-TABLE in the register.
- L6 "Exported from the GuardianNest app data files (src/constants) on 2026-10-16": provenance is an app export; GuardianNest licence is UR/M-item (owner question).
- L3 and L193-197 WHO attribution: "WHO Child Growth Standards (2006)": cited; no retrieval.
- L410-416 Fenton attribution: "BMC Pediatrics 2013;13:59; doi:10.1186/1471-2431-13-59; open access (CC BY 2.0)": licence claim UNVERIFIED (check against the DOI record before reuse).
- L418-420 "40 weeks GA ~ term birth"; "At 50 weeks the infant is ~10 weeks corrected and transitions to WHO growth charts": the transition rule (50 weeks GA to WHO) is a clinical reference rule with no source; UNVERIFIED clinical rule. Note the inconsistency to check: Fenton tables are for preterm infants, and the file states the table is "to support corrected-age tracking" for 41-50 weeks (post-term), which is a use the Fenton chart was not designed for. UNVERIFIED use-case.
- L422-423 DISCLAIMER "Do NOT use for diagnostic decisions without clinician review": keep; consistent with the provenance note.
- Coverage gaps (not errors): no weight-for-length, BMI-for-age, or WHO 24-60 month tables in this file; the 0-24 month WHO tables are listed as "Child Growth Standards" without a note on the age range beyond 24 months. Owner or Future decision whether 24-60 month content belongs here.
- Inconsistency to check: L8 heading "WHO Child Growth Standards, 0-24 months" and L3 "Classification Authority: WHO Child Growth Standards (2006)" are consistent; no conflict found.
- Cross-file: none checked in this batch.

Summary: 0 structural errors; 12 numeric tables UNVERIFIED-TABLE (spot-check pending); 1 licence claim UNVERIFIED; 1 use-case UNVERIFIED (Fenton for post-term corrected age); 1 clinical transition rule UNVERIFIED; coverage gap on 24-60 month WHO tables.

---

## 13. pediatric-health/growth-and-development/developmental-milestones/README.md (254 lines) - read

Method: prose and footer read in full; three tables counted by script (typical 89 rows, premature 70 rows, Down syndrome 35 rows; all equal to their headers); domain values compared across the three tables by milestone name.

- L8 "Typical milestones (89)", L109 "(70)", L184 "(35)": row counts match. PASS.
- L252-253 "All 89 milestone entries from cdc-milestones.ts are referenced where delays are documented": the DS table has 35 rows and the premature table 70; the sentence is ambiguous (references "where delays are documented" are a subset). Restate.
- L61 INTERNAL-MISMATCH (name vs description): milestone "Knows body parts" (18 months) has description "Knows what ordinary things are for (phone, brush, spoon)". The name and the description describe different skills.
- L84 vs L95 INTERNAL-DUPLICATE: "Tells stories" appears twice, as social at 48 months (L84) and language at 60 months (L95). Two milestones share one name.
- DOMAIN MISMATCH "Picks up with fingers": typical table cognitive (L41), premature table cognitive (L158), Down syndrome table motor (L197). One milestone, two domains.
- L93 "Aware of gender and can tell what is real vs make-believe": wording is unclear; the milestone name "Knows gender" describes two skills. Restate.
- L193 vs L194 INTERNAL-CONFLICT (walking): the Down syndrome delay for "First steps" and "Walks independently" is given as 10-24 months (delay), but the footer text on the same row says the independent walking age range is 13-48 months (age, not delay). An age range of 13-48 months with a typical age of ~12-15 months implies delays of about 1-36 months. Restate as one measure.
- L221 INTERNAL-CHECK (toilet training): delay range 24-60 months is given alongside "median age ~48-72 months". With a typical milestone of 48 months (L91), a median of 48-72 gives a delay of 0-24 months, not 24-60. Check the arithmetic against the source.
- L199 "hearing loss occurs in ~75% of children with DS": UNSOURCED figure in a table note.
- L193 "AAP recommends atlantoaxial instability evaluation before contact sports/gymnastics": safety-relevant clinical statement; no source retrieved. Bull 2011 (cited in L3 and L237) is the likely source; the wording must match the source before reuse. SAFETY-HIGH candidate (CRQ).
- L188-223 DS delay ranges and notes ("Early PT recommended", "AAC can bridge gap", "Adaptive tricycles commonly used", "visual-spatial processing often an area of strength"): UNSOURCED descriptive claims; the header L247 says the ranges are "derived from peer-reviewed studies" without listing which study gives which range (UNVERIFIED-TABLE).
- L240-241 corrected-age rule: "up to 24 months corrected age for motor/cognitive milestones, up to 36 months for language, per AAP guidance". The table column (L111-182) follows this rule for language (36) and motor/cognitive/social/self-care (24). The rule is attributed to "AAP guidance" with no specific document; the cited 2004 AAP paper is titled "Age Terminology During the Perinatal Period". Whether the 24/36 rule is in that paper is UNVERIFIED. Owner or Future decision: do not reuse the correction rule until the document is retrieved.
- L247-249 "Ranges are NOT diagnostic thresholds": good disclaimer. Keep.
- L250 "Four Laws gate required on all AI output using this data": governance pointer; keep.
- L106 "CDC Learn the Signs. Act Early. (updated 2022)" and L3: cited; not retrieved. Standard milestone wording and ages not verified.
- L3 cites "Bull MJ, Pediatrics 2011" as classification authority but L237 cites it as "Health supervision for children with Down syndrome"; consistent.
- SAFETY GAP (not a correction): the typical-milestones table (L10-100) has no "when to seek evaluation" or red-flag column, and the file gives no referral threshold for missed milestones. CDC's programme framing is "act early" but this file contains no referral wording. Owner or Future decision; add to CRQ and to the S-register as a gap candidate, not as a medical correction.
- Provenance: L6 "Treat as patient-education grade until clinician-reviewed": keep.

Summary: 0 count errors; 2 name/domain conflicts (Tells stories; Knows body parts vs description); 1 domain mismatch (Picks up with fingers); 1 walking-age conflict (delay vs age); 1 toilet arithmetic to check; 1 AAI safety statement (HIGH candidate); 1 corrected-age rule with unclear source; 1 referral-threshold gap; about 6 UNSOURCED figures.

---

## 14. pediatric-health/injury-prevention/child-safety-reference/README.md (344 lines) - read in full

Provenance (L6): attribution is at category level only ("not per-statement"), so no individual statement can be traced to a source from this file. Every item below is UNVERIFIED unless a retrieved source says otherwise. Safety-relevant items are marked.

Internal conflicts and ambiguities (highest priority):
- L40 vs L305 INTERNAL-CONFLICT (infant CPR sequence): L40 says start infant CPR, then "Call 911 immediately"; L305 says "Call 911 (or have bystander call) before starting CPR". The sequence for a lone rescuer of an infant is not stated consistently. SAFETY-HIGH; CRQ.
- L305 vs L315: infant rule is "call before starting CPR"; child rule is "if alone, give 2 minutes of CPR before calling". The difference may be intended (age-specific), but the file does not say so. SAFETY-HIGH; CRQ.
- L239 vs L240: L239 says infant car seats, bouncers and swings are "NOT safe sleep surfaces", L240 says if a baby falls asleep in a carrier, "move to a flat surface within 30 minutes". The 30-minute allowance implies sleep in a carrier is acceptable for a period. SAFETY-HIGH; CRQ.
- L130 INTERNAL-AMBIGUOUS (fall threshold): "fall from height greater than 3 feet (or their height)": the threshold changes with the child's height and the rule does not say which applies when they differ. SAFETY-HIGH; CRQ.
- L123 INTERNAL-OVERLAP: toddler area "(2-5)" and older "(5-12)" share age 5.
- L271 vs L264 (age bands): seat-stage age ranges overlap (booster 4-12, seat belt 8-12). Ages are approximate and labelled "approx."; low priority.
- L30 and L187: button battery "2 hours" repeated in two sections; consistent with each other, UNVERIFIED.
- L180 "Do NOT give milk, water, or food unless directed": a blanket instruction with no source. UNVERIFIED; SAFETY-HIGH (poison advice; CRQ).
- L177 Poison Control number "1-800-222-1222": a public number; verify against a retrieved source before reuse (it is a US number only; the file has no note for other countries, and the app is multi-language).

Safety-relevant numeric and threshold claims (all UNVERIFIED):
- L67 "120 F (49 C) maximum ... scalds in under 5 seconds at 130 F"
- L83 "run cool water for 10-20 minutes"
- L87 burn criteria: "burns larger than child's palm" and "any burn in a child under 5 with full-thickness appearance" are two criteria; the list places them in one sentence with no age rule for the palm criterion. Clarify.
- L112 "window guards limit opening to less than 4 inches"; L120 "9-12 inches of wood chips, mulch, or sand"; L149 "at least 4 feet high" pool fencing: figures with no source.
- L131-132 head bump "golf ball" size and "returns to normal within 30 minutes": referral thresholds, UNVERIFIED; SAFETY-HIGH.
- L141 "less than 1 inch of water in under 2 minutes": UNVERIFIED figure.
- L168 secondary drowning "hours after": clinical claim; UNVERIFIED; SAFETY-HIGH.
- L218 "reduce SIDS risk by up to 50%"; L232 "smoking triples SIDS risk"; L252 "5x safer than forward-facing"; L260 "reduces forward head movement by 4-6 inches": UNSOURCED figures; SAFETY-MEDIUM (public messaging).
- L225 "68-72 F (20-22 C)"; L226 "room-sharing at least 6 months, ideally 12"; L227 pacifier claim: UNVERIFIED.
- L234 "vaccinated babies have lower SIDS rates": UNSOURCED; relevant to S-4 (immunisation omissions) because the same statement is used in the immunisation context.
- L253 "rear-facing minimum 4 lbs" and "seats start at 5-22 lbs": UNVERIFIED and seat-specific.
- L274 and L275 "back seat safest under 13" and "never active airbag in front of a child under 13": consistent with each other; UNVERIFIED.
- L283 "expiration 6-10 years": UNVERIFIED; L282 "replace after any moderate or severe crash": UNVERIFIED.
- L291 "Seizure lasting more than 5 minutes, or first-ever seizure" as a 911 criterion: UNVERIFIED threshold; SAFETY-HIGH.
- L309 "push down approximately 1.5 inches" (infant) and L318 "at least 2 inches" (child): UNVERIFIED.
- L320 "AED pediatric pads/mode for children under 8": age threshold UNVERIFIED; SAFETY-HIGH.
- L332 "ice 20 minutes on, 20 off": UNVERIFIED.
- L338 "hydrocortisone cream 1%" in the kit: no age limit stated for infants; UNVERIFIED; SAFETY-HIGH (kit contents for infants).
- L340 "acetaminophen or ibuprofen": no age or weight limit stated for ibuprofen in infants. Cross-reference S-3 (ibuprofen age, CRITICAL). SAFETY-HIGH.
- L343 "restock the kit every 6 months": UNVERIFIED.

Coverage gaps (not medical corrections):
- No age limit for OTC medicines in the kit list (L340, L338).
- No statement of when to call emergency services for choking in an infant who is conscious but cannot cry or breathe beyond what L45 says; L45 covers children only. Clarify.
- No Poison Control or 911 wording for non-US users; the file is one of four language versions, and the translations may repeat US numbers. Check in the translations.

Summary: 0 structural issues; 5 internal conflicts or ambiguities marked SAFETY-HIGH (CPR sequence infant vs child, carrier sleep rule, fall height threshold, drink advice, car-seat overlap is low); about 35 UNVERIFIED thresholds or figures; 1 cross-reference to S-3; 1 cross-reference to S-4; no sources listed beyond category attribution.

---

## 15. pediatric-health/translations/de/README.md (586 lines) - read in full

Provenance (L3): "Not clinically reviewed by a native-speaking clinician." Entries: 25 (headings L15-L561), matching the English entry count in the header of the other translations. No German clinical reviewer named.

Cross-file and within-file conflicts (confirm the register evidence):
- S-3 CONFIRMED: L22 "Ibuprofen (ab 3 Monaten)" (fever entry) vs L321 "Ibuprofen (ab 6 Monaten)" (teething entry). The conflict is inside the German file as well as with English.
- S-8 CONFIRMED: L46 "Hustenbonbons, Hustensafte oder Schnupfenmittel ... bei Kindern unter 6 Jahren" (cold entry); English file states under 4 years.
- S-9 EXPANDED: wet-nappy thresholds in the German file are internally inconsistent: L92 and L161 "weniger als 4-6 nasse Windeln" as a dehydration sign; L205 "weniger als 4 nassen Windeln" as a sign of dehydration; L274 "mehr als 4-6 nasse Windeln" as adequate intake; L280 "Weniger als 4 nasse Windeln" as a warning. The adequate-intake value (more than 4-6) and the warning value (fewer than 4) leave 4-6 as a grey zone that the file does not resolve. English file: at least 6. Fil file: fewer than 4. Three values across three texts.
- S-5 EXPANDED: L519 "ideale und sichere Schlaftemperatur liegt bei 18-20 C"; English safe-sleep text 68-72 F (20-22 C). Cross-language conflict on room temperature (the English value is itself flagged in S-5).
- S-16 CONFIRMED FOR SCOPE: L270 feeding volumes (45-90 ml to 480-720 ml) are UNVERIFIED-DOSE; the file gives no source for the table.
- SAFETY-HIGH NEW (proposed S-18, not yet in SAFETY_AUDIT.md): L546 "Oberkoerper des Kinderbettchens leicht erhoehen (nicht die Matratze kippen - Schraegstellung unter dem Bettgestell)" recommends raising the head of the cot for reflux. The same file (L184, L186) and the English safe-sleep text require a firm, flat, level surface. Incline advice for infant sleep conflicts with the flat-surface rule. Owner decision and clinical review required.
- SAFETY-HIGH NEW (proposed, part of S-18 family or separate): L548 "Saeurereduktionsmittel (Ranitidin/PPI)". Ranitidine is named as an option for infant reflux; its market status must be checked against the current BfArM record before any reuse. UNVERIFIED; likely outdated drug reference.
- SAFETY-HIGH (infant choking wording): L576 "Erstickung ... sofort Heimlich-Manoever/Rueckenschlaege bei Saeuglingen anwenden". The Heimlich (abdominal thrust) manoeuvre is not the infant technique in the English file (back blows and chest thrusts, English L36-41). The German sentence can be read as applying abdominal thrusts to infants. Clarify with the source. CRQ.
- SAFETY-HIGH (first aid, infant CPR): L192 "Wiederbelebung beginnen wenn ausgebildet" (if trained) gives no lay instruction for an untrained carer. The English file has a CPR entry; the German file gives none. Coverage gap.
- SAFETY-HIGH (poison contact): L9 "Giftnotruf: 030 19240 (Berlin)" and L586 "Giftnotruf Deutschland (030 19240)": the same number is labelled Berlin in one place and nationwide in the other. The entry scope (DE, AT, CH) has one poison-centre number for Berlin only. Austria and Switzerland have separate numbers, not given. Owner decision on scope; CRQ.
- L9 and L173 numbers: 112 (emergency), 116 117 (on-call doctor) are standard German numbers; UNVERIFIED against a retrieved source.
- L298 and L302 and L482 Telefonseelsorge 0800 111 0 111 (and 112): UNVERIFIED against a retrieved source. The suicide-risk pathway wording (L302) is consistent across the two postpartum entries.
- Baby blues prevalence CONFLICT (cross-file, English mental-health file L47 "~50-70%", days 3-5): L470 "Von 70-80 % aller Muetter erlebt", in the first 2-14 days. Different prevalence; both UNSOURCED. Bare percentage without denominator (rule: no bare percentages in content). CRQ.
- PPD "1 von 7 Muettern" (L292): UNSOURCED figure; English file gives 10-15% (mental health L46). Roughly consistent but not sourced. Note the rule.
- EPDS cut-offs: L296 "ab einem Score von 10 ist eine PPD wahrscheinlich" vs English mental-health L54 "10 = possible; 13 = likely". Statement-strength difference. CRQ.
- Walking milestone range within the file: L222 first steps "zwischen dem 9. und 12. Lebensmonat"; L224 "erste freie Schritte (9.-15. Monat)". Internal range conflict; minor.
- L94 vs L165 ORS age within the file: L94 (vomiting) recommends oral rehydration solution "bei anhaltendem Erbrechen sinnvoll" with no age limit; L165 (dehydration) says ORS "Ab 6 Monaten". Within the same file, the minimum age for oral rehydration solution is stated in one place and absent in the other. SAFETY-HIGH (infants under 6 months). CRQ.
- L165 product names "Infectodiarrstop" and "Oralpaedon": product claims UNVERIFIED.
- L201 fontanelle closure "9.-18. Monat" (anterior), "2-3 Monate" (posterior): UNVERIFIED.
- L205 vs L207: sunken fontanelle with "weniger als 4 nassen Windeln" as one sign; consistent with the threshold conflict above.
- L226 "nicht vor dem 15. Monat... Abklaerung bei 18. Monat": UNVERIFIED threshold; consistent within the file.
- L247 STIKO 2-month list (rotavirus oral; 6-in-1 DTaP-IPV-Hib-HepB; PCV13 or PCV15): listed as current; UNVERIFIED against STIKO-Impfkalender (not retrieved). Note the annual-update claim (L245) is not checked.
- L256 "untroestliches Schreien laenger als 3 Stunden": UNVERIFIED threshold; L256 and L259 consistent.
- L364 "Glyzerin-Zaepfchen (Babylax)": no age limit stated; UNVERIFIED-DOSE and safety-relevant (age-limit gap; S-class to decide).
- L389 SPF: "KEIN Sonnenschutz ... unter 6 Monaten" and "ab 6 Monaten LSF 30+": consistent with English L74-75; both UNVERIFIED. Relates to S-15.
- L362 "ab 6 Monaten: Obst (Pflaumen, Birnen, Pfirsiche)": fruit only, no juice; consistent with the S-1 concern only if the English constipation entry (juice from one month) is corrected. Cross-reference S-1.
- L453 "Eukalyptusoel bei Kleinkindern unter 2 Jahren - nicht anwenden" vs L48 "Eukalyptusoel ... NICHT bei Saeuglingen und Kleinkindern": age boundary differs (under 2 years vs all children under school age wording). Minor; restate once.
- L451 "SICHER (mit Einschraenkungen)" lists chamomile tea for colic from 6 months "begrenzte Evidenz": a safe-category label on an item with limited evidence. Relabel. Also "Ingwer-Tee ab 2 Jahren": UNVERIFIED.
- L453 "Pflanzliche Praeparate ... ohne BfArM-Zulassung": regulatory framing of herbal products is UNVERIFIED.
- L453 "EFSA-Warnung wegen Pyrrolizidinalkaloid-Verunreinigung" (fennel): source claim UNVERIFIED.
- L412 "strenge Eliminations-Diaet (4 Wochen)" maternal elimination: duration UNVERIFIED clinical.
- L430 "ca. 150-200 g pro Woche": UNSOURCED figure.
- L519 "Ventilator ... kann das SIDS-Risiko senken": UNVERIFIED clinical claim.
- L574 untranslated English terms: "Chest pain", "Drooling". Translation defect; fix in translation pass.
- L398 keyword typo "Sonnenscutz"; L472 "Mittelternteile" unclear term; L184 and L186 otherwise consistent.
- L68 "Beim jeder Windelwechsel" grammar: low.
- L78 vs L79 nappy rash timing: "5-7 Tage" vs "nach einer Woche": consistent.
- L77 "Rezept erforderlich" for Candida cream: regulatory and access claim UNVERIFIED (clotrimazole availability differs by country).
- L23 vs L244: "Paracetamol (ab 3 Monaten)" in teething L321 and "konsultieren vor bei unter 3 Monaten" in the cold entry L50: consistent.
- Missing from English entries: no German entry for "green vomit" differences; the German file has a separate green-vomit emergency entry (L490), which is stricter than the vomit entry (L98). Consistent.

Summary: S-3 and S-8 confirmed with line evidence; S-9 expanded to three internal values; S-5 expanded (cross-language); 2 new SAFETY-HIGH candidates (incline sleep advice L546; infant Heimlich wording L576) and 1 outdated drug reference (ranitidine L548) to be routed as a new register item (proposed S-18, owner to number); 1 poison-number scope gap (L9/L586); 1 ORS age conflict within the file (L94 vs L165); about 20 UNSOURCED figures.

---

## 16. pediatric-health/translations/fil/README.md (592 lines) - read in full

Provenance (L3): "Not clinically reviewed by a native-speaking clinician." Entries: 25 (headings L15-L572). Emergency number 911 (L9); DOH 1555 and NCMH 1553 (UNVERIFIED against a retrieved source).

Confirmed register evidence:
- S-2 CONFIRMED with an in-file conflict: L46 (cold entry) "para sa mga bata, maaari ring mag-lagay ng langis ng eucalyptus sa labas ng damit" (eucalyptus oil outside clothing, no age limit). L487 (natural-remedies entry) "Esensyal na langis ... HUWAG ilagay nang direkta sa balat ng sanggol". The German file (L48, L453) says no eucalyptus for infants and under 2 years. Three different rules.
- S-8 CONFIRMED: L48 OTC cough and cold medicine "sa mga batang wala pang 6 na taon" (under 6 years). English says under 4.
- S-9 CONFIRMED and EXPANDED: wet-nappy threshold is internally inconsistent within this file: "wala pang 4 bawat araw" (L90, L237, L312) vs "mas mababa sa 4-6 bawat araw" (L191) vs "higit sa 4-6 basang lampin" as adequate intake (L306, L464).
- S-3 SUPPORT: L22 ibuprofen "higit 6 buwan" (fever) and L353 ibuprofen "higit 6 buwan" (teething). This file agrees with the English file (6 months). The German fever entry (3 months) is the outlier.
- S-5 EXPANDED (cross-language): L552 "pinaka-komportable at ligtas na temperatura ay 18-20 C" (same as German; English 68-72 F, i.e. 20-22 C).
- S-16 SCOPE: L302 infant feeding-volume table is identical to the German table (L270); the same UNVERIFIED-DOSE table is in fil. S-16 names only de and ko; add fil (and check ja) to CRQ-016.

Other conflicts and safety items:
- SAFETY-HIGH L398 "Ang cotton bud enema (pagtusok ng mamantikang cotton bud nang bahagya sa rectum) ay isang panandaliang solusyon - kumonsulta muna sa pediatrician": recommends an oiled cotton-bud rectal procedure for severe constipation in infants, with a "consult first" qualifier. No source. The same entry (L400) says no laxatives or glycerin suppositories without a prescription. The rectal cotton-bud step is a practice that the English file does not contain. Remove from text pending clinical review (CRQ new item; owner decision).
- SAFETY-HIGH L279 vaccine schedule at 2 months: item (1) DPT-HepB-Hib (Pentavalent) "pinoprotektahan laban sa ... hepatitis B" and item (5) "Hepatitis B - ika-2 dosis (ang una ay ibinibigay sa kapanganakan)". Hepatitis B appears twice in the same visit list. Either the pentavalent or the separate dose is wrong, or the schedule double-counts. UNVERIFIED against the EPI schedule (not retrieved). Relate to S-17 (Japanese two-month list): same class of error. CRQ.
- L279 and L281: "libre sa mga pampublikong health center at lying-in clinic ... sa ilalim ng EPI": coverage claim UNVERIFIED.
- SAFETY-HIGH L195 vs L193: oral rehydration solution is for children over 6 months (L195), with plain water excluded under 6 months (L195). Consistent within the file. No conflict.
- L193 vs L201 (dehydration): "walang ihi sa loob ng 8 oras" is listed as EMERGENCY among the severe signs (L193) and as "pumunta sa doktor" (L201) when combined with no tears. The urgency for the same sign differs. Clarify.
- L175 vs L180 (croup, stridor at rest): L175 says "tumawag sa pediatrician o pumunta sa urgent care"; L180 says "Pumunta sa ER kung may stridor sa pahinga". The triage destination for the same sign differs within the entry. SAFETY-HIGH (airway). CRQ.
- L24 and L32 febrile seizure: "higit 5 minuto - 911 agad": UNVERIFIED threshold (same as German).
- L28 fever under 3 months: "EMERGENCY, tumawag agad sa pediatrician o pumunta sa ER": the destination (pediatrician or ER) is ambiguous. Relates to S-7 (English "call 911" vs "call the pediatrician"). Same class.
- L120 and L143 "ilatag ang sanggol nang ligtas sa crib at umalis nang 10-15 minuto" (leave the infant alone in a crib for a 10-15 minute break): no supervision condition stated. UNVERIFIED guidance; supervision gap for an infant. CRQ.
- L138 "Swing - pagsasakay sa kotse, pag-rock sa stroller": car ride suggested as a soothing swing, with no note that a car seat is not a sleep surface (English L239). Low.
- L141 "gumamit ng carrier (skin-to-skin)": no note on the carrier sleep rule (English L240). Low.
- L222 "Sanggol na hindi tumutugon sa pagtulog - 911 agad at simulan ang CPR kung sinanay": same coverage gap as German L192 (no lay CPR instruction for an untrained carer). Coverage gap.
- L233 fontanelle closure "9-18 buwan" (anterior) and "2-3 buwan" (posterior): UNVERIFIED; same as German L201.
- L303-L308: volume table and "HUWAG magbigay ng plain water ... wala pang 6 buwan": same as German.
- L329 and L335: postpartum psychosis to 911: consistent.
- L328 EPDS "10 o mas mataas ... nagmumungkahi ng PPD" (statement strength): English file "10 possible, 13 likely". Cross-file difference (CRQ with the German L296).
- L324 "1 sa 7 bagong ina": UNSOURCED (same as German L292).
- L504 "Ang baby blues ay naranasan ng 70-80% ng mga bagong ina" (bare percentage; same figure as German L470; English mental-health L47 says 50-70%). Cross-file prevalence conflict. Onset: fil L504 "2-3 araw" vs German "2-14 Tagen" vs English "days 3-5": three onset windows. CRQ.
- L446 "elimination diet 2-4 linggo" (fil CMPA): German L412 says 4 weeks. Duration differs across translations; UNVERIFIED clinical duration.
- L442 "ugat ng dugo sa dumi" (blood in stool): translation phrasing unclear. Fix in translation pass.
- L485 "Ginger tea para sa nausea sa mga bata na higit 2 taon" and "Chamomile tea para sa colic" listed under LIGTAS (safe with caution): same category issue as German L451 (limited-evidence item in the safe category). Relabel.
- L485 "Langis ng bawang na pinaluto ... para sa pag-massage sa labas lamang": garlic oil topical massage, no age limit; UNVERIFIED and not in the English file. Review.
- L485 "Malunggay bilang superfoods para sa mga nagpapasuso - ligtas at nutritious": "safe" claim UNSOURCED.
- L487 "Lagundi tea - sa matatanda ... ngunit kailangan ng pag-iingat ... para sa mga bata": UNVERIFIED; no age limit for children.
- L468 "malunggay (moringa) ... limitado pa rin ang siyentipikong ebidensya": consistent with L434 German (limited evidence), but in fil the herb is also suggested as "maaari itong subukan" (may try). Statement strength UNVERIFIED.
- L529 "paggawa ng urong ng bungo" (skull manipulation by traditional healers): flagged as dangerous in L539; good. No conflict.
- L533 "pagpapawis ... pitong araw ... sa katamtamang antas ito ay maaaring nagbibigay ng ginhawa": ambiguous safety statement about maternal heat exposure; the same paragraph names dehydration and hyperthermia. Clarify. Low.
- L372 meconium "unang 1-2 araw": consistent with German.
- L351 "FDA ay nagbababala ... benzocaine": US FDA warning cited in a Philippine entry; sources list "FDA Philippines" (L363). Attribution mismatch: UNVERIFIED.
- L351 "homeopathic teething tablets - babala ng FDA" same attribution issue.
- L468 and L485 "DOST-FNRI", "PITAHC" references: UNVERIFIED citations.
- L592 "Philippine Pediatric Surgery Society" reference: UNVERIFIED citation.
- L117 and L143 etc.: "shaken baby" warnings are consistent and appropriate.
- Missing emergency numbers: 911 is used throughout; the header has 911 only; no regional poison centre number in this file (the German file has one). Coverage gap: poison-control number absent from the Filipino file. Owner decision.
- L570-L592 green vomit entry: consistent with German emergency entry; "ER" destination is stricter than L96 (vomit entry "EMERGENCY 911 o ER agad") — consistent.

Summary: S-2, S-8 and S-9 confirmed with line evidence; S-3 supported; S-5 cross-language conflict confirmed; two new SAFETY-HIGH candidates (rectal cotton-bud procedure L398; HepB duplicated at 2 months L279); one airway triage conflict (L175 vs L180); one supervision gap (L120, L143); the baby-blues prevalence and onset conflict (70-80% vs English 50-70%); about 15 UNSOURCED figures; CPR coverage gap; no poison-control number.

---

## 17. pediatric-health/translations/ja/README.md (854 lines) - read in full

Provenance (L3): "Not clinically reviewed by a native-speaking clinician." Header L9 "25 entries"; the 25 entry headings are present (L14-L825). Emergency number 119 (L10). No poison-centre number in this file. Sources cited per entry (JPN society and ministry names): UNVERIFIED; none retrieved.

Confirmed and extended register evidence:
- S-3 SUPPORT: L22 ibuprofen "生後6か月以上から使用可" (fever). Agrees with English and fil; the German fever entry (3 months) is the outlier.
- S-8 SUPPORT: L60 and L72 OTC cough and cold medicine "4歳未満" (under 4 years). Agrees with English. German and fil say under 6. Three values; the Japanese entry is the only one matching the English. ko to be checked (see section 18).
- S-16 SCOPE EXTENDED AND CONFLICTING: feeding volumes L419-426 differ from the German (L270) and fil (L302) tables in several bands, for example: 4-6 months ja 160-200 ml vs de/fil 120-180 ml; 9-12 months ja 160-200 ml vs de/fil 210-240 ml; 1 year and over ja at most 400 ml of cow's milk vs de/fil at most 480-720 ml; 0-1 month ja 40-80 ml vs de/fil 45-90 ml. Two different tables for the same intake question. At least one set is wrong; no source is attached to either. CRQ-016 to name all four translations (de, fil, ja, ko) and to resolve against one source.
- S-5 EXTENDED: L796 "室温: 18-20 C (冬季) ~ 22-24 C (夏季)": a summer band that differs from the winter band; and L299 (safe-sleep-sids-ja) gives 18-20 C only. Inconsistent within the file, and differs from English (20-22 C) and from de/fil (18-20 C). CRQ-005.
- S-17 DETAIL: L389-L393 two-month list has five items: Hib (4 doses), PCV13 or PCV15 (4 doses), hepatitis B (3 doses; birth dose optional), rotavirus (oral, 2 or 3 doses), DPT-IPV (四種混合, 4 doses). The S-17 register row lists four items and omits DPT-IPV; amend the S-17 row when CRQ-017 is answered. No duplicate HB at two months (contrast fil L279).

Safety-high items:
- SAFETY-HIGH L270 (dehydration): "経口補水液（OS-1、ポカリスエットなど）" lists a sports drink as an oral rehydration solution. The same paragraph (L270) says "スポーツドリンクや果汁は糖分が多いため、乳幼児には適していません" (sports drinks and juice are unsuitable for infants). Internal contradiction on the fluid for infant dehydration. No age limit is stated for ORS; de (L165) and fil (L195) state ORS from 6 months. CRQ new item; owner decision.
- SAFETY-HIGH L574 (constipation): "綿棒浣腸: 先端にベビーオイルをつけた綿棒を肛門に1〜2cm挿入して刺激する" (rectal cotton-bud stimulation with baby oil, insertion 1-2 cm). Same practice appears in fil L398. Not in English or German. The entry then says to ask the doctor or midwife about the correct method (L574). Remove or route to clinical review. CRQ.
- L578 "医師の処方なしに市販の下剤・グリセリン浣腸（大人用）は使用しないでください": consistent with de and fil.
- SAFETY-HIGH L698 "フェンネルティー（大量）... 神経毒性" and L704 "ユーカリ・ペパーミント ... 呼吸を抑制する可能性": consistent with de L453 and English file. L703 chamomile "6か月未満には与えない" (no chamomile under 6 months): a stricter age limit than German (6 months, colic) and fil (none). Cross-language age rule for chamomile to be aligned.
- L704 "原液での皮膚塗布は禁忌（化学熱傷のリスク）": chemical-burn claim UNVERIFIED.
- SAFETY-HIGH L469 (EPDS threshold): "合計9点以上で産後うつ病の可能性が高い". English file: 10 possible, 13 likely. German (L296) and fil (L328): 10 or more. Japanese uses 9. Screening threshold conflict across four texts. CRQ, safety-relevant (referral threshold).
- L467 and L478-L479 suicide and infant-harm wording, emergency route 119 or psychiatric emergency: consistent with the German and fil. L473 "よりそいホットライン 0120-279-338" (24 h line): number UNVERIFIED against a retrieved source; the line is not perinatal-specific.
- L766 (postpartum rest): "産後3週間（21日間）を「産褥期」" describes the puerperium as three weeks. Japanese obstetric usage commonly treats 産褥期 as about six weeks. The term and the duration conflict with usual usage. UNVERIFIED; clinical-terminology review.
- L772 "お宮参り" date ranges: cultural fact, UNVERIFIED; not clinical.
- L809 "音量は50デシベル以下": white-noise volume limit; UNVERIFIED figure.
- L811 blue light and sleep: UNVERIFIED claim.

Other internal and cross-language conflicts:
- Maternity blues onset window: L454 and L729 "産後3〜10日"; L730 in the same entry "出産直後から産後2週間以内" (from birth, within two weeks). Internal conflict within one entry. Cross-language windows: de "2-14 Tagen", fil "2-3 araw", English "days 3-5" (mental-health L47). Four windows. CRQ.
- Baby-blues prevalence: no prevalence figure in ja. de and fil give 70-80%; English gives 50-70%. Cross-language conflict (CRQ, bare percentage rule).
- Postpartum depression prevalence L452 "約10〜15%（7人に1人程度）": UNSOURCED; consistent with English 10-15%; de and fil give "1 in 7" (about 14%). Not a conflict; UNSOURCED.
- Father postpartum depression "約4〜10%" (L741): UNSOURCED figure.
- Wet-nappy adequacy within ja: L671 "1日6枚以上" sufficient; L682 and L437 "1日4枚未満" receive care. The 4-5 band is not addressed (same class as German and fil). Low; note.
- Breast-milk-supply L672 "生後6か月までは週約150〜200g増" and L464 fil and de L430: same bare figure; UNSOURCED.
- SIDS count L289 "年間約100人前後": UNSOURCED figure.
- CMPA prevalence L633 "乳幼児の2〜3%": UNSOURCED. Immune reaction and "3〜5歳頃に自然耐性" (L637): UNVERIFIED.
- ja L403-L405 vaccine reaction thresholds: "38.5 C以上 3日以上" (L402) and "接種後3時間以内の高熱・激しい泣き → 受診" (L405). Two different triggers in one entry; L405 window of 3 hours is not defined in the other language texts. Low; clarify.
- ja L35 (3-6 months: 38.3 C same day) matches de and fil. ja L27 febrile seizure 6 months to 5 years: UNVERIFIED age range; de and fil do not state an age range.
- ja L24 "38.5 C以上で... 解熱薬を検討": antipyretic-start threshold; not in the other texts. Low.
- L53 nasal saline "市販の鼻洗浄液" and L708 "生理食塩水での鼻洗浄" consistent.
- L57 head elevation "目が離せない状態で行い、就寝時は平らに": consistent with the flat-surface rule; contrast German L546 (incline for reflux). Supports proposed S-18 (incline sleep advice).
- L114 "授乳後15〜30分は縦抱き" (upright after feeding): UNVERIFIED timing.
- L119 "噴水様嘔吐 (生後2〜8週)": UNVERIFIED age window. Reading gloss "いもうしうす" for 肥厚性幽門狭窄症 (L119) is unusual; verify the gloss before publication.
- L143 "夕暮れ泣き 生後2〜8週" and L184 "生後6週がピーク": UNVERIFIED; consistent with fil and de.
- L195 "泣き声に限界を感じたら、安全な場所に寝かせて10〜15分休憩": no supervision condition (same gap as fil L120 and L143). CRQ.
- L224 steam "5〜10分": de and fil give 10–15 minutes. Cross-language duration difference; UNVERIFIED.
- L228 "中等症以上ではステロイド薬（デキサメタゾン経口または吸入）": consistent; no dose given.
- L260 urine "6〜8時間以上 (乳児) ... 新生児4〜6時間" and L276 "8時間以上 ... 救急受診": within-entry thresholds are consistent; de L163 and fil L193 treat 8 hours as severe. Consistent.
- L322 "大泉門 生後9〜18か月（平均13か月）" and L327 "小泉門 生後2〜3か月": "平均13か月" is an unsourced mean.
- L362 "1歳6か月（18か月）健診で歩行の確認" and the 18-month walking threshold (L371): consistent with German and fil; the Japanese 18-month checkup is a national programme; UNVERIFIED.
- L389-L393 and L397: vaccine reactions "1〜2日で改善" consistent with German and fil.
- L395 BCG "生後5か月〜8か月未満": UNVERIFIED against the current national schedule.
- L492 teething: "生後3〜12か月の範囲は正常" consistent.
- L503 drooling "生後2〜3か月から" consistent.
- L512 lidocaine and benzocaine warning "厚生労働省が警告": regulatory attribution UNVERIFIED.
- L538 green stool "前乳ばかり" (foremilk) explanation: UNVERIFIED clinical explanation.
- L542 "便色カード（母子健康手帳に付属）... 1〜3": the colour-card claim is a Japanese national document feature; UNVERIFIED.
- L583-L586 constipation red flags: "新生児期に排便が全くない（胎便排泄遅延）→受診": consistent with German and English sense; the 48-hour meconium threshold not stated.
- L601 "38〜40°Cのお湯": bath temperature UNVERIFIED.
- L611 "生後6か月未満の赤ちゃんには日焼け止めの使用は推奨されていません（生後6か月以上から使用可）": consistent with the English and German position.
- L609 "72時間パッチテスト": UNVERIFIED.
- L637 "3〜5歳頃に自然耐性を獲得": UNVERIFIED.
- L668 maternal water intake "1日2L目安": UNVERIFIED.
- L675 IBCLC reference: consistent with German (IBCLC) and fil.

Summary: S-3 and S-8 supported; S-16 conflicting table (four-way); S-5 internal and cross-language; S-17 description incomplete (DPT-IPV omitted); two SAFETY-HIGH items (ORS sports-drink contradiction and infant rectal cotton-bud procedure); EPDS 9-point threshold conflict (SAFETY-MEDIUM to HIGH); chamomile 6-month rule; maternity-blues onset windows (four versions, and internal conflict); postpartum rest duration (3 weeks) terminology; about 20 UNSOURCED figures.

---

## 18. pediatric-health/translations/ko/README.md (588 lines) - read in full

Provenance (L3): "Not clinically reviewed by a native-speaking clinician." Entry headings: 25 (L15-L568). Header numbers: 119 (emergency), 1339 labelled "보건복지부 콜센터" (L9), 1588-1500 labelled "중독정보" (L9, L564). Labels to verify: the 1339 line is issued by a public health agency, and the issuing body named in the label must be checked against the official listing before reuse. Numbers UNVERIFIED against a retrieved source.

Confirmed and extended register evidence:
- S-8 CONFIRMED: L46 "6세 미만 소아에게 일반의약품 기침·감기약 투여 금지". Under 6 years, matching de and fil; English says under 4; ja says under 4. Three values across the translations.
- S-3 SUPPORT: L22 and L324 ibuprofen "6개월 이상" (6 months and over); matches English, ja, fil. Only the German fever entry gives 3 months.
- S-5 EXTENDED: L497 "이상적이고 안전한 수면 온도는 18~20°C" (ideal and safe sleep temperature 18-20 C). Now four translations (de L519, fil L552, ja L796 (winter band), ko L497) state 18-20 C; English states 68-72 F (20-22 C). CRQ-005 to record the cross-language conflict.
- S-16 SCOPE: L273 feeding table is identical to de (L270) and fil (L302). ja (L419-L426) differs. So two tables exist: de=fil=ko, and ja. The agreement of three texts is not independent (likely one source copied). CRQ-016 to name the source for each table.
- S-9 CONFIRMED family: L86 and L164 "하루 4~6개 미만" (dehydration sign), L208 and L166 "젖은 기저귀 4개 미만", L277 "하루 4~6개 이상" (adequate). Same internal conflict as de and fil (4, 4-6, adequate >4-6). CRQ-009.
- S-2: ko L46 "2세 미만 소아에게 유칼립투스 오일 또는 멘톨 사용 금지" and L480: age 2 years; consistent with de L453 but not with fil L46 (eucalyptus outside clothing, no age). Supports the S-2 finding.

Safety-high items:
- SAFETY-HIGH (incline sleep advice, proposed S-18): L524 "수면 시 아기 침대 머리 쪽 약간 높이기 (매트리스 자체를 기울이지 말고 침대 다리 아래에 받침 사용)" (raise the head of the cot slightly with a support under the bed legs). Same reflux advice as de L546. ja L57 states "就寝時は平らに" (flat for sleep). English safe-sleep text requires firm, flat, level (L217). Two translations advise incline for reflux; the English and Japanese texts state flat. Owner decision and clinical review.
- SAFETY-HIGH (ORS identity, with ja L270): L168 "6개월 이상 영아에게는 경구수액(ORS) — 소아용 전해질 음료(페디아라이트, 포카리스웨트 어린이용) 제공 가능". Sports-drink brand named as ORS for infants from 6 months. ja (L270) names a sports drink as ORS and says sports drinks are unsuitable in the same paragraph. CRQ new item.
- SAFETY-HIGH (infant rescue wording, with de L576): L554 "영아 등 두드리기/복부 밀어올리기 응급처치" (back blows and "abdominal thrust" for infants). Infant technique in English (L36-41) is back blows and chest thrusts; abdominal thrusts are the child technique. Clarify the word "복부" (abdomen) against the English. CRQ.
- SAFETY-HIGH (infant CPR, lay carer): L193 "교육받은 경우 심폐소생술 실시" (CPR if trained). Same gap as de L192 and fil L222: no lay instruction for an untrained carer. Coverage gap.
- SAFETY-HIGH (vaccine double count): L250 lists (1) DTaP-IPV-Hib (5-in-1) and (5) DTaP alone "의료기관에 따라 혼합 또는 단독 접종" at 2 months. DTaP appears twice in the same visit list. HepB at 2 months (item 4) is listed as the second dose. Compare fil L279 (HepB double count). UNVERIFIED against the NIP schedule (not retrieved). CRQ-017 (Japanese and Korean schedules).
- SAFETY-HIGH (EPDS): L299 "10점 이상이면 PPD 가능성 있음" (10 or more suggests possible PPD): consistent with English (10 possible). Compare ja L469 (9 or more). Four texts with 10 and one with 9.
- L166 and L174 (dehydration, urine): "8시간 동안 소변 없음" is severe emergency (L166) and "소아과 방문" when combined with no tears (L174). Same as fil L193/L201. Within-entry urgency difference; clarify.

Within-file and cross-language conflicts:
- L225 vs L227 (first steps): "첫 발걸음 9~12개월" (L225) vs "첫 발걸음 (9~15개월)" (L227). Same as de L222/L224. Minor.
- L575 vs L583 (sleep training): L575 says from six weeks the infant can be put down drowsy to learn self-soothing; L583 says no sleep training method suits infants under six months. Internal conflict. Low to medium.
- L295 "약 7명 중 1명" (1 in 7): UNSOURCED, as de and fil.
- L297 "베이비 블루스 ... 출산 후 첫 2주 내" (first two weeks): fourth onset window (de 2-14 days; fil 2-3 days; ja 3-10 days; English days 3-5). Prevalence not given in ko.
- L416 "보리, 미역국 ... 과학적 증거는 제한적" (barley and seaweed soup, limited evidence): UNVERIFIED.
- L460 "4주간 모든 유제품 제거" (four weeks elimination): consistent with de L412 (4 weeks); fil says 2–4 weeks; ja gives no duration. Cross-language duration difference.
- L524 "최소 20~30분 세워 안기": same as de L546; UNVERIFIED.
- L480 "한국 전통 약재(인삼, 쑥 등)": safety unverified; advice to consult doctor (appropriate).
- L564 "중독정보센터 1588-1500" in sources and L9: the number label appears in the header only; verify.
- L577 total sleep hours (14–17 h newborn; 12–15 h 4–11 months; 11–14 h 1–2 years): UNVERIFIED.
- L579 Ferber and "울게 두기" presented as effective: UNVERIFIED efficacy claim (not safety-critical; CRQ low).
- L301 crisis lines: 정신건강 위기상담 1577-0199 and 자살예방상담 1393: UNVERIFIED; only the Korean file lists 1393 (suicide prevention line). Good coverage in Korean; ja and fil use other lines; de uses Telefonseelsorge. Owner decision to standardise per country.
- L252 "예방접종 도우미 (nip.cdc.go.kr)" website domain: UNVERIFIED.
- L329-L332 fever and teething: consistent with other texts.
- L345 "항문 열상(가장 흔한 원인)": UNVERIFIED frequency claim; same as de and ja.
- L349 "3~12 months normal range for first teeth": consistent.
- L387-L392 green vomit: consistent with other texts.

Coverage differences across translations (not a conflict within a single text):
- The 25 entry sets differ. ja and fil cover the same 25 topics. de has no colic and no international postpartum entry and adds reflux and foreign-body entries. ko has no cry-cough, postpartum-mood or international postpartum entry and adds reflux, foreign-body and sleep-training entries. The translations are not mirrors of each other or of the English file; this supports MIGRATION_COORDINATION item M-10 (translations not mirrors).

Summary: S-8 confirmed (ko under 6 years); S-3 supported; S-5 extended across four translations; S-16 two tables (de=fil=ko vs ja); S-9 pattern repeated; proposed S-18 (incline sleep advice) now in two translations, contrary to ja; one ORS-identity conflict (sports drink as ORS in ko L168 and ja L270); one infant rescue wording issue (L554); one vaccine DTaP double count (L250); EPDS 10 vs 9 (ja); about 15 UNSOURCED figures.

---

## Phase 1 line-by-line read: completion note

- Files read in full or by the method stated in each section: 18 of 18 structure-scan files (womens-health 11: sections 1-11; pediatric growth-and-development 2 and child-safety 1: sections 12-14; translations 4: sections 15-18).
- Mechanical checks run: growth tables (12 tables: row counts, sequence, monotonicity; section 12); milestone tables (row counts 89, 70, 35; domain consistency; section 13). Other numeric tables were read as prose, not recounted.
- Items not checked against any source: every figure, dose and ICD code in these files is UNVERIFIED (no source retrieved; see research/sources/SOURCE_REGISTER.md).
- Register follow-up: the S-register (research/safety/SAFETY_AUDIT.md) needs additions (proposed S-18 incline sleep advice; rectal cotton-bud procedure; ORS identity and sports-drink conflict; infant rescue wording; EPDS threshold; DTaP and HepB double counts; maternity-blues prevalence; feeding table; room temperature). Owner to number. The CRQ queue (research/governance/CLINICAL_REVIEW_QUEUE.md) needs matching entries.
