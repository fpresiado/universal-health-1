# Clinical review queue (agent A)

Reviewer status for every entry: NONE ASSIGNED. Nothing in this queue is clinically approved, reviewed or corrected. An entry is a request for a qualified person to check a specific claim. The worker does not decide clinical status.

Each entry states the claim as it appears, the internal conflict (if any), the source status, and the question for the reviewer.

| CRQ | Claim (file, branch) | Safety finding | Question for reviewer | Source status | Reviewer | Status |
|---|---|---|---|---|---|---|
| CRQ-001 | Juice (apple, pear, prune) for babies over about 1 month (pediatric-health constipation.md) | S-1 CRITICAL | Is any juice recommended under 12 months in the target jurisdiction? | UNVERIFIED | none | queued |
| CRQ-002 | Eucalyptus oil "outside the clothing" (natural-remedies, fil) | S-2 CRITICAL | Is any essential oil acceptable near infants? | UNVERIFIED | none | queued |
| CRQ-003 | Ibuprofen from 3 months (fever, de) vs 6 months (en fever and teething) | S-3 CRITICAL | Which age limit applies by jurisdiction and date? | UNVERIFIED | none | queued |
| CRQ-004 | Schedule omissions | CDC schedule addendum July 2, 2025 (U-1) lists RSV monoclonal antibody, HPV, MenACWY, Tdap, MenB. MHLW routine vaccines (2026-05-18 update): maternal RSV 28 to 36 weeks, HPV 12 years, DT 11 years, 2-month set. CONFLICT with file; the two authorities differ on infant RSV product and route. |
| CRQ-005 | Safe-sleep room temperature table 70-72 F "AAP recommended" vs 68-72 F note; TOG rows TODO | S-5 HIGH | Which temperature range and TOG rule apply? | UNVERIFIED | none | queued |
| CRQ-006 | "Fevers do NOT cause brain damage (only above 108 F)" | S-6 HIGH | Is the claim supported at all? | UNVERIFIED | none | queued |
| CRQ-007 | "Any fever under 3 months = call 911" | S-7 HIGH | Which action applies for fever under 3 months? | UNVERIFIED | none | queued |
| CRQ-008 | OTC cough and cold age limit: 4 years (en) vs 6 years (de, fil, ko) | S-8 HIGH | Which age limit applies by jurisdiction and date? | UNVERIFIED | none | queued |
| CRQ-009 | Wet diapers threshold: 6 a day (en) vs fewer than 4 (fil) | S-9 HIGH | Which threshold applies? | UNVERIFIED | none | queued |
| CRQ-010 | Honey 2-5 mL from age 1 | S-10 HIGH | Is a dose appropriate, and by what authority? | UNVERIFIED | none | queued |
| CRQ-011 | Obstetric drug doses (MgSO4, labetalol, dexamethasone, aspirin, calcium gluconate antidote in two forms) | S-11 HIGH | Doses by jurisdiction and date; resolve the antidote wording | UNVERIFIED | none | queued |
| CRQ-012 | Per-drug doses (gyn and menopause) | Clomiphene label: 50 mg daily for 5 days, starting about day 5 (file says day 2 to 6): CONFLICT on start day. Letrozole label: breast cancer indication only, no ovulation dose: NOT SUPPORTED. MPA injection label: 150 mg every 3 months: CONSISTENT. TXA: NHS 2 to 3 times a day, no 1 g dose on page. PARTIAL. |
| CRQ-013 | Perinatal lithium and citalopram | NICE CG192 recommendation 1.4.33 fragment advises against offering lithium in pregnancy unless antipsychotic therapy has been ineffective; "34 weeks" not found; citalopram and PPHN figures not found. PARTIAL (CONFLICT with fragment). |
| CRQ-014 | Dyslipidaemia screening and M-CHAT | AAP autism page and CDC screening page: AAP recommends ASD screening at 18 and 24 months (age CONSISTENT; "required" NOT SUPPORTED). Dyslipidaemia at 4 years: NOT SUPPORTED by retrieved pages. PARTIAL. |
| CRQ-015 | Sunscreen | NHS (U-9, U-10): keep babies under 6 months out of direct sunlight; SPF at least 30 from 6 months. CONSISTENT on age split and SPF; wording differs. |
| CRQ-016 | Feeding volumes and water under 6 months | NHS drinks page (U-11): breast milk only food or drink in first 6 months. Water rule CONSISTENT. Ml-per-feed figures: not in NHS formula page (U-12). PARTIAL. |
| CRQ-017 | Japanese two-month vaccines | MHLW routine vaccine page (2026-05-18 update): rotavirus, 5-in-1, child pneumococcal, hepatitis B from 2 months. Set CONSISTENT; PCV13 or PCV15 valency not stated. PARTIAL. |
| CRQ-018 | EPDS "reverse-scored" label for items 1 and 2 vs option mapping (womens-health perinatal-screening-epds) | C-13 | Scoring rule against the instrument source | UNVERIFIED | none | queued |
| CRQ-019 | Stool-colour Kasai window and "liver failure by age 2" (pediatric stool files) | C-12 | Claim accuracy | UNVERIFIED | none | queued |
| CRQ-020 | Endometriosis classification attribution ("FIGO/ASRM" header vs r-ASRM) | C-10 | Attribution accuracy | UNVERIFIED | none | queued |
| CRQ-021 | Cervical screening guideline citation (NICE NG12) | C-11 | Correct guideline | UNVERIFIED | none | queued |
| CRQ-022 | ORS identity and age: sports drink named as ORS for infants (ko L168 "포카리스웨트 어린이용" from 6 months; ja L270 "ポカリスエット" in the same paragraph that says sports drinks are unsuitable); de and fil state ORS from 6 months; de L94 gives ORS with no age in the vomiting entry | S-20 (proposed) CRITICAL | Which oral rehydration product and minimum age apply | UNVERIFIED | none | queued |
| CRQ-023 | Incline for infant reflux: "raise the head of the cot ... support under the bed legs" (de L546, ko L524) vs flat, level surface (en L217, ja L57 "就寝時は平らに", ja L299) | S-18 (proposed) HIGH | Does any sleep-position incline apply to infants; wording to remove | UNVERIFIED | none | queued |
| CRQ-024 | Vaginal oestrogen "safe in breast cancer survivors (BFS 2022)" (urogynecology L308) vs "cautiously ... after specialist discussion" (menopause L286) | C-cross (statement strength) | One statement, cited to a retrieved source | UNVERIFIED | none | queued |
| CRQ-025 | Rectal cotton-bud stimulation for infant constipation, with baby oil and 1-2 cm insertion (ja L574); "cotton bud enema" with consult-first (fil L398). English and German files do not contain it | S-19 (proposed) HIGH | Remove or route to clinical review; no source given | UNVERIFIED | none | queued |
| CRQ-026 | Duloxetine and other licensing or regulatory claims: duloxetine "licensed in UK for moderate-severe SUI" and "~50%" leakage reduction (urogynecology L100); duloxetine and milnacipran "FDA-approved" for fibromyalgia, duloxetine for IBS (mental-health L290) | S-12 (extension) HIGH | Verify each regulatory claim against the current label | UNVERIFIED | none | queued |
| CRQ-027 | Urinary antibiotic prophylaxis: nitrofurantoin 50-100 mg nocte for 6-12 months; trimethoprim 100 mg; cefalexin 125-250 mg; methenamine 1 g BD; D-mannose 2 g (urogynecology L307-L318) | S-12 (extension) HIGH | Doses and durations by jurisdiction; the nitrofurantoin duration is the safety-relevant item | UNVERIFIED | none | queued |
| CRQ-028 | Infant choking rescue: "Heimlich-Manoever/Rueckenschlaege bei Saeuglingen" (de L576); "Erstickung ... 복부 밀어올리기" (ko L554). English infant technique is back blows and chest thrusts (en L36-41); abdominal thrusts are the child technique (en L47) | S-21 (proposed) HIGH | Confirm the infant technique in the source; correct the wording | UNVERIFIED | none | queued |
| CRQ-029 | Lay CPR coverage: "Wiederbelebung beginnen wenn ausgebildet" (de L192), "CPR kung sinanay" (fil L222), "교육받은 경우 심폐소생술" (ko L193); no lay instruction for an untrained carer; English infant CPR entry (en L303-L311) is not translated | S-22 (proposed) HIGH | Owner decision on coverage; clinical review of a lay CPR text | UNVERIFIED | none | queued |
| CRQ-030 | Two-month vaccine list duplicates: fil L279 lists hepatitis B in the pentavalent and again as the second dose; ko L250 lists DTaP-IPV-Hib (5-in-1) and DTaP alone; ja L389-L393 lists neither duplicate | S-23 (proposed) MEDIUM | Which items are on the schedule at two months, by country and date | UNVERIFIED | none | queued |
| CRQ-031 | EPDS threshold: 9 or more (ja L469) vs 10 or more (de L296, fil L328, ko L299); English file: 10 possible, 13 likely (mental-health L54) | S-24 (proposed) MEDIUM | Which cut-off and wording apply, by the instrument source | UNVERIFIED | none | queued |
| CRQ-032 | Croup stridor at rest: "pumunta sa urgent care" or pediatrician (fil L175) vs "Pumunta sa ER" (fil L180) | S-25 (proposed) HIGH | One triage destination for stridor at rest | UNVERIFIED | none | queued |
| CRQ-033 | No urine for 8 hours: EMERGENCY (fil L193; ko L166) vs "pumunta sa doktor" when combined with no tears (fil L201; ko L174); ja L276 gives emergency at 8 hours | S-26 (proposed) HIGH | One urgency rule for no urine at 8 hours | UNVERIFIED | none | queued |
| CRQ-034 | Child-safety thresholds and sequences (child-safety-reference): button battery "2 hours" (L30, L187); head bump "golf ball" and "30 minutes" (L131-L132); fall "greater than 3 feet (or their height)" (L130); seizure "more than 5 minutes" 911 (L291); AED "under 8" (L320); "give 2 minutes of CPR before calling" if alone (L315) vs infant "call before CPR" (L305) vs "start CPR, call 911 immediately" (L40); sleeping in carrier "move within 30 minutes" (L240) vs not safe sleep surface (L239); poison advice "do not give milk or water" (L180) | S-27 (proposed) HIGH | Each threshold and sequence against a retrieved source | UNVERIFIED | none | queued |
| CRQ-035 | Poison-centre numbers and scope: de L9 "030 19240 (Berlin)" and L586 "Giftnotruf Deutschland"; ko header 1588-1500; English US 1-800-222-1222 only; fil and ja give no poison number; AT and CH not covered | S-28 (proposed) HIGH | Numbers by country; owner decision on scope | UNVERIFIED | none | queued |
| CRQ-036 | Perinatal and PMDD mental-health statements: inpatient BMI "13-14" (mental-health L214); paroxetine first-trimester avoidance (L67); PMDD luteal dosing "day 14 to day 2" (L135); addback HRT "beyond 6 months" (L145); fluoxetine 60 mg for BN (L212); no crisis pathway for suicidal ideation in perinatal depression (L49) | S-29 (proposed) HIGH | Clinical accuracy; owner decision on the crisis wording | UNVERIFIED | none | queued |
| CRQ-037 | Mental-health guideline IDs and codes: NICE NG23 (L228) vs CG23 (footer L297); ICD-11 8E49 for ME/CFS (L281) and for FND (L282); NICE CG53 cited for SSD, fibromyalgia and IBS (L287); SIGN 141 (footer) | C-cross (citation) | Guideline ID and code by the source | UNVERIFIED | none | queued |
| CRQ-038 | Urogynecology code and trial attribution: ICD-11 MF53 used for SUI (L110), OAB (L166) and IC/BPS (L276); SISTER trial cited for Burch (L105) and for fascial sling (L106); "Uromune" listed as OM-89 (L323) and as oral SL43 (L325) | C-cross (citation) | Code, trial and product identity by source | UNVERIFIED | none | queued |
| CRQ-039 | Feeding-volume tables: de L270, fil L302 and ko L273 share one table; ja L419-L426 gives a different table (for example 4-6 months 160-200 ml vs 120-180 ml; 1 year and over at most 400 ml vs 480-720 ml). Extends CRQ-016 | S-16 (extension) MEDIUM | Name one source; retire the other | UNVERIFIED | none | queued |
| CRQ-040 | Room temperature: 68-72 F (20-22 C) in English safe-sleep text vs 18-20 C in de L519, fil L552, ko L497; ja L796 gives 18-20 C in winter and 22-24 C in summer while ja L299 gives 18-20 C only. Extends CRQ-005 | S-5 (extension) HIGH | One temperature band with a source | UNVERIFIED | none | queued |
| CRQ-041 | Baby-blues prevalence and onset: 50-70% and days 3-5 (en mental-health L47); 70-80% and 2-14 days (de L470); 70-80% and 2-3 days (fil L504); 3-10 days and "within two weeks from birth" in one entry (ja L729-L730); 2 weeks (ko L297). Bare percentages without a denominator | C-cross (statement) | Prevalence and onset window from a source; no bare percentage | UNVERIFIED | none | queued |
| CRQ-042 | Development milestones: Down syndrome walking delay range 10-24 months (L193-L194) vs walking age range 13-48 months on the same row; atlantoaxial instability statement "before contact sports or gymnastics" (L193); corrected-age rule "24 months motor, 36 months language" attributed to "AAP guidance" (L240-L241); "Knows body parts" with a function description (L61); "Tells stories" twice; "Picks up with fingers" in three domains | S-(new, AAI row) HIGH for the AAI statement; others MEDIUM | Each item against the source; the AAI wording against Bull 2011 | UNVERIFIED | none | queued |
| CRQ-043 | Growth standards: 12 numeric tables not compared with WHO or Fenton source values (header L6 itself requires a spot-check); Fenton used for post-term corrected age to 50 weeks (L418-L420); CC BY 2.0 licence claim (L412); no 24-60 month WHO tables | C-cross (data verification) | Spot-check against the published tables; licence check | UNVERIFIED | none | queued |
| CRQ-044 | Herbal and home remedies placed in the "safe" category: chamomile tea for colic (de L451, fil L485); garlic oil massage (fil L485); moringa "safe" for breastfeeding mothers (fil L485); chamomile under 6 months (ja L703 "6か月未満には与えない") vs no age limit (fil) | S-10 family (extension) MEDIUM | Category and age rule by source | UNVERIFIED | none | queued |
| CRQ-045 | Ranitidine listed as an infant reflux option (de L548): market status must be checked before reuse; also "PPI" with no age | S-18 (proposed) MEDIUM | Drug reference current or outdated; age rule | UNVERIFIED | none | queued |
| CRQ-046 | Sleep training: "from six weeks, put down drowsy" (ko L575) vs "no sleep-training method suits infants under six months" (ko L583) | C-cross (internal) | One rule by source | UNVERIFIED | none | queued |
| CRQ-047 | Japanese postpartum rest: "産褥期" described as three weeks (21 days) (ja L766); usual Japanese obstetric usage differs | C-cross (terminology) | Terminology and duration from the source | UNVERIFIED | none | queued |

## Queue rules

- An entry closes only when a named qualified reviewer records a decision with a date, and the decision cites a retrieved source. No such entry exists yet.
- Agent-drafted content must never be marked as clinically reviewed or physician-approved.

## Evidence pointers added 2026-12-04 (agent A, source check)

Each CRQ entry above stays OPEN (reviewers 0). The retrieved text for each item is in research/safety/SAFETY_AUDIT.md section 3 and the URLs are in research/sources/CITATION_VALIDATION.md.

| CRQ | Item | Retrieved evidence (status) |
|---|---|---|
| CRQ-001 | Juice for constipation | AAP infant constipation (row 12): apple or pear juice from 1 month, and "not recommended ... under a year"; NHS (row 3): fibre foods, no juice rule. CONFLICT (AAP internal; AAP vs NHS). |
| CRQ-002 | Eucalyptus oil | AAP coughs and colds (row 1): mentholated rub from 2 years. NOT SUPPORTED. |
| CRQ-003 | Ibuprofen age | NHS (U-3): over 3 months, 3 to 6 months if over 5 kg; US OTC label (U-6): under 2 years ask a doctor. CONFLICT across jurisdictions. |
| CRQ-004 | Schedule omissions | CDC schedule addendum July 2, 2025 (U-1) lists RSV monoclonal antibody, HPV, MenACWY, Tdap, MenB. MHLW routine vaccines (2026-05-18 update): maternal RSV 28 to 36 weeks, HPV 12 years, DT 11 years, 2-month set. CONFLICT with file; the two authorities differ on infant RSV product and route. |
| CRQ-005 | Room temperature | AAP safe sleep (row 11): incline over 10 degrees unsafe; room temperature range not found. PARTIAL. |
| CRQ-006 | Brain damage claim | Not found in AAP fever page (row 7). NOT SUPPORTED. |
| CRQ-007 | Fever under 3 months = 911 | AAP fever page (row 7): call the pediatrician; 911 for breathing trouble or seizure over 15 minutes. CONFLICT. |
| CRQ-008 | OTC cough and cold age limit | AAP (row 1): under 4 not recommended; CDC (row 21): under 6 not recommended. AAP and CDC DIFFER; English matches AAP, de/fil/ko match CDC. |
| CRQ-009 | Wet diapers threshold | AAP dehydration (row 6): fewer than six. English consistent; fil fewer than 4 differs. CONFLICT (fil). |
| CRQ-010 | Honey dose | AAP (row 1): 1 year and older, 2 to 5 mL; under 1 year no honey. CONSISTENT. Clinical review still required. |
| CRQ-011 | Obstetric drugs | Magnesium 4 g load and 1 to 2 g/h maintenance match US label (U-7). Other drugs and the calcium gluconate antidote NOT RESOLVED. |
| CRQ-012 | Per-drug doses (gyn and menopause) | Clomiphene label: 50 mg daily for 5 days, starting about day 5 (file says day 2 to 6): CONFLICT on start day. Letrozole label: breast cancer indication only, no ovulation dose: NOT SUPPORTED. MPA injection label: 150 mg every 3 months: CONSISTENT. TXA: NHS 2 to 3 times a day, no 1 g dose on page. PARTIAL. |
| CRQ-013 | Perinatal lithium and citalopram | NICE CG192 recommendation 1.4.33 fragment advises against offering lithium in pregnancy unless antipsychotic therapy has been ineffective; "34 weeks" not found; citalopram and PPHN figures not found. PARTIAL (CONFLICT with fragment). |
| CRQ-014 | Dyslipidaemia screening and M-CHAT | AAP autism page and CDC screening page: AAP recommends ASD screening at 18 and 24 months (age CONSISTENT; "required" NOT SUPPORTED). Dyslipidaemia at 4 years: NOT SUPPORTED by retrieved pages. PARTIAL. |
| CRQ-015 | Sunscreen | NHS (U-9, U-10): keep babies under 6 months out of direct sunlight; SPF at least 30 from 6 months. CONSISTENT on age split and SPF; wording differs. |
| CRQ-016 | Feeding volumes and water under 6 months | NHS drinks page (U-11): breast milk only food or drink in first 6 months. Water rule CONSISTENT. Ml-per-feed figures: not in NHS formula page (U-12). PARTIAL. |
| CRQ-017 | Japanese two-month vaccines | MHLW routine vaccine page (2026-05-18 update): rotavirus, 5-in-1, child pneumococcal, hepatitis B from 2 months. Set CONSISTENT; PCV13 or PCV15 valency not stated. PARTIAL. |

### Added 2026-12-04 from agent B records (batches 13 and 15)

| CRQ | Item | Retrieved evidence (status) |
|---|---|---|
| CRQ-048 | Miscarriage gestational cut-off | NHS miscarriage page: "before 24 weeks"; MedlinePlus miscarriage page: "before the 20th week". Differ. OPEN, reviewers 0. |
| CRQ-049 | Pre-eclampsia aspirin timing (in records med:pre-eclampsia, no dose recorded) | NHS: "every day from week 12 ... if at higher risk"; MedlinePlus: "in the second trimester, if at risk and recommended". Wording differs. OPEN, reviewers 0. |
| CRQ-050 | St John's wort depression evidence (traditional tier) | Agent B evidence "conflicting"; source locator to be given by agent B (UR-31). OPEN, reviewers 0. |
| CRQ-051 | Atrial fibrillation risk-group age (UR-24; claim af-c3-risk-factors now conflicting) | MedlinePlus "especially over 65" vs NHS "55 or older" (both read 2026-12-04). Reviewer to choose one authority per jurisdiction or record both. OPEN, reviewers 0. |
| CRQ-052 | Low back pain chronic cut-off (UR-32; claim lbp-c3-definition-duration now conflicting) | WHO "over 12 weeks" vs MedlinePlus "from three months". OPEN, reviewers 0. |
| CRQ-053 | Licence restriction: WHO website terms (LEGAL, not clinical). WHO source entries (76 of 391 source entries at e01d7c4) carry the website copyright notice: non-commercial use; "explicit, prior authorization" for reproduction or translation of substantial portions (WHO copyright-notice page, read 2026-12-04). CC BY-NC-SA 3.0 IGO status of each fact sheet not verified. | research/governance/LICENCE_REGISTER.md section 1; LEGAL_RISK_REGISTER LR-03. Decision for the owner and a lawyer. OPEN, reviewers 0. |
| CRQ-054 | Licence restriction: publisher copyright on journal abstracts (LEGAL, not clinical). 8 of 14 PubMed records have no copyright field in the efetch record; 6 state publisher copyright. | research/governance/LICENCE_REGISTER.md section 1; LEGAL_RISK_REGISTER LR-03. Decision for the owner and a lawyer. OPEN, reviewers 0. |

## 3. Claim-level entries from the 2026-12-04 integration pass (CRQ-055 onward)

Every conflicting claim, every claim-level UNVERIFIED item and every item recorded as NOT RETRIEVED in the 170 committed records (branch at 3a1b2a5, Batch Q14 included), with priority. Priority HIGH = safety-priority record (folder in the safety list, or claim text on medicines, doses, pregnancy, infants or children, emergencies, poisoning, self-harm, cancer or vaccines). The reviewer type is the clinician type a reviewer needs. No reviewer is assigned. Nothing here is clinically approved.

| CRQ | Claim (record / claim id) | Priority and finding | Question for reviewer | Source status | Reviewer type | Status |
|---|---|---|---|---|---|---|
| CRQ-056 | med:atrial-fibrillation / af-c3-risk-factors | HIGH: conflicting claim; topic entry CRQ-051 / UR-24 | Which statement is current for the target jurisdiction, and should the record show both sources? | two retrieved pages differ (read 2026-12-04) | cardiologist or GP | open, reviewers 0 |
| CRQ-057 | med:hypertension-adult / htn-c2-us-categories | HIGH: conflicting claim; topic entry UR-25 | Which category set is the reference for the record (US stage table or UK thresholds)? State the jurisdiction on the page. | two retrieved pages differ (read 2026-12-04) | cardiologist or GP | open, reviewers 0 |
| CRQ-058 | med:hypertension-adult / htn-c3-uk-thresholds | HIGH: conflicting claim; topic entry UR-25 | Which UK threshold statement is current, and should the record show the stage table or only the usual threshold? | two retrieved pages differ (read 2026-12-04) | cardiologist or GP | open, reviewers 0 |
| CRQ-059 | med:diabetes-type-1 / t1d-c2-causes | HIGH: conflicting claim; topic entry UR-27 | Does the WHO statement that type 1 diabetes cannot be prevented conflict with the other source, or is it a framing difference (UR-27)? | two retrieved pages differ (read 2026-12-04) | endocrinologist or GP | open, reviewers 0 |
| CRQ-060 | med:low-back-pain / lbp-c3-definition-duration | HIGH: conflicting claim; topic entry CRQ-052 / UR-32 | Which statement is current for the target jurisdiction, and should the record show both sources? | two retrieved pages differ (read 2026-12-04) | rheumatologist or orthopaedic clinician | open, reviewers 0 |
| CRQ-061 | med:miscarriage / mc-c1-definition-nhs | HIGH: conflicting claim; topic entry CRQ-048 / UR-29 | Which statement is current for the target jurisdiction, and should the record show both sources? | two retrieved pages differ (read 2026-12-04) | obstetrician or midwife (neonatal: neonatologist) | open, reviewers 0 |
| CRQ-062 | med:miscarriage / mc-c2-definition-medlineplus | HIGH: conflicting claim; topic entry CRQ-048 / UR-29 | Which statement is current for the target jurisdiction, and should the record show both sources? | two retrieved pages differ (read 2026-12-04) | obstetrician or midwife (neonatal: neonatologist) | open, reviewers 0 |
| CRQ-063 | med:pre-eclampsia / pe-c8-aspirin-timing-nhs | HIGH: conflicting claim; topic entry CRQ-049 / UR-30 | Which statement is current for the target jurisdiction, and should the record show both sources? | two retrieved pages differ (read 2026-12-04) | obstetrician or midwife (neonatal: neonatologist) | open, reviewers 0 |
| CRQ-064 | med:pre-eclampsia / pe-c9-aspirin-timing-medlineplus | HIGH: conflicting claim; topic entry CRQ-049 / UR-30 | Which statement is current for the target jurisdiction, and should the record show both sources? | two retrieved pages differ (read 2026-12-04) | obstetrician or midwife (neonatal: neonatologist) | open, reviewers 0 |
| CRQ-065 | med:st-johns-wort / sj-c1-depression-evidence | HIGH: conflicting claim; topic entry CRQ-050 / UR-31 | Which statement is current for the target jurisdiction, and should the record show both sources? | two retrieved pages differ (read 2026-12-04) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-066 | med:acupuncture-chronic-pain / ac-c1-chronic-pain-ipd-2012 | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-067 | med:acupuncture-chronic-pain / ac-c2-chronic-pain-ipd-update-2018 | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-068 | med:acupuncture-chronic-pain / ac-c3-nhs-service-statement | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-069 | med:curcumin-turmeric / tc-c1-knee-oa-umbrella-review | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-070 | med:curcumin-turmeric / tc-c3-traditional-use | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-071 | med:ginger / gi-c1-pregnancy-nausea | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-072 | med:ginger / gi-c2-pregnancy-safety-outcomes | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-073 | med:ginger / gi-c3-chemotherapy-nausea-subgroup | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-074 | med:ginkgo-biloba / gk-c1-dementia-prevention-rct | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-075 | med:ginkgo-biloba / gk-c2-dementia-prevention-meta-analysis | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-076 | med:st-johns-wort / sj-c2-traditional-use | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-077 | med:st-johns-wort / sj-c4-mechanism-and-variability | HIGH: claim-level UNVERIFIED: no source retrieved for the specific statement (safety-relevant: herbal, pregnancy, medicine interaction or toxicity) | Is there a source for this statement, and is the statement true for the product or use described? Until then the claim stays unsourced. | no retrieved source for this claim (see the record limitations text) | clinical pharmacist or pharmacologist (herbal/supplement safety) | open, reviewers 0 |
| CRQ-078 | med:miscarriage / mc-g1-scope-ng126 | HIGH: NOT RETRIEVED: NICE NG126 (ectopic pregnancy and miscarriage) recommendations not extracted | Recommendations 1.9 to 1.12 are now retrieved (chapter management-of-miscarriage, HTTP 200, last updated 17 June 2026). Reviewer: do the doses in 1.9.2 (progesterone 400 mg twice daily), 1.11.1 (mifepristone 200 mg then misoprostol 800 micrograms) and 1.11.3 (misoprostol 600 micrograms) match the intended use and jurisdiction? Not recorded as clinical guidance by the worker. | NICE NG126 chapter management-of-miscarriage retrieved 2026-12-04 (HTTP 200; CITATION_VALIDATION section 10). Record text routed to agent B (B-NG126). | obstetrician or midwife (neonatal: neonatologist) | open, reviewers 0 |
| CRQ-079 | med:miscarriage / mis-g-not-covered-phase3 | HIGH: NOT RETRIEVED: NICE NG126 (ectopic pregnancy and miscarriage) recommendations not extracted | Recommendations 1.9 to 1.12 are now retrieved (chapter management-of-miscarriage, HTTP 200, last updated 17 June 2026). Reviewer: do the doses in 1.9.2 (progesterone 400 mg twice daily), 1.11.1 (mifepristone 200 mg then misoprostol 800 micrograms) and 1.11.3 (misoprostol 600 micrograms) match the intended use and jurisdiction? Not recorded as clinical guidance by the worker. | NICE NG126 chapter management-of-miscarriage retrieved 2026-12-04 (HTTP 200; CITATION_VALIDATION section 10). Record text routed to agent B (B-NG126). | obstetrician or midwife (neonatal: neonatologist) | open, reviewers 0 |
| CRQ-080 | med-bowel-cancer / bo-c5-screening-and-diagnosis (oncology) and med-bowel-cancer-screening / bcs-c2-age (preventive-screening) | HIGH: cross-record threshold, cancer screening. MedlinePlus (US expert advice): start at 45, to at least 75. NHS programme: offered 50 to 74. | Should each record label its jurisdiction, and should one programme be shown? Which starting age is current for each jurisdiction? | two retrieved pages (read 2026-12-04); CROSS_RECORD_CONTRADICTIONS X-01 | reviewer type: medical oncologist or public health clinician (screening) | open, reviewers 0 |


## 4. Record review priority (generated 2026-12-04 from the 1639 committed records at HEAD e580806)

Priority counts: HIGH 1255, MEDIUM 0, LOW 384 (1639 records). GAP2 batches 59 to 68 (54 records added in this pass): HIGH 41, LOW 13, MEDIUM 0.

| Record | Folder | Priority | Safety-priority basis | Reviewer type | Open items | WHO licence entries | Added |
|---|---|---|---|---|---|---|---|
| med:a1c-medlineplus | endocrinology | HIGH | yes: dose text | GP or relevant specialist | none | - | B-GAP 70 |
| med:abdominal-aortic-aneurysm | preventive-screening | HIGH | yes: keywords: emergency | public health clinician | none | - | - |
| med:abortion | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: medication, pregnan; dose text | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 21-37 |
| med:acanthosis-nigricans-nhs | dermatology | HIGH | yes: keywords: cancer | dermatologist | none | - | B-GAP 70 |
| med:achalasia-nhs | gastroenterology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP 70 |
| med:acid-and-chemical-burns | emergency-injury | HIGH | yes: folder; keywords: 999 | emergency medicine physician | none | - | B-GAP 1-20 |
| med:acne | dermatology | HIGH | yes: keywords: contraindicat, pregnan, supplement | dermatologist | none | - | - |
| med:acoustic-neuroma-medlineplus | neurology | HIGH | yes: keywords: tumour | GP or relevant specialist | none | - | B-GAP 70 |
| med:acromegaly-nhs | endocrinology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP 71 |
| med:actinic-keratoses-nhs | dermatology | HIGH | yes: keywords: cancer | dermatologist | none | - | B-GAP 71 |
| med:actinomycosis-nhs | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | B-GAP 71 |
| med:acupuncture-chronic-pain | traditional | HIGH | yes: folder; keywords: drug, pregnan | clinical pharmacist or pharmacologist (herbal/supplement safety) | 3 unverified | - | - |
| med:acute-bronchitis-medlineplus | lungs-and-breathing | HIGH | yes: keywords: antibiotic, medicine | GP or relevant specialist | none | - | B-GAP 71 |
| med:acute-cholecystitis-nhs | gastroenterology | HIGH | yes: keywords: 111, antibiotic | GP or relevant specialist | none | - | B-GAP 71 |
| med:acute-coronary-syndromes | cardiovascular | HIGH | yes: keywords: 999, dose; dose text | cardiologist or GP | none | 1 | - |
| med:acute-flaccid-myelitis-medlineplus | neurology | HIGH | yes: keywords: child; dose text | GP or relevant specialist | none | - | B-GAP 71 |
| med:acute-kidney-injury | renal-urological | HIGH | yes: keywords: child, tumour; dose text | nephrologist or urologist | none | - | - |
| med:acute-lymphocytic-leukaemia-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:acute-myeloid-leukaemia-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:addison-disease-medlineplus | endocrinology | HIGH | yes: keywords: emergency | GP or relevant specialist | none | - | B-GAP 72 |
| med:addisons-disease-nhs | endocrinology | HIGH | yes: keywords: child, medicine; dose text | GP or relevant specialist | none | - | B-GAP 72 |
| med:adenomyosis-nhs | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | - | B-GAP 72 |
| med:adhd-adults-nhs | mental-health | HIGH | yes: keywords: medicine | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:adhd-children-nhs | mental-health | HIGH | yes: keywords: child, medicine, paediatric | psychiatrist or mental-health clinician | none | - | B-GAP 38-57 |
| med:adhd-diagnosis-management | adolescent-paediatric | HIGH | yes: folder; keywords: child, medication; dose text | paediatrician | none | - | - |
| med:adolescent-mental-health-who | mental-health | HIGH | yes: keywords: suicid | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:adolescent-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: child, pregnan; dose text | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 1-20 |
| med:adolescent-young-adult-health-who | adolescent-paediatric | HIGH | yes: folder; keywords: drug, self-harm | paediatrician | none | 1 | B-GAP 21-37 |
| med:adrenal-gland-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug, tumour | oncologist | none | - | B-GAP 21-37 |
| med:adrenal-gland-disorders-medlineplus | endocrinology | HIGH | yes: keywords: cancer, child, newborn | GP or relevant specialist | none | - | B-GAP 72 |
| med:advance-directives | palliative-care | HIGH | yes: folder | palliative care physician | none | - | - |
| med:ageing-and-health | geriatric | HIGH | yes: keywords: child, drug, pregnan | geriatrician | none | 1 | - |
| med:air-pollution-medlineplus | environmental-health | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:albinism-nhs | genetics | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:alcohol-medlineplus | substance-use | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | - |
| med:alcohol-poisoning | emergency-poisoning | HIGH | yes: folder; keywords: poison | medical toxicologist or emergency physician | none | - | - |
| med:alcohol-use-disorder-medlineplus | substance-use | HIGH | yes: dose text | GP or relevant specialist | none | - | - |
| med:alcohol-use-disorder-treatment-medlineplus | substance-use | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:alcohol-use-disorders | mental-health | HIGH | yes: dose text | psychiatrist or mental-health clinician | none | 1 | - |
| med:allergic-rhinitis | immunology-allergy | HIGH | yes: keywords: drug, paediatric; dose text | immunologist or allergist | none | - | - |
| med:allergic-rhinitis-nhs | allergy | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:allergies-nhs | allergy | HIGH | yes: keywords: 999 | GP or relevant specialist | none | - | - |
| med:alpha-1-antitrypsin-deficiency-medlineplus | genetics | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:altitude-sickness-nhs | travel-medicine | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:ambient-air-pollution-who | environmental-occupational | HIGH | yes: dose text | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:amblyopia-medlineplus | ophthalmology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:anabolic-steroid-misuse | mental-health | HIGH | yes: keywords: medicine | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:anabolic-steroids | mental-health | HIGH | yes: keywords: dose; dose text | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:anal-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, vaccin | oncologist | none | - | B-GAP 21-37 |
| med:anaphylaxis | immunology-allergy | HIGH | yes: keywords: drug, emergency | immunologist or allergist | none | - | - |
| med:anaphylaxis-medlineplus-nhs | immunology-allergy | HIGH | yes: keywords: 999, medication, medicine | immunologist or allergist | none | - | B-GAP 38-57 |
| med:androgen-insensitivity-syndrome-nhs | genetics | HIGH | yes: keywords: baby, child, pregnan | GP or relevant specialist | none | - | - |
| med:anesthesia-medlineplus | perioperative-care | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | - |
| med:aneurysms-medlineplus | heart-and-circulation | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:angelman-syndrome-nhs | genetics | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:angina-medlineplus-nhs | heart-and-circulation | HIGH | yes: keywords: 999, medicine; dose text | GP or relevant specialist | none | - | - |
| med:angioplasty-medlineplus | heart-and-circulation | HIGH | yes: keywords: emergency | GP or relevant specialist | none | - | - |
| med:animal-and-human-bites | emergency-injury | HIGH | yes: folder; keywords: 999, antibiotic | emergency medicine physician | none | - | B-GAP 1-20 |
| med:animal-bites | emergency-injury | HIGH | yes: folder; keywords: child, vaccin; dose text | emergency medicine physician | none | 1 | B-GAP 1-20 |
| med:animal-diseases-medlineplus | infectious-disease | HIGH | yes: keywords: child, vaccin | infectious diseases physician or GP | none | - | - |
| med:antenatal-care | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:anthrax-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, vaccin | infectious diseases physician or GP | none | - | - |
| med:antibiotic-resistance | infectious-disease | HIGH | yes: keywords: antibiotic, drug | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:antibiotics | infectious-disease | HIGH | yes: keywords: antibiotic; dose text | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:antidepressants | mental-health | HIGH | yes: keywords: dose, medicine; dose text | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:antimicrobial-resistance-who | infectious-disease | HIGH | yes: keywords: antibiotic, drug, medicine | infectious diseases physician or GP | none | 1 | B-GAP 21-37 |
| med:antioxidants-medlineplus | nutrition | HIGH | yes: keywords: dose, supplement; dose text | dietitian or public health nutritionist | none | - | - |
| med:antiphospholipid-syndrome-nhs | haematology | HIGH | yes: keywords: emergency, medicine; dose text | haematologist | none | - | - |
| med:anxiety-disorders-who | mental-health | HIGH | yes: keywords: child; dose text | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:aortic-aneurysm-medlineplus | heart-and-circulation | HIGH | yes: keywords: emergency | GP or relevant specialist | none | - | - |
| med:appendicitis | gastrointestinal | HIGH | yes: keywords: 999, antibiotic | gastroenterologist | none | - | B-GAP 1-20 |
| med:arrhythmia-medlineplus | heart-and-circulation | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | - |
| med:arsenic-medlineplus-who | environmental-occupational | HIGH | yes: keywords: cancer; dose text | occupational physician or public health clinician | none | 1 | B-GAP 21-37 |
| med:arthritis-medlineplus-nhs | rheumatology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:artificial-limbs-medlineplus | rehabilitation | HIGH | yes: keywords: cancer | rehabilitation physician or physiotherapist | none | - | - |
| med:asbestos-related-disease | environmental-occupational | HIGH | yes: keywords: cancer; dose text | occupational physician or public health clinician | none | 1 | - |
| med:aspergillosis-medlineplus-nhs | infectious-disease | HIGH | yes: keywords: dose; dose text | infectious diseases physician or GP | none | - | - |
| med:assisted-living-medlineplus | social-care | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:assisted-reproductive-technology-medlineplus | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | - | - |
| med:asthma | respiratory | HIGH | yes: keywords: 999, child, contraindicat, dose, medicine, pregnan; dose text | respiratory physician or GP | none | 1 | - |
| med:asthma-children-medlineplus | respiratory | HIGH | yes: keywords: child, medicine | respiratory physician or GP | none | - | B-GAP 38-57 |
| med:astigmatism-nhs | ophthalmology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:ataxia-telangiectasia-medlineplus | genetics | HIGH | yes: keywords: child, dose; dose text | GP or relevant specialist | none | - | - |
| med:athletes-foot-medlineplus-nhs | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | - |
| med:atopic-eczema | dermatology | HIGH | yes: keywords: 111, babies, child, contraindicat, medicine, pregnan | dermatologist | none | - | - |
| med:atrial-fibrillation | cardiovascular | HIGH | yes: keywords: 999, contraindicat, medicine, pregnan | cardiologist or GP | 1 conflicting | - | - |
| med:attention-deficit-hyperactivity-disorder-medlineplus | mental-health | HIGH | yes: keywords: child, medicine | psychiatrist or mental-health clinician | none | - | - |
| med:auditory-processing-disorder-nhs | ear-nose-throat | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:autism-children | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | - |
| med:autism-spectrum-disorder-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:autism-spectrum-disorders-who | mental-health | HIGH | yes: keywords: child, interaction | psychiatrist or mental-health clinician | none | 1 | B-GAP 62 |
| med:autosomal-dominant-polycystic-kidney-disease-nhs | kidneys-and-urinary | HIGH | yes: keywords: child; dose text | GP or relevant specialist | none | - | - |
| med:autosomal-recessive-polycystic-kidney-disease-nhs | kidneys-and-urinary | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:baby-health-checkup | adolescent-paediatric | HIGH | yes: folder; keywords: baby | paediatrician | none | - | B-GAP 1-20 |
| med:back-injuries-medlineplus | injury-and-poisoning | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:bacterial-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | - |
| med:bacterial-vaginosis-nhs-who | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | 1 | B-GAP 21-37 |
| med:bad-breath-medlineplus | dental-oral-health | HIGH | yes: keywords: medicine | dentist | none | - | - |
| med:bakers-cyst-nhs | musculoskeletal | HIGH | yes: keywords: 999, child | rheumatologist or orthopaedic clinician | none | - | - |
| med:balance-problems-medlineplus | neurology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:balanitis-nhs | sexual-health | HIGH | yes: keywords: antibiotic | GP or relevant specialist | none | - | - |
| med:barotrauma-medlineplus | injury-and-poisoning | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:behcets-disease-nhs | immunology | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | - |
| med:bells-palsy-medlineplus-nhs | neurology | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | - |
| med:benign-prostatic-hyperplasia-alpha-blockers | mens-health | HIGH | yes: dose text | urologist or GP | none | - | - |
| med:benign-tumours-medlineplus | oncology | HIGH | yes: folder; keywords: tumour | oncologist | none | - | B-GAP 21-37 |
| med:bile-duct-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:bile-duct-diseases-medlineplus | gastroenterology | HIGH | yes: keywords: cancer, child | GP or relevant specialist | none | - | - |
| med:biodiversity-who | environmental-occupational | HIGH | yes: keywords: medicine; dose text | occupational physician or public health clinician | none | 1 | B-GAP 21-37 |
| med:biopsy-medlineplus | pathology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | - |
| med:bipolar-disorder-medlineplus | mental-health | HIGH | yes: keywords: suicid | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:bird-flu-nhs | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | - |
| med:birth-defects | congenital-genetic | HIGH | yes: folder; keywords: babies, baby, child | clinical geneticist or paediatrician | none | 1 | B-GAP 1-20 |
| med:birth-weight | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, baby | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:bladder-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:bladder-stones-nhs | kidneys-and-urinary | HIGH | yes: keywords: cancer, child | GP or relevant specialist | none | - | - |
| med:bleeding | symptoms | HIGH | yes: keywords: emergency | GP | none | - | B-GAP 1-20 |
| med:bleeding-disorders | haematology | HIGH | yes: keywords: dose, medicine; dose text | haematologist | none | - | B-GAP 1-20 |
| med:blepharitis-nhs | ophthalmology | HIGH | yes: keywords: 111, antibiotic, baby | GP or relevant specialist | none | - | - |
| med:blisters-medlineplus-nhs | dermatology | HIGH | yes: keywords: antibiotic | dermatologist | none | - | - |
| med:blood-pressure-medicines | cardiovascular | HIGH | yes: keywords: medicine; dose text | cardiologist or GP | none | - | B-GAP 1-20 |
| med:blood-safety-and-availability-who | haematology | HIGH | yes: dose text | haematologist | none | 1 | B-GAP 21-37 |
| med:blood-thinners-medlineplus | haematology | HIGH | yes: keywords: drug, medicine; dose text | haematologist | none | - | - |
| med:boils-nhs | dermatology | HIGH | yes: keywords: antibiotic | dermatologist | none | - | B-GAP batch 170 |
| med:bone-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:bone-cyst-nhs | musculoskeletal | HIGH | yes: keywords: child | rheumatologist or orthopaedic clinician | none | - | - |
| med:bone-grafts-medlineplus | musculoskeletal | HIGH | yes: keywords: cancer | rheumatologist or orthopaedic clinician | none | - | - |
| med:bone-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | - |
| med:botox-medlineplus | pharmacology-toxicology | HIGH | yes: keywords: drug, pregnan | GP or relevant specialist | none | - | - |
| med:botulism-medlineplus-nhs-who | infectious-disease | HIGH | yes: keywords: infant, poison; dose text | infectious diseases physician or GP | none | 1 | B-GAP 21-37 |
| med:bowel-cancer | oncology | HIGH | yes: folder; keywords: cancer, drug, pregnan; dose text | oncologist | none | - | - |
| med:bowel-cancer-screening | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | - |
| med:bowel-incontinence-medlineplus | gastroenterology | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | B-GAP batch 143 |
| med:bowel-incontinence-nhs | gastroenterology | HIGH | yes: keywords: 111 | GP or relevant specialist | none | - | - |
| med:bowel-polyps-nhs | gastroenterology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | - |
| med:bowens-disease-nhs | dermatology | HIGH | yes: keywords: cancer | dermatologist | none | - | - |
| med:brain-abscess-nhs | neurological | HIGH | yes: keywords: emergency | neurologist | none | - | - |
| med:brain-diseases-medlineplus | neurological | HIGH | yes: keywords: tumour | neurologist | none | - | - |
| med:brain-malformations-medlineplus | neurological | HIGH | yes: keywords: babies, medicine | neurologist | none | - | - |
| med:brain-tumors-medlineplus | oncology | HIGH | yes: folder; keywords: drug, tumour | oncologist | none | - | B-GAP 21-37 |
| med:brain-tumours-nhs | oncology | HIGH | yes: folder; keywords: cancer, tumour | oncologist | none | - | B-GAP 21-37 |
| med:breast-abscess-nhs | womens-health | HIGH | yes: keywords: antibiotic, baby, breastfe | gynaecologist or GP | none | - | - |
| med:breast-cancer | oncology | HIGH | yes: folder; keywords: cancer, contraindicat, pregnan; dose text | oncologist | none | - | - |
| med:breast-cancer-who-factsheet | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | 1 | B-GAP 21-37 |
| med:breast-diseases-medlineplus | womens-health | HIGH | yes: keywords: cancer, medicine | gynaecologist or GP | none | - | - |
| med:breast-reconstruction-medlineplus | womens-health | HIGH | yes: keywords: cancer | gynaecologist or GP | none | - | - |
| med:breastfeeding | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, breastfe, cancer, infant | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:broken-ankle-nhs | musculoskeletal | HIGH | yes: keywords: 111, 999 | rheumatologist or orthopaedic clinician | none | - | - |
| med:broken-arm-or-wrist-nhs | musculoskeletal | HIGH | yes: keywords: 999, medicine; dose text | rheumatologist or orthopaedic clinician | none | - | - |
| med:broken-collarbone-nhs | musculoskeletal | HIGH | yes: keywords: 111, child | rheumatologist or orthopaedic clinician | none | - | - |
| med:broken-finger-nhs | musculoskeletal | HIGH | yes: keywords: 111 | rheumatologist or orthopaedic clinician | none | - | - |
| med:broken-nose-nhs | ear-nose-throat | HIGH | yes: keywords: ambulance | GP or relevant specialist | none | - | - |
| med:bronchiectasis | respiratory | HIGH | yes: keywords: antibiotic | respiratory physician or GP | none | - | - |
| med:bronchiolitis-children | adolescent-paediatric | HIGH | yes: folder; keywords: babies, baby | paediatrician | none | - | - |
| med:bronchitis-nhs | lungs-and-breathing | HIGH | yes: keywords: 111, antibiotic | GP or relevant specialist | none | - | - |
| med:brucellosis-nhs-who | infectious-disease | HIGH | yes: keywords: antibiotic, dose, vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 21-37 |
| med:brugada-syndrome-nhs | cardiovascular | HIGH | yes: keywords: 111 | cardiologist or GP | none | - | - |
| med:bullous-pemphigoid-nhs | dermatology | HIGH | yes: keywords: antibiotic | dermatologist | none | - | - |
| med:burns | emergency-injury | HIGH | yes: folder; keywords: child | emergency medicine physician | none | 1 | - |
| med:burns-medlineplus | emergency-injury | HIGH | yes: folder; keywords: emergency | emergency medicine physician | none | - | B-GAP 38-57 |
| med:bursitis-medlineplus-nhs | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | - |
| med:c-diff-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | - |
| med:c-difficile-nhs | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | - |
| med:caesarean-delivery | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, baby, emergency | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:caffeine-medlineplus | nutrition | HIGH | yes: keywords: medicine, supplement; dose text | dietitian or public health nutritionist | none | - | - |
| med:calcium-medlineplus | nutrition | HIGH | yes: keywords: child, supplement | dietitian or public health nutritionist | none | - | - |
| med:campylobacter-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | - |
| med:campylobacter-who | infectious-disease | HIGH | yes: keywords: child | infectious diseases physician or GP | none | 1 | B-GAP 21-37 |
| med:cancer-alternative-therapies-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, herbal, medicine | oncologist | none | - | B-GAP 21-37 |
| med:cancer-chemotherapy-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:cancer-children-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, child | oncologist | none | - | B-GAP 38-57 |
| med:cancer-immunotherapy-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:cancer-medlineplus-who-topic | oncology | HIGH | yes: folder; keywords: cancer, tumour; dose text | oncologist | none | 1 | B-GAP 21-37 |
| med:cancer-nhs | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 38-57 |
| med:cancer-overview | oncology | HIGH | yes: folder; keywords: cancer, drug, pregnan | oncologist | none | 1 | - |
| med:candidiasis-who | infectious-disease | HIGH | yes: keywords: babies, drug, medication | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:cannabis-medlineplus | substance-use | HIGH | yes: keywords: cancer, pregnan | GP or relevant specialist | none | - | - |
| med:carbohydrate-metabolism-disorders-medlineplus | metabolic | HIGH | yes: keywords: newborn | GP or relevant specialist | none | - | - |
| med:carbon-monoxide-poisoning | emergency-poisoning | HIGH | yes: folder; keywords: poison; dose text | medical toxicologist or emergency physician | none | - | - |
| med:carcinoid-tumours-medlineplus | oncology | HIGH | yes: folder; keywords: drug, tumour | oncologist | none | - | B-GAP 21-37 |
| med:cardiomyopathy-medlineplus-nhs | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | - |
| med:cardiovascular-disease-nhs | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | - |
| med:cardiovascular-diseases-overview | cardiovascular | HIGH | yes: keywords: child, drug, pregnan | cardiologist or GP | none | 1 | - |
| med:caregiver-health-medlineplus | social-care | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | - |
| med:caregivers-medlineplus | social-care | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:cataract | ophthalmology-ent | HIGH | yes: keywords: drug, medicine, pregnan | ophthalmologist or ENT surgeon | none | - | - |
| med:catarrh-nhs | ear-nose-throat | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:cavernoma-nhs | neurological | HIGH | yes: keywords: child | neurologist | none | - | - |
| med:cellulitis-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | B-GAP batch 143 |
| med:cellulitis-nhs | infectious-disease | HIGH | yes: keywords: 111 | infectious diseases physician or GP | none | - | - |
| med:cerebral-palsy-medlineplus-nhs | neurological | HIGH | yes: keywords: baby, child | neurologist | none | - | - |
| med:cervical-cancer | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | 2 | - |
| med:cervical-cancer-screening-medlineplus | preventive-screening | HIGH | yes: keywords: cancer, vaccin | public health clinician | none | - | B-GAP 21-37 |
| med:cervical-screening | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | - |
| med:cervical-spondylosis-nhs | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | - |
| med:cervix-disorders-medlineplus | womens-health | HIGH | yes: keywords: cancer, child, pregnan | gynaecologist or GP | none | - | - |
| med:chagas-disease-medlineplus | infectious-disease | HIGH | yes: keywords: medicine, pregnan, vaccin | infectious diseases physician or GP | none | - | B-GAP batch 172 |
| med:chagas-disease-who | infectious-disease | HIGH | yes: keywords: pregnan | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:charles-bonnet-syndrome-nhs | ophthalmology | HIGH | yes: keywords: 111, medicine | GP or relevant specialist | none | - | - |
| med:chemical-emergencies | environmental-occupational | HIGH | yes: keywords: emergency | occupational physician or public health clinician | none | - | B-GAP 1-20 |
| med:chest-infection-nhs | lungs-and-breathing | HIGH | yes: keywords: 999, child, medicine | GP or relevant specialist | none | - | - |
| med:chest-injuries-and-disorders-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:chest-pain | cardiovascular | HIGH | yes: keywords: 999 | cardiologist or GP | none | - | - |
| med:chiari-malformation-medlineplus-nhs | neurological | HIGH | yes: keywords: child, medicine | neurologist | none | - | - |
| med:chickenpox-medlineplus | infectious-disease | HIGH | yes: keywords: babies, child | infectious diseases physician or GP | none | - | - |
| med:chickenpox-nhs | infectious-disease | HIGH | yes: keywords: 111, child, medicine, vaccin; dose text | infectious diseases physician or GP | none | - | B-GAP batch 143 |
| med:chikungunya-medlineplus | infectious-disease | HIGH | yes: keywords: newborn, pregnan, vaccin | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:chikungunya-who | infectious-disease | HIGH | yes: keywords: babies, medicine, vaccin | infectious diseases physician or GP | none | 1 | B-GAP 62 |
| med:child-abuse | harmful-practices | HIGH | yes: folder; keywords: child | safeguarding or FGM specialist clinician | none | - | - |
| med:child-behaviour-disorders | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:child-dental-health | dental-oral-health | HIGH | yes: keywords: baby, child, supplement | dentist | none | - | B-GAP 1-20 |
| med:child-development | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | B-GAP 1-20 |
| med:child-maltreatment-who | harmful-practices | HIGH | yes: folder; keywords: child | safeguarding or FGM specialist clinician | none | 1 | B-GAP 38-57 |
| med:child-mental-health | mental-health | HIGH | yes: keywords: child, medicine; dose text | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:child-mortality-under-5 | adolescent-paediatric | HIGH | yes: folder; keywords: child; dose text | paediatrician | none | 1 | - |
| med:child-nutrition | nutrition | HIGH | yes: keywords: child | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:child-safety | emergency-injury | HIGH | yes: folder; keywords: child, medicine, poison | emergency medicine physician | none | - | B-GAP 1-20 |
| med:child-sexual-abuse | harmful-practices | HIGH | yes: folder; keywords: child | safeguarding or FGM specialist clinician | none | - | B-GAP 1-20 |
| med:childbirth | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: drug, medicine, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:childbirth-problems | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, child | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:childhood-brain-tumours | oncology | HIGH | yes: folder; keywords: child, tumour | oncologist | none | - | B-GAP 1-20 |
| med:childhood-cancer | oncology | HIGH | yes: folder; keywords: cancer, child, drug; dose text | oncologist | none | 2 | B-GAP 1-20 |
| med:childhood-cataracts | ophthalmology-ent | HIGH | yes: keywords: child | ophthalmologist or ENT surgeon | none | - | B-GAP 1-20 |
| med:childhood-immunisation-schedules | immunisation | HIGH | yes: folder; keywords: vaccin; dose text | public health or immunisation clinician (paediatric) | none | - | - |
| med:childhood-leukaemia | oncology | HIGH | yes: folder; keywords: cancer, child | oncologist | none | - | B-GAP 1-20 |
| med:childhood-myopia-control | vision | HIGH | yes: keywords: child | optometrist or ophthalmologist | none | - | - |
| med:childhood-vaccines | immunisation | HIGH | yes: folder; keywords: child, vaccin; dose text | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:children-new-threats-who | adolescent-paediatric | HIGH | yes: folder; keywords: child, neonat, newborn; dose text | paediatrician | none | 1 | B-GAP batch 162 |
| med:children-under-five-mortality-who | adolescent-paediatric | HIGH | yes: folder; keywords: child, neonat; dose text | paediatrician | none | 1 | B-GAP 38-57 |
| med:childrens-health | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | B-GAP 1-20 |
| med:chlamydia-infections-medlineplus | sexual-health | HIGH | yes: keywords: baby | GP or relevant specialist | none | - | - |
| med:chlamydia-who | infectious-disease | HIGH | yes: keywords: antibiotic, pregnan | infectious diseases physician or GP | none | 1 | B-GAP 62 |
| med:choking | emergency-injury | HIGH | yes: folder; keywords: child | emergency medicine physician | none | - | - |
| med:cholera | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | 1 | - |
| med:cholesterol-medicines | cardiovascular | HIGH | yes: keywords: medicine; dose text | cardiologist or GP | none | - | B-GAP 1-20 |
| med:chromoblastomycosis-who | infectious-disease | HIGH | yes: keywords: cancer, medicine | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:chronic-kidney-disease | renal-urological | HIGH | yes: keywords: contraindicat, medicine, pregnan | nephrologist or urologist | none | - | - |
| med:chronic-lymphocytic-leukaemia | haematology | HIGH | yes: keywords: cancer | haematologist | none | - | - |
| med:chronic-myeloid-leukaemia-medlineplus | haematology | HIGH | yes: keywords: child, drug | haematologist | none | - | B-GAP 21-37 |
| med:chronic-pain | rehabilitation | HIGH | yes: keywords: drug | rehabilitation physician or physiotherapist | none | - | - |
| med:chronic-pancreatitis-nhs | gastroenterology | HIGH | yes: keywords: 111 | GP or relevant specialist | none | - | - |
| med:chronic-traumatic-encephalopathy-nhs | neurological | HIGH | yes: keywords: suicid | neurologist | none | - | - |
| med:circumcision-medlineplus | mens-health | HIGH | yes: keywords: baby, cancer | urologist or GP | none | - | - |
| med:cirrhosis-medlineplus-nhs | gastroenterology | HIGH | yes: keywords: cancer, medicine | GP or relevant specialist | none | - | - |
| med:civil-registration-who | preventive-screening | HIGH | yes: dose text | public health clinician | none | 1 | B-GAP 38-57 |
| med:cleft-lip-and-palate-medlineplus-nhs | congenital-genetic | HIGH | yes: folder; keywords: baby, child, newborn, pregnan | clinical geneticist or paediatrician | none | - | - |
| med:club-drugs | mental-health | HIGH | yes: keywords: drug | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:clubfoot-nhs | congenital-genetic | HIGH | yes: folder; keywords: babies, baby, pregnan | clinical geneticist or paediatrician | none | - | - |
| med:cluster-headaches-nhs | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | - |
| med:cocaine-medlineplus | substance-use | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | - |
| med:cold-and-cough-medicines | respiratory | HIGH | yes: keywords: antibiotic, medicine; dose text | respiratory physician or GP | none | - | B-GAP 1-20 |
| med:cold-sores-medlineplus-nhs | dermatology | HIGH | yes: keywords: medicine | dermatologist | none | - | - |
| med:colic-nhs | adolescent-paediatric | HIGH | yes: folder; keywords: 111, 999, babies, baby, herbal | paediatrician | none | - | - |
| med:collapsed-lung-medlineplus | lungs-and-breathing | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 173 |
| med:colonic-polyps-medlineplus | gastroenterology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | - |
| med:colonoscopy-medlineplus | gastroenterology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | - |
| med:colorectal-cancer-who-factsheet | oncology | HIGH | yes: folder; keywords: cancer, tumour | oncologist | none | 1 | B-GAP 21-37 |
| med:colour-vision-deficiency-nhs | ophthalmology | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | - |
| med:common-cold-medlineplus-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, child, medicine, supplement | infectious diseases physician or GP | none | - | - |
| med:common-infant-and-newborn-problems | adolescent-paediatric | HIGH | yes: folder; keywords: babies, baby, neonat | paediatrician | none | - | B-GAP 1-20 |
| med:compartment-syndrome-nhs | musculoskeletal | HIGH | yes: keywords: 999, medicine | rheumatologist or orthopaedic clinician | none | - | - |
| med:complementary-and-alternative-medicine | traditional | HIGH | yes: folder; keywords: medicine | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | - |
| med:complementary-and-integrative-medicine | traditional | HIGH | yes: folder; keywords: medicine | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | B-GAP 1-20 |
| med:complex-regional-pain-syndrome-medlineplus-nhs | neurological | HIGH | yes: keywords: child | neurologist | none | - | - |
| med:comprehensive-sexuality-education-who | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | 1 | B-GAP 38-57 |
| med:concussion | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:concussion-nhs | emergency-injury | HIGH | yes: folder; keywords: 111 | emergency medicine physician | none | - | B-GAP 38-57 |
| med:congenital-anomalies | congenital-genetic | HIGH | yes: folder; keywords: child, neonat, vaccin | clinical geneticist or paediatrician | none | 1 | - |
| med:congenital-heart-defects-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: babies, child, pregnan | clinical geneticist or paediatrician | none | - | - |
| med:congenital-heart-disease-nhs | congenital-genetic | HIGH | yes: folder; keywords: 111, child, medicine, pregnan | clinical geneticist or paediatrician | none | - | - |
| med:conjunctivitis-nhs | ophthalmology | HIGH | yes: keywords: 111, child | GP or relevant specialist | none | - | - |
| med:constipation-medlineplus | gastroenterology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 143 |
| med:constipation-nhs | gastroenterology | HIGH | yes: keywords: babies, cancer, pregnan | GP or relevant specialist | none | - | - |
| med:contraception-overview | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: medicine, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:copd | respiratory | HIGH | yes: keywords: 999, cancer, child, contraindicat, pregnan, vaccin | respiratory physician or GP | none | 1 | - |
| med:coping-with-chronic-illness-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | - |
| med:coronary-artery-bypass-surgery-medlineplus | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | - |
| med:coronary-artery-disease-medlineplus | cardiovascular | HIGH | yes: dose text | cardiologist or GP | none | - | - |
| med:corporal-punishment-of-children | harmful-practices | HIGH | yes: folder; keywords: child; dose text | safeguarding or FGM specialist clinician | none | 1 | B-GAP 1-20 |
| med:cosmetics-medlineplus | pharmacology-toxicology | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | - |
| med:costochondritis-nhs | musculoskeletal | HIGH | yes: keywords: 111, emergency | rheumatologist or orthopaedic clinician | none | - | - |
| med:cough-medlineplus | respiratory | HIGH | yes: keywords: child, medicine | respiratory physician or GP | none | - | - |
| med:covid-19 | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | - |
| med:covid-19-nhs | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | - |
| med:covid-19-vaccines | immunisation | HIGH | yes: folder; keywords: vaccin; dose text | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:cpr-medlineplus | emergency-injury | HIGH | yes: folder; keywords: emergency | emergency medicine physician | none | - | - |
| med:cradle-cap-nhs | dermatology | HIGH | yes: keywords: babies, baby | dermatologist | none | - | - |
| med:craniosynostosis-nhs | congenital-genetic | HIGH | yes: folder; keywords: babies, child | clinical geneticist or paediatrician | none | - | - |
| med:crimean-congo-haemorrhagic-fever | infectious-disease | HIGH | yes: keywords: vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:critical-care-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:crohns-disease-medlineplus-nhs | gastroenterology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:croup | respiratory | HIGH | yes: keywords: 111, child, medicine | respiratory physician or GP | none | - | B-GAP 1-20 |
| med:ct-scans-medlineplus | pathology | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | - |
| med:curcumin-turmeric | traditional | HIGH | yes: folder; keywords: contraindicat, medication, medicine, pregnan, supplement | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | - |
| med:cushing-syndrome-medlineplus | endocrinology | HIGH | yes: keywords: child, dose, medicine, tumour; dose text | GP or relevant specialist | none | - | - |
| med:cushings-syndrome-nhs | endocrinology | HIGH | yes: keywords: cancer, child, dose; dose text | GP or relevant specialist | none | - | - |
| med:cuts-and-grazes-nhs | emergency-injury | HIGH | yes: folder; keywords: child | emergency medicine physician | none | - | - |
| med:cyclical-vomiting-syndrome-nhs | gastroenterology | HIGH | yes: keywords: 111, child, emergency, medicine | GP or relevant specialist | none | - | - |
| med:cyclospora-nhs | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | - |
| med:cystic-fibrosis | congenital-genetic | HIGH | yes: folder; keywords: medicine, newborn | clinical geneticist or paediatrician | none | - | - |
| med:cystic-fibrosis-medlineplus | genetics | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | - |
| med:cytomegalovirus-cmv-nhs | infectious-disease | HIGH | yes: keywords: babies, baby, pregnan | infectious diseases physician or GP | none | - | - |
| med:cytomegalovirus-infections-medlineplus | infectious-disease | HIGH | yes: keywords: babies, medicine, pregnan; dose text | infectious diseases physician or GP | none | - | - |
| med:dandruff-cradle-cap-scalp-medlineplus | dermatology | HIGH | yes: keywords: babies, baby | dermatologist | none | - | - |
| med:deep-vein-thrombosis | haematology | HIGH | yes: keywords: dose; dose text | haematologist | none | - | - |
| med:deep-vein-thrombosis-medlineplus | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | - |
| med:dehydration | nutrition | HIGH | yes: keywords: babies | dietitian or public health nutritionist | none | - | - |
| med:deliberate-events-who | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | 1 | B-GAP 38-57 |
| med:delirium-medlineplus | mental-health | HIGH | yes: keywords: cancer, medicine | psychiatrist or mental-health clinician | none | - | - |
| med:dementia | geriatric | HIGH | yes: keywords: contraindicat, medicine, paediatric | geriatrician | none | 1 | - |
| med:dengue-medlineplus | infectious-disease | HIGH | yes: keywords: baby | infectious diseases physician or GP | none | - | - |
| med:depression | mental-health | HIGH | yes: keywords: contraindicat, interaction, medicine, pregnan, suicid | psychiatrist or mental-health clinician | none | 1 | - |
| med:developmental-coordination-disorder | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | B-GAP 1-20 |
| med:developmental-disabilities-medlineplus | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | - |
| med:developmental-dysplasia-of-the-hip-nhs | musculoskeletal | HIGH | yes: keywords: babies, baby, child, newborn | rheumatologist or orthopaedic clinician | none | - | - |
| med:diabetes-and-pregnancy | endocrine-metabolic | HIGH | yes: keywords: medicine, pregnan; dose text | endocrinologist or GP | none | - | B-GAP 1-20 |
| med:diabetes-children-teens | endocrine-metabolic | HIGH | yes: keywords: child, dose, medicine; dose text | endocrinologist or GP | none | - | B-GAP 1-20 |
| med:diabetes-insipidus-medlineplus-nhs | endocrinology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:diabetes-medicines | endocrine-metabolic | HIGH | yes: keywords: medicine; dose text | endocrinologist or GP | none | - | B-GAP 1-20 |
| med:diabetes-nhs | endocrinology | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | - |
| med:diabetes-overview | endocrine-metabolic | HIGH | yes: keywords: contraindicat, pregnan | endocrinologist or GP | none | 1 | - |
| med:diabetes-type-1 | endocrine-metabolic | HIGH | yes: keywords: 999, contraindicat, medicine, paediatric, pregnan | endocrinologist or GP | 1 conflicting | 1 | - |
| med:diabetes-type-2 | endocrine-metabolic | HIGH | yes: keywords: 111, drug, medication, medicine, pregnan | endocrinologist or GP | none | 1 | - |
| med:diabetic-ketoacidosis-nhs | endocrinology | HIGH | yes: keywords: 999, child | GP or relevant specialist | none | - | - |
| med:diabetic-retinopathy-nhs | ophthalmology | HIGH | yes: keywords: 111 | GP or relevant specialist | none | - | - |
| med:diagnostic-imaging-medlineplus | pathology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:diarrhoea | gastrointestinal | HIGH | yes: keywords: breastfe, child, drug, pregnan, supplement | gastroenterologist | none | 1 | - |
| med:diets-medlineplus | nutrition | HIGH | yes: keywords: cancer | dietitian or public health nutritionist | none | - | - |
| med:differences-in-sex-development-nhs | genetics | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:digeorge-syndrome-nhs | congenital-genetic | HIGH | yes: folder; keywords: child, pregnan; dose text | clinical geneticist or paediatrician | none | - | - |
| med:dioxins-who | environmental-occupational | HIGH | yes: dose text | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:diphtheria | immunisation | HIGH | yes: folder; keywords: vaccin; dose text | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:diphtheria-medlineplus | infectious-disease | HIGH | yes: keywords: child, vaccin; dose text | infectious diseases physician or GP | none | - | - |
| med:disability-who | rehabilitation | HIGH | yes: keywords: interaction; dose text | rehabilitation physician or physiotherapist | none | 1 | B-GAP 38-57 |
| med:disaster-preparation-and-recovery-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:dislocated-kneecap-nhs | musculoskeletal | HIGH | yes: keywords: emergency, medicine | rheumatologist or orthopaedic clinician | none | - | - |
| med:dislocated-shoulder-medlineplus-nhs | musculoskeletal | HIGH | yes: keywords: emergency | rheumatologist or orthopaedic clinician | none | - | - |
| med:dislocations-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | - |
| med:dizziness-and-vertigo-medlineplus | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | - |
| med:down-syndrome | congenital-genetic | HIGH | yes: folder; keywords: child | clinical geneticist or paediatrician | none | - | - |
| med:down-syndrome-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: baby | clinical geneticist or paediatrician | none | - | - |
| med:drinking-water-who | environmental-occupational | HIGH | yes: dose text | occupational physician or public health clinician | none | 1 | B-GAP 62 |
| med:drowning | emergency-injury | HIGH | yes: folder; keywords: child; dose text | emergency medicine physician | none | 1 | - |
| med:drowning-medlineplus | emergency-injury | HIGH | yes: folder; keywords: emergency | emergency medicine physician | none | - | B-GAP 38-57 |
| med:drug-allergy | immunology-allergy | HIGH | yes: keywords: drug | immunologist or allergist | none | - | - |
| med:drug-reactions | pharmacology-toxicology | HIGH | yes: keywords: drug, medicine | GP or relevant specialist | none | - | B-GAP 1-20 |
| med:drug-safety | pharmacology-toxicology | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | B-GAP 1-20 |
| med:drug-use-and-addiction | mental-health | HIGH | yes: keywords: drug | psychiatrist or mental-health clinician | none | - | - |
| med:drug-use-and-addiction-overview | mental-health | HIGH | yes: keywords: drug; dose text | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:drugs-and-young-people | adolescent-paediatric | HIGH | yes: folder; keywords: drug, medicine; dose text | paediatrician | none | - | B-GAP 1-20 |
| med:dual-diagnosis-medlineplus | substance-use | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | - |
| med:dvt-nhs | cardiovascular | HIGH | yes: keywords: drug, medicine, pregnan | cardiologist or GP | none | - | - |
| med:dwarfism-medlineplus | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | - | - |
| med:dysarthria-nhs | neurological | HIGH | yes: keywords: emergency, medicine | neurologist | none | - | - |
| med:dysentery-nhs | infectious-disease | HIGH | yes: keywords: 111, antibiotic, child | infectious diseases physician or GP | none | - | - |
| med:dyslexia-children | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | B-GAP 1-20 |
| med:dyslexia-in-adults-nhs | neurological | HIGH | yes: keywords: child | neurologist | none | - | - |
| med:dyslipidaemia-who | cardiovascular | HIGH | yes: keywords: drug; dose text | cardiologist or GP | none | 1 | B-GAP 38-57 |
| med:dyspraxia-in-adults-nhs | neurological | HIGH | yes: keywords: child | neurologist | none | - | - |
| med:dystonia-medlineplus | neurological | HIGH | yes: keywords: child, medicine | neurologist | none | - | B-GAP batch 143 |
| med:e-cigarettes-medlineplus | substance-use | HIGH | yes: keywords: child, drug | GP or relevant specialist | none | - | - |
| med:e-coli-infections-medlineplus | infectious-disease | HIGH | yes: keywords: child, poison | infectious diseases physician or GP | none | - | - |
| med:e-coli-who | gastrointestinal | HIGH | yes: keywords: poison | gastroenterologist | none | 1 | B-GAP 38-57 |
| med:e-waste-who | environmental-occupational | HIGH | yes: keywords: child; dose text | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:ear-disorders-medlineplus | ear-nose-throat | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:ear-infections-medlineplus-nhs | ear-nose-throat | HIGH | yes: keywords: antibiotic, babies, child | GP or relevant specialist | none | - | - |
| med:early-or-delayed-puberty-nhs | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | - |
| med:early-or-premature-menopause-nhs | womens-health | HIGH | yes: keywords: cancer | gynaecologist or GP | none | - | - |
| med:earthquakes-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:earwax-build-up-nhs | ear-nose-throat | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:ebola-disease-who | infectious-disease | HIGH | yes: keywords: vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:ebola-virus-disease-nhs | infectious-disease | HIGH | yes: keywords: emergency | infectious diseases physician or GP | none | - | - |
| med:echinococcosis-who | infectious-disease | HIGH | yes: keywords: drug | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:ectopic-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: 111, medicine, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:edwards-syndrome-nhs | congenital-genetic | HIGH | yes: folder; keywords: baby, pregnan | clinical geneticist or paediatrician | none | - | - |
| med:ehlers-danlos-syndrome-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: medicine | clinical geneticist or paediatrician | none | - | B-GAP batch 176 |
| med:ejaculation-problems-nhs | sexual-health | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:elder-abuse | harmful-practices | HIGH | yes: folder; keywords: 911, emergency | safeguarding or FGM specialist clinician | none | 1 | - |
| med:electrical-injuries-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:electricity-health-facilities-who | environmental-occupational | HIGH | yes: dose text | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:electromagnetic-fields-medlineplus | environmental-health | HIGH | yes: keywords: cancer, child | GP or relevant specialist | none | - | - |
| med:emergency-contraception | womens-health | HIGH | yes: keywords: contraindicat, emergency; dose text | gynaecologist or GP | none | 1 | B-GAP 1-20 |
| med:emergency-medical-services | emergency-injury | HIGH | yes: folder; keywords: 911, ambulance, emergency | emergency medicine physician | none | - | B-GAP 1-20 |
| med:encephalitis-medlineplus-nhs | neurological | HIGH | yes: keywords: vaccin | neurologist | none | - | - |
| med:end-of-life-care-adults | palliative-care | HIGH | yes: folder; keywords: drug | palliative care physician | none | - | - |
| med:endocarditis-medlineplus-nhs | cardiovascular | HIGH | yes: keywords: antibiotic, medicine | cardiologist or GP | none | - | - |
| med:endocrine-diseases-medlineplus | endocrinology | HIGH | yes: keywords: supplement | GP or relevant specialist | none | - | - |
| med:endometriosis | womens-health | HIGH | yes: keywords: medicine, pregnan | gynaecologist or GP | none | - | - |
| med:enlarged-prostate | mens-health | HIGH | yes: dose text | urologist or GP | none | - | - |
| med:enlarged-prostate-bph-medlineplus | mens-health | HIGH | yes: keywords: cancer | urologist or GP | none | - | - |
| med:epidermolysis-bullosa-nhs | dermatology | HIGH | yes: keywords: babies, baby, child | dermatologist | none | - | - |
| med:epididymitis | mens-health | HIGH | yes: keywords: antibiotic | urologist or GP | none | - | - |
| med:epiglottitis-nhs | respiratory | HIGH | yes: keywords: antibiotic, emergency | respiratory physician or GP | none | - | - |
| med:epilepsy | neurological | HIGH | yes: keywords: 999, child, contraindicat, medication, medicine, pregnan, tumour | neurologist | none | 1 | - |
| med:erectile-dysfunction-nhs | mens-health | HIGH | yes: keywords: medicine | urologist or GP | none | - | - |
| med:erythema-multiforme-nhs | dermatology | HIGH | yes: keywords: emergency | dermatologist | none | - | - |
| med:erythema-nodosum-nhs | dermatology | HIGH | yes: keywords: antibiotic | dermatologist | none | - | - |
| med:erythrocytosis-nhs | haematology | HIGH | yes: keywords: emergency, medicine | haematologist | none | - | - |
| med:esophageal-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:essential-medicines | pharmacology-toxicology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | 2 | B-GAP 1-20 |
| med:excessive-daytime-sleepiness-hypersomnia-nhs | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | - |
| med:exercise-for-children | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | B-GAP 1-20 |
| med:eye-cancer-medlineplus-nhs | oncology | HIGH | yes: folder; keywords: cancer, tumour | oncologist | none | - | B-GAP 21-37 |
| med:eye-care-medlineplus | ophthalmology | HIGH | yes: dose text | GP or relevant specialist | none | - | - |
| med:eye-infections-medlineplus | ophthalmology | HIGH | yes: keywords: antibiotic, child | GP or relevant specialist | none | - | - |
| med:eye-injuries-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:eye-injuries-nhs | emergency-injury | HIGH | yes: folder; keywords: 111, 999 | emergency medicine physician | none | - | B-GAP batch 144 |
| med:eyelid-disorders-medlineplus | ophthalmology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | - |
| med:eyewear-medlineplus | vision | HIGH | yes: keywords: child; dose text | optometrist or ophthalmologist | none | - | - |
| med:facial-injuries-and-disorders-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:fainting-medlineplus | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | - |
| med:falls | geriatric | HIGH | yes: keywords: 999, medication, medicine, pregnan | geriatrician | none | - | - |
| med:falls-who | geriatric | HIGH | yes: dose text | geriatrician | none | 1 | B-GAP 38-57 |
| med:family-history-medlineplus | genetics | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | - |
| med:family-issues-medlineplus | social-care | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:family-planning-who | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: child, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 38-57 |
| med:febrile-seizures | adolescent-paediatric | HIGH | yes: folder; keywords: child, dose; dose text | paediatrician | none | - | B-GAP 1-20 |
| med:female-genital-mutilation | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | 1 | - |
| med:female-infertility-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, medicine | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:femoral-hernia-nhs | gastroenterology | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | - |
| med:fetal-alcohol-spectrum-disorder-nhs | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, baby, child, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:fetal-alcohol-spectrum-disorders-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: child, medicine, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:fetal-health-and-development-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:fever-medlineplus | symptoms | HIGH | yes: keywords: child, medicine | GP | none | - | - |
| med:fever-under-5s | adolescent-paediatric | HIGH | yes: folder; keywords: child; dose text | paediatrician | none | - | - |
| med:fibroids-nhs | womens-health | HIGH | yes: keywords: child, pregnan | gynaecologist or GP | none | - | - |
| med:first-aid-medlineplus | emergency-injury | HIGH | yes: folder; keywords: 911, emergency | emergency medicine physician | none | - | - |
| med:flat-feet-nhs | musculoskeletal | HIGH | yes: keywords: child | rheumatologist or orthopaedic clinician | none | - | - |
| med:flat-head-syndrome-nhs | adolescent-paediatric | HIGH | yes: folder; keywords: baby | paediatrician | none | - | - |
| med:floods-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:flu-medlineplus | infectious-disease | HIGH | yes: keywords: newborn | infectious diseases physician or GP | none | - | - |
| med:flu-shot-medlineplus | immunisation | HIGH | yes: folder; keywords: pregnan, vaccin | public health or immunisation clinician (paediatric) | none | - | - |
| med:food-allergy | immunology-allergy | HIGH | yes: keywords: infant, supplement | immunologist or allergist | none | - | - |
| med:food-labeling-medlineplus | nutrition | HIGH | yes: dose text | dietitian or public health nutritionist | none | - | - |
| med:food-poisoning | gastrointestinal | HIGH | yes: keywords: 999, child, poison | gastroenterologist | none | - | B-GAP 21-37 |
| med:food-safety-medlineplus | gastrointestinal | HIGH | yes: keywords: poison | gastroenterologist | none | - | B-GAP 38-57 |
| med:food-safety-who | gastrointestinal | HIGH | yes: keywords: cancer, child, infant, poison; dose text | gastroenterologist | none | 1 | B-GAP 62 |
| med:foodborne-illness-medlineplus | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | - |
| med:foodborne-trematode-infections-who | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:fragile-x-syndrome-medlineplus | genetics | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:frostbite | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:fungal-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, medicine | infectious diseases physician or GP | none | - | - |
| med:fungal-nail-infection-nhs | dermatology | HIGH | yes: keywords: medicine | dermatologist | none | - | - |
| med:g6pd-deficiency-medlineplus | haematology | HIGH | yes: keywords: medicine | haematologist | none | - | - |
| med:gallbladder-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:gambling-who | mental-health | HIGH | yes: keywords: suicid; dose text | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:gangrene | cardiovascular | HIGH | yes: keywords: antibiotic | cardiologist or GP | none | - | - |
| med:gastritis-nhs | gastrointestinal | HIGH | yes: keywords: antibiotic, emergency | gastroenterologist | none | - | - |
| med:gastro-oesophageal-reflux-disease | gastrointestinal | HIGH | yes: keywords: contraindicat, dose, medicine, pregnan; dose text | gastroenterologist | none | - | - |
| med:gastroenteritis-medlineplus | infectious-disease | HIGH | yes: keywords: medicine, poison | infectious diseases physician or GP | none | - | - |
| med:gastrointestinal-bleeding | gastrointestinal | HIGH | yes: keywords: emergency | gastroenterologist | none | - | B-GAP 1-20 |
| med:gaucher-disease-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: child, infant, medicine | clinical geneticist or paediatrician | none | - | - |
| med:gender-dysphoria-and-incongruence-nhs | mental-health | HIGH | yes: keywords: child, paediatric, self-harm | psychiatrist or mental-health clinician | none | - | - |
| med:generalised-anxiety-disorder | mental-health | HIGH | yes: keywords: child, contraindicat, drug, medicine, pregnan | psychiatrist or mental-health clinician | none | 1 | - |
| med:genital-herpes | sexual-health | HIGH | yes: keywords: babies, medicine, newborn | GP or relevant specialist | none | - | - |
| med:genital-warts | sexual-health | HIGH | yes: keywords: baby, vaccin | GP or relevant specialist | none | - | - |
| med:gestational-diabetes | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:giardia-infections-medlineplus | infectious-disease | HIGH | yes: keywords: child | infectious diseases physician or GP | none | - | - |
| med:giardiasis-nhs | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | - |
| med:ginger | traditional | HIGH | yes: folder; keywords: breastfe, paediatric, pregnan, supplement; dose text | clinical pharmacist or pharmacologist (herbal/supplement safety) | 1 unverified | - | - |
| med:ginkgo-biloba | traditional | HIGH | yes: folder; keywords: pregnan | clinical pharmacist or pharmacologist (herbal/supplement safety) | 1 unverified | - | - |
| med:glandular-fever-nhs | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | - |
| med:glaucoma | ophthalmology-ent | HIGH | yes: keywords: 999, child, contraindicat, drug, medicine, pregnan | ophthalmologist or ENT surgeon | none | - | - |
| med:global-health-medlineplus | health-systems | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:glue-ear-nhs | ear-nose-throat | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | - |
| med:gluten-sensitivity-medlineplus | gastrointestinal | HIGH | yes: keywords: medicine | gastroenterologist | none | - | - |
| med:goitre-nhs | endocrinology | HIGH | yes: keywords: ambulance | GP or relevant specialist | none | - | - |
| med:gonorrhea-medlineplus | sexual-health | HIGH | yes: keywords: drug, pregnan | GP or relevant specialist | none | - | - |
| med:gonorrhoea-nhs | sexual-health | HIGH | yes: keywords: dose, pregnan, vaccin; dose text | GP or relevant specialist | none | - | B-GAP batch 179 |
| med:gonorrhoea-who | infectious-disease | HIGH | yes: keywords: antibiotic, neonat | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:gout | musculoskeletal | HIGH | yes: keywords: contraindicat, drug | rheumatologist or orthopaedic clinician | none | - | - |
| med:granuloma-annulare-nhs | dermatology | HIGH | yes: keywords: child | dermatologist | none | - | - |
| med:granulomatosis-with-polyangiitis-medlineplus | rheumatology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:granulomatosis-with-polyangiitis-nhs | rheumatology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | - |
| med:group-b-strep-nhs | infectious-disease | HIGH | yes: keywords: baby, pregnan | infectious diseases physician or GP | none | - | - |
| med:group-b-streptococcus-who | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: antibiotic, babies, infant, pregnan, vaccin; dose text | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 38-57 |
| med:growing-pains-nhs | musculoskeletal | HIGH | yes: keywords: child | rheumatologist or orthopaedic clinician | none | - | - |
| med:growth-disorders-medlineplus | endocrinology | HIGH | yes: keywords: child, tumour | GP or relevant specialist | none | - | B-GAP 127 |
| med:guillain-barre-nhs | neurological | HIGH | yes: keywords: 999 | neurologist | none | - | B-GAP 38-57 |
| med:guillain-barre-syndrome-medlineplus | neurological | HIGH | yes: keywords: medicine, vaccin | neurologist | none | - | B-GAP 127 |
| med:guillain-barre-who | neurological | HIGH | yes: keywords: vaccin | neurologist | none | 1 | B-GAP batch 168 |
| med:gynaecomastia-nhs | endocrinology | HIGH | yes: keywords: newborn | GP or relevant specialist | none | - | B-GAP 127 |
| med:h1n1-flu-swine-flu-medlineplus | infectious-disease | HIGH | yes: keywords: medicine, vaccin | infectious diseases physician or GP | none | - | B-GAP 127 |
| med:haemochromatosis-nhs | haematology | HIGH | yes: keywords: child | haematologist | none | - | B-GAP 127 |
| med:haemolytic-disease-fetus-newborn | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, neonat, newborn, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:haemophilia | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | - | - |
| med:haemophilus-infections-medlineplus | infectious-disease | HIGH | yes: keywords: child | infectious diseases physician or GP | none | - | B-GAP 127 |
| med:haemophilus-influenzae-type-b-hib-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, babies, child, emergency, medicine, vaccin | infectious diseases physician or GP | none | - | B-GAP 127 |
| med:haemorrhagic-fevers | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:hair-loss-medlineplus | dermatology | HIGH | yes: keywords: cancer, medicine | dermatologist | none | - | B-GAP 128 |
| med:hair-loss-nhs | dermatology | HIGH | yes: keywords: cancer; dose text | dermatologist | none | - | GAP2 batch 68 |
| med:hand-foot-mouth-disease-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, child, pregnan | infectious diseases physician or GP | none | - | B-GAP batch 179 |
| med:hantavirus-infections-medlineplus | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | B-GAP 128 |
| med:hantavirus-who | infectious-disease | HIGH | yes: dose text | infectious diseases physician or GP | none | 1 | B-GAP 63 |
| med:hay-fever-medlineplus | allergy | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 144 |
| med:hay-fever-nhs | allergy | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP 128 |
| med:head-and-neck-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:head-injuries-medlineplus | emergency-injury | HIGH | yes: folder; keywords: emergency | emergency medicine physician | none | - | B-GAP 38-57 |
| med:head-injury | emergency-poisoning | HIGH | yes: folder; keywords: emergency | medical toxicologist or emergency physician | none | - | - |
| med:head-lice-and-nits-nhs | infectious-disease | HIGH | yes: keywords: child | infectious diseases physician or GP | none | - | B-GAP batch 129 |
| med:headache-disorders | neurological | HIGH | yes: keywords: 999; dose text | neurologist | none | 1 | - |
| med:health-care-waste-who | environmental-occupational | HIGH | yes: dose text | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:health-literacy-who | preventive-screening | HIGH | yes: keywords: child | public health clinician | none | 1 | B-GAP 38-57 |
| med:healthy-diet-who | nutrition | HIGH | yes: keywords: child | dietitian or public health nutritionist | none | 1 | B-GAP 38-57 |
| med:hearing-aids-medlineplus | ear-nose-throat | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 129 |
| med:hearing-disorders-and-deafness-medlineplus | ear-nose-throat | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 129 |
| med:hearing-loss | ophthalmology-ent | HIGH | yes: keywords: 111, antibiotic, child, contraindicat, medicine, pregnan | ophthalmologist or ENT surgeon | none | 1 | - |
| med:hearing-problems-children | ophthalmology-ent | HIGH | yes: keywords: babies, child | ophthalmologist or ENT surgeon | none | - | B-GAP 1-20 |
| med:heart-attack-medlineplus-nhs | cardiovascular | HIGH | yes: keywords: 911, emergency, medicine | cardiologist or GP | none | - | B-GAP 38-57 |
| med:heart-diseases-medlineplus | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | B-GAP batch 130 |
| med:heart-failure | cardiovascular | HIGH | yes: keywords: 999, contraindicat, drug, medicine, pregnan | cardiologist or GP | none | - | - |
| med:heart-rhythm-problems-nhs | heart-and-circulation | HIGH | yes: keywords: emergency | GP or relevant specialist | none | - | - |
| med:heart-surgery-medlineplus | cardiovascular | HIGH | yes: keywords: emergency | cardiologist or GP | none | - | B-GAP batch 130 |
| med:heart-transplantation-medlineplus | cardiovascular | HIGH | yes: dose text | cardiologist or GP | none | - | B-GAP batch 130 |
| med:heart-valve-disease-nhs | cardiovascular | HIGH | yes: keywords: emergency, medicine, pregnan | cardiologist or GP | none | - | B-GAP batch 130 |
| med:heartburn-medlineplus | gastrointestinal | HIGH | yes: keywords: medicine, pregnan | gastroenterologist | none | - | B-GAP batch 130 |
| med:heat-and-health-who | environmental-occupational | HIGH | yes: keywords: emergency; dose text | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:heat-exhaustion-and-heatstroke | emergency-injury | HIGH | yes: folder; keywords: emergency | emergency medicine physician | none | - | B-GAP 1-20 |
| med:heat-illness-medlineplus | emergency-injury | HIGH | yes: folder; keywords: child, medicine | emergency medicine physician | none | - | B-GAP batch 130 |
| med:heat-rash-prickly-heat-nhs | dermatology | HIGH | yes: keywords: child | dermatologist | none | - | B-GAP batch 131 |
| med:heel-pain-nhs | musculoskeletal | HIGH | yes: keywords: 111 | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 68 |
| med:helicobacter-pylori-infections-medlineplus | gastrointestinal | HIGH | yes: keywords: cancer | gastroenterologist | none | - | B-GAP batch 131 |
| med:hemochromatosis-medlineplus | haematology | HIGH | yes: keywords: medicine | haematologist | none | - | B-GAP batch 131 |
| med:hemorrhagic-stroke-medlineplus | cardiovascular | HIGH | yes: keywords: emergency | cardiologist or GP | none | - | B-GAP 38-57 |
| med:hemorrhoids-medlineplus | gastrointestinal | HIGH | yes: keywords: supplement | gastroenterologist | none | - | B-GAP batch 131 |
| med:henoch-schonlein-purpura-nhs | immunology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | B-GAP batch 131 |
| med:hepatitis | infectious-disease | HIGH | yes: keywords: 111, poison, vaccin | infectious diseases physician or GP | none | - | B-GAP batch 132 |
| med:hepatitis-a-medlineplus | infectious-disease | HIGH | yes: keywords: child, vaccin | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:hepatitis-a-nhs-who | infectious-disease | HIGH | yes: keywords: vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 63 |
| med:hepatitis-b | infectious-disease | HIGH | yes: keywords: child, vaccin | infectious diseases physician or GP | none | 1 | - |
| med:hepatitis-b-medlineplus | infectious-disease | HIGH | yes: keywords: child, vaccin | infectious diseases physician or GP | none | - | B-GAP batch 132 |
| med:hepatitis-c | infectious-disease | HIGH | yes: keywords: drug; dose text | infectious diseases physician or GP | none | 1 | - |
| med:hepatitis-c-medlineplus | infectious-disease | HIGH | yes: keywords: cancer, drug | infectious diseases physician or GP | none | - | B-GAP batch 132 |
| med:hepatitis-d-who | infectious-disease | HIGH | yes: dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:hepatitis-e-who | infectious-disease | HIGH | yes: keywords: vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:herbal-medicine | traditional | HIGH | yes: folder; keywords: dose, herbal, medicine; dose text | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | B-GAP 1-20 |
| med:herbal-medicines-safety | traditional | HIGH | yes: folder; keywords: herbal, medicine | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | - |
| med:hereditary-haemorrhagic-telangiectasia | congenital-genetic | HIGH | yes: folder; keywords: child | clinical geneticist or paediatrician | none | - | B-GAP 1-20 |
| med:hereditary-spastic-paraplegia-nhs | neurological | HIGH | yes: dose text | neurologist | none | - | B-GAP batch 132 |
| med:hernia-nhs | gastrointestinal | HIGH | yes: keywords: 111, medicine | gastroenterologist | none | - | B-GAP batch 144 |
| med:herniated-disk-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 132 |
| med:heroin-medlineplus | substance-use | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | B-GAP batch 133 |
| med:herpes-simplex-eye-infections-nhs | ophthalmology | HIGH | yes: keywords: emergency | GP or relevant specialist | none | - | - |
| med:herpes-simplex-medlineplus | infectious-disease | HIGH | yes: keywords: newborn | infectious diseases physician or GP | none | - | B-GAP batch 133 |
| med:herpes-simplex-virus-who | infectious-disease | HIGH | yes: keywords: medicine; dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:hiatus-hernia-nhs | gastrointestinal | HIGH | yes: keywords: medicine, pregnan | gastroenterologist | none | - | B-GAP batch 132 |
| med:hidradenitis-suppurativa-nhs | dermatology | HIGH | yes: keywords: antibiotic | dermatologist | none | - | B-GAP batch 133 |
| med:high-blood-pressure-in-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: medicine, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:high-blood-sugar-hyperglycaemia-nhs | endocrinology | HIGH | yes: keywords: emergency | GP or relevant specialist | none | - | B-GAP batch 133 |
| med:high-cholesterol-children-teens | cardiovascular | HIGH | yes: keywords: child, medicine; dose text | cardiologist or GP | none | - | B-GAP 1-20 |
| med:hip-injuries-and-disorders-medlineplus | musculoskeletal | HIGH | yes: keywords: babies, medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 134 |
| med:hip-replacement-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 134 |
| med:hirschsprungs-disease-nhs | gastrointestinal | HIGH | yes: keywords: babies, child | gastroenterologist | none | - | B-GAP batch 134 |
| med:hiv | infectious-disease | HIGH | yes: dose text | infectious diseases physician or GP | none | 1 | - |
| med:hiv-and-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, medicine | infectious diseases physician or GP | none | - | B-GAP batch 134 |
| med:hiv-and-pregnancy | infectious-disease | HIGH | yes: keywords: medicine, pregnan; dose text | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:hiv-drug-resistance | infectious-disease | HIGH | yes: keywords: drug; dose text | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:hiv-in-women-medlineplus | sexual-health | HIGH | yes: keywords: baby, medicine | GP or relevant specialist | none | - | B-GAP batch 134 |
| med:hiv-medicines | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:hiv-medlineplus | sexual-health | HIGH | yes: keywords: baby, medicine | GP or relevant specialist | none | - | B-GAP batch 134 |
| med:hiv-prep-and-pep-medlineplus | sexual-health | HIGH | yes: keywords: baby, drug, medicine; dose text | GP or relevant specialist | none | - | B-GAP batch 134 |
| med:hives | dermatology | HIGH | yes: keywords: drug | dermatologist | none | - | - |
| med:hodgkin-lymphoma-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, child | oncologist | none | - | B-GAP 21-37 |
| med:homelessness-and-health-medlineplus | social-care | HIGH | yes: keywords: child | GP or relevant specialist | none | - | B-GAP batch 135 |
| med:hormones-medlineplus | endocrinology | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | B-GAP batch 135 |
| med:hospice-care | palliative-care | HIGH | yes: folder; keywords: cancer | palliative care physician | none | - | - |
| med:household-air-pollution | environmental-occupational | HIGH | yes: keywords: child | occupational physician or public health clinician | none | 1 | - |
| med:how-to-lower-cholesterol-medlineplus | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | B-GAP batch 135 |
| med:how-to-lower-cholesterol-with-diet-medlineplus | nutrition | HIGH | yes: keywords: medicine | dietitian or public health nutritionist | none | - | B-GAP batch 135 |
| med:hpv-medlineplus | sexual-health | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 136 |
| med:htlv-1-who | infectious-disease | HIGH | yes: keywords: breastfe, cancer, child; dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:human-papillomavirus | immunisation | HIGH | yes: folder; keywords: cancer, vaccin | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:human-papillomavirus-hpv-nhs | sexual-health | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 136 |
| med:huntingtons-disease-medlineplus-nhs | neurological | HIGH | yes: keywords: child, medicine | neurologist | none | - | B-GAP batch 136 |
| med:hurricanes-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP batch 136 |
| med:hydrocephalus-medlineplus-nhs | neurological | HIGH | yes: keywords: babies, child, pregnan, tumour | neurologist | none | - | B-GAP batch 136 |
| med:hydronephrosis-nhs | kidneys-and-urinary | HIGH | yes: keywords: baby, medicine | GP or relevant specialist | none | - | B-GAP batch 137 |
| med:hyperacusis-nhs | ear-nose-throat | HIGH | yes: keywords: child | GP or relevant specialist | none | - | B-GAP batch 137 |
| med:hypertension-adult | cardiovascular | HIGH | yes: keywords: contraindicat, drug, medicine, paediatric | cardiologist or GP | 2 conflicting | - | - |
| med:hypertension-who | cardiovascular | HIGH | yes: keywords: drug; dose text | cardiologist or GP | none | 1 | B-GAP 38-57 |
| med:hypoglycemia-medlineplus | endocrinology | HIGH | yes: keywords: medicine; dose text | GP or relevant specialist | none | - | B-GAP batch 137 |
| med:hypoparathyroidism-nhs | endocrinology | HIGH | yes: keywords: cancer, supplement | GP or relevant specialist | none | - | B-GAP batch 137 |
| med:hypothermia | emergency-injury | HIGH | yes: folder; keywords: emergency | emergency medicine physician | none | - | B-GAP 1-20 |
| med:hysterectomy-medlineplus | womens-health | HIGH | yes: keywords: cancer, medicine, pregnan | gynaecologist or GP | none | - | B-GAP batch 138 |
| med:ichthyosis-nhs | dermatology | HIGH | yes: keywords: medicine | dermatologist | none | - | B-GAP batch 138 |
| med:idiopathic-pulmonary-fibrosis-nhs | respiratory | HIGH | yes: keywords: medicine | respiratory physician or GP | none | - | B-GAP batch 138 |
| med:impetigo-medlineplus-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, child | infectious diseases physician or GP | none | - | B-GAP batch 138 |
| med:improve-mental-health-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:indigestion-medlineplus-nhs | gastrointestinal | HIGH | yes: keywords: cancer, medicine, pregnan | gastroenterologist | none | - | B-GAP batch 139 |
| med:indoor-air-pollution-medlineplus | environmental-health | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 139 |
| med:infant-and-newborn-care | adolescent-paediatric | HIGH | yes: folder; keywords: babies, newborn | paediatrician | none | - | B-GAP 1-20 |
| med:infant-and-newborn-development | adolescent-paediatric | HIGH | yes: folder; keywords: babies, baby | paediatrician | none | - | B-GAP 1-20 |
| med:infant-and-newborn-nutrition | nutrition | HIGH | yes: keywords: babies, breastfe, infant | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:infant-safe-sleep | adolescent-paediatric | HIGH | yes: folder; keywords: babies, baby, drug, pregnan | paediatrician | none | - | - |
| med:infant-young-child-feeding | nutrition | HIGH | yes: keywords: child, infant | dietitian or public health nutritionist | none | 1 | - |
| med:infected-piercings-nhs | dermatology | HIGH | yes: keywords: 111, antibiotic | dermatologist | none | - | B-GAP batch 145 |
| med:infection-control-who | infectious-disease | HIGH | yes: keywords: interaction | infectious diseases physician or GP | none | 1 | B-GAP batch 145 |
| med:infections-and-pregnancy | infectious-disease | HIGH | yes: keywords: medicine, pregnan, vaccin | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:infectious-arthritis-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 139 |
| med:infectious-mononucleosis-medlineplus | infectious-disease | HIGH | yes: keywords: child | infectious diseases physician or GP | none | - | B-GAP batch 139 |
| med:infertility | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | - | - |
| med:infertility-medlineplus | womens-health | HIGH | yes: keywords: medicine, pregnan | gynaecologist or GP | none | - | B-GAP 38-57 |
| med:infertility-who | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | 1 | B-GAP 63 |
| med:influenza-seasonal | infectious-disease | HIGH | yes: keywords: 111, antibiotic, child, drug, pregnan, vaccin | infectious diseases physician or GP | none | 1 | - |
| med:influenza-zoonotic-who | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | B-GAP 63 |
| med:inhalation-injuries-medlineplus | emergency-injury | HIGH | yes: folder; keywords: medicine | emergency medicine physician | none | - | B-GAP batch 140 |
| med:injuries-violence-who | emergency-injury | HIGH | yes: folder; keywords: child, suicid; dose text | emergency medicine physician | none | 1 | B-GAP 38-57 |
| med:insect-bites-and-stings | emergency-injury | HIGH | yes: folder; keywords: drug, poison | emergency medicine physician | none | - | B-GAP 21-37 |
| med:insomnia-medlineplus-nhs | mental-health | HIGH | yes: keywords: child, medicine | psychiatrist or mental-health clinician | none | - | B-GAP batch 140 |
| med:interstitial-lung-diseases-medlineplus | lungs-and-breathing | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 145 |
| med:intestinal-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:intestinal-obstruction-medlineplus | gastrointestinal | HIGH | yes: keywords: cancer, emergency, medicine | gastroenterologist | none | - | B-GAP batch 180 |
| med:intimate-partner-violence | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | - | - |
| med:intracranial-hypertension-nhs | neurological | HIGH | yes: keywords: tumour | neurologist | none | - | B-GAP batch 140 |
| med:intrauterine-devices-who | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: contraindicat, emergency, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 38-57 |
| med:ionizing-radiation-who | environmental-occupational | HIGH | yes: keywords: dose; dose text | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:iron-deficiency-anaemia-adults | haematology | HIGH | yes: keywords: pregnan | haematologist | none | - | - |
| med:iron-deficiency-anaemia-children | haematology | HIGH | yes: keywords: child, dose, supplement; dose text | haematologist | none | - | - |
| med:irritable-bowel-syndrome | gastrointestinal | HIGH | yes: keywords: contraindicat, dose, medicine, pregnan; dose text | gastroenterologist | none | - | - |
| med:islet-cell-transplantation-medlineplus | endocrinology | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | B-GAP batch 141 |
| med:itching-medlineplus | symptoms | HIGH | yes: keywords: medicine | GP | none | - | B-GAP batch 141 |
| med:japanese-encephalitis-nhs | infectious-disease | HIGH | yes: keywords: medicine, vaccin | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:japanese-encephalitis-who | infectious-disease | HIGH | yes: keywords: child, vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 63 |
| med:jaundice-babies | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:jaundice-medlineplus | gastroenterology | HIGH | yes: keywords: babies | GP or relevant specialist | none | - | B-GAP batch 144 |
| med:jaundice-nhs | gastroenterology | HIGH | yes: keywords: 111, newborn | GP or relevant specialist | none | - | B-GAP batch 141 |
| med:jaw-injuries-and-disorders-medlineplus | musculoskeletal | HIGH | yes: keywords: tumour | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 141 |
| med:jet-lag-nhs | travel-medicine | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 141 |
| med:joint-hypermobility-syndrome-nhs | musculoskeletal | HIGH | yes: keywords: child | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 142 |
| med:juvenile-arthritis-medlineplus | musculoskeletal | HIGH | yes: keywords: child | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 142 |
| med:kaposi-sarcoma-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, medicine | oncologist | none | - | B-GAP 21-37 |
| med:kava | traditional | HIGH | yes: folder; keywords: contraindicat, drug, pregnan | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | - |
| med:kawasaki-disease-medlineplus-nhs | heart-and-circulation | HIGH | yes: keywords: babies, child, medicine | GP or relevant specialist | none | - | B-GAP batch 142 |
| med:kidney-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:kidney-cysts-medlineplus | kidneys-and-urinary | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 142 |
| med:kidney-diseases-medlineplus | kidneys-and-urinary | HIGH | yes: keywords: cancer, medicine | GP or relevant specialist | none | - | B-GAP batch 142 |
| med:kidney-infection-nhs | kidneys-and-urinary | HIGH | yes: keywords: 111, 999, antibiotic, child, pregnan | GP or relevant specialist | none | - | B-GAP batch 146 |
| med:kidney-stones | renal-urological | HIGH | yes: keywords: 111, child, dose, drug, medicine, pregnan; dose text | nephrologist or urologist | none | - | - |
| med:kidney-transplantation-medlineplus | kidneys-and-urinary | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | B-GAP batch 146 |
| med:klinefelter-syndrome-medlineplus-nhs | genetics | HIGH | yes: keywords: child | GP or relevant specialist | none | - | B-GAP batch 146 |
| med:knocked-out-tooth-nhs | dental-oral-health | HIGH | yes: keywords: baby, child, emergency | dentist | none | - | B-GAP batch 147 |
| med:kyphosis-nhs | musculoskeletal | HIGH | yes: keywords: baby, child, medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 147 |
| med:labial-fusion-nhs | womens-health | HIGH | yes: keywords: babies, child | gynaecologist or GP | none | - | B-GAP batch 147 |
| med:laboratory-tests-medlineplus | pathology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 147 |
| med:labyrinthitis-nhs | ear-nose-throat | HIGH | yes: keywords: 111, antibiotic, medicine | GP or relevant specialist | none | - | B-GAP batch 147 |
| med:lactose-intolerance-medlineplus-nhs | gastroenterology | HIGH | yes: keywords: supplement | GP or relevant specialist | none | - | B-GAP batch 148 |
| med:lambert-eaton-myasthenic-syndrome-nhs | neurological | HIGH | yes: keywords: cancer, medicine | neurologist | none | - | B-GAP batch 148 |
| med:laryngitis-nhs | ear-nose-throat | HIGH | yes: keywords: 111, child, vaccin | GP or relevant specialist | none | - | B-GAP batch 148 |
| med:lassa-fever-who | infectious-disease | HIGH | yes: dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:latex-allergy-medlineplus | immunology-allergy | HIGH | yes: keywords: medicine | immunologist or allergist | none | - | B-GAP batch 148 |
| med:lazy-eye-nhs | ophthalmology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | - |
| med:ldl-bad-cholesterol-medlineplus | cardiovascular | HIGH | yes: keywords: medicine; dose text | cardiologist or GP | none | - | B-GAP batch 148 |
| med:lead-poisoning | environmental-occupational | HIGH | yes: keywords: child, poison | occupational physician or public health clinician | none | 1 | - |
| med:lead-poisoning-medlineplus | environmental-occupational | HIGH | yes: keywords: child, poison, pregnan | occupational physician or public health clinician | none | 1 | B-GAP 21-37 |
| med:learning-disabilities-medlineplus-nhs | neurological | HIGH | yes: keywords: child | neurologist | none | - | B-GAP batch 149 |
| med:leg-cramps-nhs | musculoskeletal | HIGH | yes: keywords: pregnan | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 149 |
| med:leg-injuries-and-disorders-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP batch 149 |
| med:legionellosis-who | infectious-disease | HIGH | yes: keywords: vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:legionnaires-disease-medlineplus-nhs | infectious-disease | HIGH | yes: keywords: 111, antibiotic | infectious diseases physician or GP | none | - | B-GAP batch 149 |
| med:leishmaniasis-medlineplus | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:leishmaniasis-who | infectious-disease | HIGH | yes: dose text | infectious diseases physician or GP | none | 1 | B-GAP 63 |
| med:leptospirosis-nhs | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | B-GAP batch 149 |
| med:leukaemia-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:leukodystrophies-medlineplus | neurological | HIGH | yes: keywords: child | neurologist | none | - | B-GAP batch 149 |
| med:leukoplakia-nhs | dental-oral-health | HIGH | yes: keywords: cancer | dentist | none | - | B-GAP batch 150 |
| med:lichen-sclerosus-nhs | dermatology | HIGH | yes: keywords: cancer, child | dermatologist | none | - | B-GAP batch 150 |
| med:limb-loss-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 150 |
| med:lipid-metabolism-disorders-medlineplus | metabolic | HIGH | yes: keywords: medicine, newborn | GP or relevant specialist | none | - | B-GAP batch 150 |
| med:listeria-infections-medlineplus | infectious-disease | HIGH | yes: keywords: pregnan | infectious diseases physician or GP | none | - | B-GAP batch 151 |
| med:listeriosis-nhs | infectious-disease | HIGH | yes: keywords: babies, pregnan | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:listeriosis-who | infectious-disease | HIGH | yes: keywords: pregnan | infectious diseases physician or GP | none | 1 | B-GAP 64 |
| med:liver-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, poison | oncologist | none | - | B-GAP 21-37 |
| med:liver-disease-nhs | gastroenterology | HIGH | yes: keywords: vaccin | GP or relevant specialist | none | - | B-GAP batch 151 |
| med:liver-diseases-medlineplus | gastroenterology | HIGH | yes: keywords: drug, poison | GP or relevant specialist | none | - | B-GAP batch 151 |
| med:liver-transplantation-medlineplus | gastroenterology | HIGH | yes: keywords: child, drug | GP or relevant specialist | none | - | B-GAP batch 151 |
| med:living-with-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:living-with-hiv-medlineplus | infectious-disease | HIGH | yes: keywords: cancer, medicine, vaccin | infectious diseases physician or GP | none | - | B-GAP batch 151 |
| med:long-covid-medlineplus-nhs | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | B-GAP batch 152 |
| med:long-qt-syndrome-nhs | heart-and-circulation | HIGH | yes: keywords: 999, medicine | GP or relevant specialist | none | - | B-GAP batch 152 |
| med:long-sightedness-nhs | ophthalmology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | B-GAP batch 152 |
| med:low-back-pain | musculoskeletal | HIGH | yes: keywords: 111, cancer, contraindicat, drug, medicine, pregnan | rheumatologist or orthopaedic clinician | 1 conflicting | 2 | - |
| med:low-blood-pressure-medlineplus | heart-and-circulation | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 152 |
| med:low-blood-sugar-hypoglycaemia-nhs | endocrinology | HIGH | yes: keywords: medicine; dose text | GP or relevant specialist | none | - | B-GAP batch 137 |
| med:low-sperm-count-nhs | mens-health | HIGH | yes: keywords: baby, pregnan | urologist or GP | none | - | B-GAP batch 152 |
| med:low-white-blood-cell-count-nhs | haematology | HIGH | yes: keywords: antibiotic, cancer; dose text | haematologist | none | - | B-GAP batch 152 |
| med:lower-urinary-tract-symptoms-men | mens-health | HIGH | yes: keywords: drug; dose text | urologist or GP | none | - | - |
| med:lung-cancer | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | 1 | - |
| med:lung-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:lung-diseases-medlineplus | lungs-and-breathing | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 153 |
| med:lung-transplantation-medlineplus | lungs-and-breathing | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 153 |
| med:lupus-medlineplus-nhs | rheumatology | HIGH | yes: keywords: drug, medicine, pregnan | GP or relevant specialist | none | - | B-GAP batch 153 |
| med:lyme-disease-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, child | infectious diseases physician or GP | none | - | B-GAP batch 153 |
| med:lymphatic-diseases-medlineplus | immunology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 153 |
| med:lymphatic-filariasis-who | infectious-disease | HIGH | yes: keywords: child, medicine | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:lymphedema-medlineplus | immunology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 153 |
| med:lymphoedema-nhs | immunology | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 154 |
| med:lymphoma-medlineplus | oncology | HIGH | yes: folder; keywords: drug | oncologist | none | - | B-GAP 21-37 |
| med:malabsorption-syndromes-medlineplus | gastroenterology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 154 |
| med:malaria | infectious-disease | HIGH | yes: keywords: child; dose text | infectious diseases physician or GP | none | 1 | - |
| med:malaria-medlineplus | infectious-disease | HIGH | yes: keywords: drug, medicine | infectious diseases physician or GP | none | - | B-GAP batch 154 |
| med:male-breast-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:male-infertility-medlineplus | mens-health | HIGH | yes: keywords: babies, medicine | urologist or GP | none | - | B-GAP batch 154 |
| med:male-menopause-nhs | mens-health | HIGH | yes: dose text | urologist or GP | none | - | B-GAP batch 154 |
| med:mallet-finger-nhs | musculoskeletal | HIGH | yes: keywords: 111 | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 155 |
| med:malnutrition | nutrition | HIGH | yes: keywords: child | dietitian or public health nutritionist | none | 1 | - |
| med:malnutrition-medlineplus-nhs | nutrition | HIGH | yes: keywords: child | dietitian or public health nutritionist | none | - | B-GAP batch 155 |
| med:mammography-medlineplus | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | B-GAP batch 155 |
| med:marburg-virus-disease-who | infectious-disease | HIGH | yes: keywords: vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:marfan-syndrome-medlineplus-nhs | genetics | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | B-GAP batch 155 |
| med:mastectomy-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, tumour | oncologist | none | - | B-GAP batch 155 |
| med:mastitis-nhs | womens-health | HIGH | yes: keywords: 111, antibiotic, baby, breastfe | gynaecologist or GP | none | - | B-GAP batch 156 |
| med:mastocytosis-nhs | immunology-allergy | HIGH | yes: keywords: child; dose text | immunologist or allergist | none | - | B-GAP batch 156 |
| med:mastoiditis-nhs | ear-nose-throat | HIGH | yes: keywords: antibiotic, child | GP or relevant specialist | none | - | B-GAP batch 156 |
| med:maternal-mortality | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: child, pregnan; dose text | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 1-20 |
| med:measles | infectious-disease | HIGH | yes: keywords: child, drug, pregnan, vaccin; dose text | infectious diseases physician or GP | none | 1 | - |
| med:measles-medlineplus-nhs | infectious-disease | HIGH | yes: keywords: babies, pregnan, vaccin; dose text | infectious diseases physician or GP | none | - | B-GAP batch 156 |
| med:medicaid-medlineplus | health-systems | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | B-GAP batch 156 |
| med:medical-device-safety-medlineplus | health-systems | HIGH | yes: keywords: emergency | GP or relevant specialist | none | - | B-GAP batch 156 |
| med:medical-ethics-medlineplus | health-systems | HIGH | yes: keywords: baby, medicine, pregnan | GP or relevant specialist | none | - | B-GAP batch 157 |
| med:medically-unexplained-symptoms-nhs | mental-health | HIGH | yes: keywords: medicine | psychiatrist or mental-health clinician | none | - | - |
| med:medication-errors | pharmacology-toxicology | HIGH | yes: keywords: medication, medicine | GP or relevant specialist | none | - | B-GAP 1-20 |
| med:medication-safety-overview | emergency-poisoning | HIGH | yes: folder; keywords: drug, medication, medicine, poison, supplement; dose text | medical toxicologist or emergency physician | none | - | - |
| med:medicines-and-children | adolescent-paediatric | HIGH | yes: folder; keywords: child, dose, medicine; dose text | paediatrician | none | - | B-GAP 1-20 |
| med:medicines-safety-and-use | pharmacology-toxicology | HIGH | yes: keywords: drug, medicine | GP or relevant specialist | none | - | B-GAP 1-20 |
| med:melanoma-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:melanoma-skin-cancer | oncology | HIGH | yes: folder; keywords: cancer, child | oncologist | none | 1 | - |
| med:memory-medlineplus | neurological | HIGH | yes: keywords: tumour | neurologist | none | - | B-GAP batch 157 |
| med:menieres-disease-medlineplus | ear-nose-throat | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 157 |
| med:meningitis | infectious-disease | HIGH | yes: dose text | infectious diseases physician or GP | none | 1 | - |
| med:meningitis-medlineplus | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | B-GAP 62 |
| med:meningococcal-disease-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, child, vaccin | infectious diseases physician or GP | none | - | B-GAP batch 158 |
| med:menopause | womens-health | HIGH | yes: keywords: contraindicat, dose; dose text | gynaecologist or GP | none | - | - |
| med:menopause-medlineplus | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | - | B-GAP 38-57 |
| med:menopause-who | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | 1 | B-GAP 64 |
| med:mens-health-medlineplus | mens-health | HIGH | yes: keywords: cancer | urologist or GP | none | - | B-GAP batch 157 |
| med:menstrual-health-who | womens-health | HIGH | yes: keywords: medicine; dose text | gynaecologist or GP | none | 1 | B-GAP 38-57 |
| med:menstruation-medlineplus | womens-health | HIGH | yes: keywords: child, pregnan | gynaecologist or GP | none | - | B-GAP batch 158 |
| med:mental-disorders-overview | mental-health | HIGH | yes: keywords: drug, pregnan, self-harm | psychiatrist or mental-health clinician | none | 1 | - |
| med:mental-health-at-work-who | mental-health | HIGH | yes: dose text | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:mental-health-in-emergencies | mental-health | HIGH | yes: dose text | psychiatrist or mental-health clinician | none | 1 | B-GAP 1-20 |
| med:mental-health-medlineplus-who | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:mercury-medlineplus | environmental-occupational | HIGH | yes: keywords: pregnan | occupational physician or public health clinician | none | - | B-GAP 38-57 |
| med:mercury-who | environmental-occupational | HIGH | yes: keywords: child, vaccin | occupational physician or public health clinician | none | 1 | B-GAP 64 |
| med:mers-nhs | infectious-disease | HIGH | yes: keywords: 111, 999, vaccin | infectious diseases physician or GP | none | - | B-GAP batch 159 |
| med:mers-who | respiratory | HIGH | yes: keywords: vaccin; dose text | respiratory physician or GP | none | 1 | B-GAP 38-57 |
| med:mesothelioma-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:metabolic-syndrome-medlineplus-nhs | metabolic | HIGH | yes: keywords: cancer, medicine | GP or relevant specialist | none | - | B-GAP batch 158 |
| med:migraine | neurological | HIGH | yes: keywords: 111, contraindicat, medication, medicine, neonat, pregnan | neurologist | none | 1 | - |
| med:mild-cognitive-impairment-medlineplus | neurological | HIGH | yes: keywords: drug, medicine | neurologist | none | - | B-GAP batch 159 |
| med:millennium-development-goals-who | preventive-screening | HIGH | yes: keywords: child; dose text | public health clinician | none | 1 | B-GAP 38-57 |
| med:minerals-medlineplus | nutrition | HIGH | yes: keywords: medicine, supplement | dietitian or public health nutritionist | none | - | B-GAP batch 159 |
| med:miscarriage | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: breastfe, paediatric, pregnan; dose text | obstetrician or midwife (neonatal: neonatologist) | 2 conflicting, 2 not retrieved | - | - |
| med:mitochondrial-diseases-medlineplus | metabolic | HIGH | yes: keywords: infant, supplement | GP or relevant specialist | none | - | B-GAP batch 159 |
| med:mitral-valve-prolapse-medlineplus | cardiovascular | HIGH | yes: keywords: antibiotic | cardiologist or GP | none | - | B-GAP batch 159 |
| med:molar-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: cancer, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:moles-medlineplus-nhs | dermatology | HIGH | yes: keywords: cancer | dermatologist | none | - | B-GAP batch 160 |
| med:molluscum-contagiosum-nhs | dermatology | HIGH | yes: keywords: child | dermatologist | none | - | B-GAP batch 160 |
| med:mood-disorders-medlineplus | mental-health | HIGH | yes: keywords: medication | psychiatrist or mental-health clinician | none | - | B-GAP batch 160 |
| med:mosquito-bites | emergency-injury | HIGH | yes: folder; keywords: vaccin | emergency medicine physician | none | - | B-GAP 21-37 |
| med:motion-sickness-medlineplus-nhs | ear-nose-throat | HIGH | yes: keywords: child | GP or relevant specialist | none | - | B-GAP batch 160 |
| med:motor-neurone-disease-nhs | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | B-GAP batch 161 |
| med:motor-vehicle-safety-medlineplus | injury-and-poisoning | HIGH | yes: keywords: child | GP or relevant specialist | none | - | B-GAP batch 161 |
| med:mouth-ulcers | dental-oral-health | HIGH | yes: keywords: antibiotic | dentist | none | - | - |
| med:movement-disorders-medlineplus | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | B-GAP batch 161 |
| med:mpox-medlineplus | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:mpox-nhs-who | infectious-disease | HIGH | yes: keywords: pregnan, vaccin | infectious diseases physician or GP | none | 1 | B-GAP 64 |
| med:mri-scans-medlineplus | pathology | HIGH | yes: keywords: medicine, pregnan | GP or relevant specialist | none | - | B-GAP batch 161 |
| med:mrsa-nhs | infectious-disease | HIGH | yes: keywords: 111, antibiotic | infectious diseases physician or GP | none | - | GAP2 batch 11 |
| med:mucositis-nhs | oncology | HIGH | yes: folder; keywords: 111, cancer | oncologist | none | - | B-GAP batch 181 |
| med:multidrug-resistant-gonorrhoea | infectious-disease | HIGH | yes: keywords: dose, medicine; dose text | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:multiple-myeloma-medlineplus | haematology | HIGH | yes: keywords: drug | haematologist | none | - | B-GAP 21-37 |
| med:multiple-system-atrophy-nhs | neurological | HIGH | yes: keywords: child, medicine | neurologist | none | - | B-GAP batch 181 |
| med:mumps-medlineplus | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | B-GAP batch 181 |
| med:mumps-nhs | infectious-disease | HIGH | yes: keywords: child, dose, vaccin; dose text | infectious diseases physician or GP | none | - | GAP2 batch 12 |
| med:muscle-cramps-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 181 |
| med:muscular-dystrophy-medlineplus | musculoskeletal | HIGH | yes: keywords: child | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 182 |
| med:muscular-dystrophy-nhs | musculoskeletal | HIGH | yes: keywords: child, pregnan | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 12 |
| med:myasthenia-gravis-medlineplus | neurological | HIGH | yes: keywords: emergency, medicine, neonat, pregnan | neurologist | none | - | B-GAP batch 182 |
| med:mycotoxins-who | gastrointestinal | HIGH | yes: keywords: poison | gastroenterologist | none | 1 | B-GAP 38-57 |
| med:myelodysplastic-syndromes-medlineplus | oncology | HIGH | yes: folder; keywords: drug | oncologist | none | - | B-GAP batch 182 |
| med:myopia-outdoor-time | vision | HIGH | yes: keywords: child | optometrist or ophthalmologist | none | - | - |
| med:myositis-medlineplus | musculoskeletal | HIGH | yes: keywords: dose, medication; dose text | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 183 |
| med:myositis-nhs | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 13 |
| med:nail-diseases-medlineplus | dermatology | HIGH | yes: keywords: tumor | dermatologist | none | - | B-GAP batch 183 |
| med:narcolepsy-nhs | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | B-GAP batch 183 |
| med:nasal-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, tumour | oncologist | none | - | B-GAP 21-37 |
| med:nasal-polyps-nhs | ear-nose-throat | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | B-GAP batch 183 |
| med:nasopharyngeal-cancer-nhs | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:natural-toxins-who | gastrointestinal | HIGH | yes: keywords: cancer | gastroenterologist | none | 1 | B-GAP 38-57 |
| med:nausea-and-vomiting-medlineplus | gastrointestinal | HIGH | yes: keywords: medicine | gastroenterologist | none | - | B-GAP batch 183 |
| med:necrotising-fasciitis-nhs | infectious-disease | HIGH | yes: keywords: 111, 999, antibiotic, emergency | infectious diseases physician or GP | none | - | B-GAP batch 184 |
| med:neglected-tropical-diseases | infectious-disease | HIGH | yes: keywords: child; dose text | infectious diseases physician or GP | none | 3 | - |
| med:neonatal-herpes | infectious-disease | HIGH | yes: keywords: baby, dose, neonat, newborn; dose text | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:neonatal-jaundice | adolescent-paediatric | HIGH | yes: folder; keywords: babies, newborn | paediatrician | none | - | - |
| med:nephrotic-syndrome | renal-urological | HIGH | yes: keywords: child, medication, paediatric | nephrologist or urologist | none | - | - |
| med:neural-tube-defects-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: babies, infant, pregnan | clinical geneticist or paediatrician | none | - | B-GAP batch 184 |
| med:neuroblastoma-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, child, dose; dose text | oncologist | none | - | B-GAP batch 184 |
| med:neurofibromatosis-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: child, tumor, tumour | clinical geneticist or paediatrician | none | - | B-GAP batch 184 |
| med:neurofibromatosis-type-1-nhs | congenital-genetic | HIGH | yes: folder; keywords: child, pregnan, tumour; dose text | clinical geneticist or paediatrician | none | - | B-GAP batch 184 |
| med:neurofibromatosis-type-2-nhs | congenital-genetic | HIGH | yes: folder; keywords: child, tumour; dose text | clinical geneticist or paediatrician | none | - | B-GAP batch 184 |
| med:neuromyelitis-optica-nhs | neurological | HIGH | yes: keywords: 111 | neurologist | none | - | B-GAP batch 185 |
| med:newborn-mortality | adolescent-paediatric | HIGH | yes: folder; keywords: child, neonat; dose text | paediatrician | none | 1 | B-GAP 1-20 |
| med:newborn-respiratory-distress-syndrome | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, baby, newborn | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:newborn-screening | adolescent-paediatric | HIGH | yes: folder; keywords: baby, newborn | paediatrician | none | - | B-GAP 1-20 |
| med:newborns-mortality-who | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: child, neonat, newborn; dose text | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 38-57 |
| med:night-terrors-nightmares-nhs | neurological | HIGH | yes: keywords: child | neurologist | none | - | B-GAP batch 185 |
| med:nipah-virus-who | infectious-disease | HIGH | yes: keywords: vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:noma-who | dental-oral-health | HIGH | yes: keywords: child; dose text | dentist | none | 1 | B-GAP 38-57 |
| med:non-alcoholic-fatty-liver-disease-nhs | gastrointestinal | HIGH | yes: keywords: medicine | gastroenterologist | none | - | B-GAP batch 185 |
| med:non-allergic-rhinitis-nhs | ear-nose-throat | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 185 |
| med:non-cancerous-brain-tumours-nhs | oncology | HIGH | yes: folder; keywords: 999, cancer, tumour | oncologist | none | - | B-GAP 21-37 |
| med:non-drug-pain-management | symptoms | HIGH | yes: keywords: drug, overdos; dose text | GP | none | - | B-GAP 1-20 |
| med:noncommunicable-diseases-who | preventive-screening | HIGH | yes: keywords: cancer; dose text | public health clinician | none | 1 | B-GAP 38-57 |
| med:noonan-syndrome-nhs | congenital-genetic | HIGH | yes: folder; keywords: baby, child, paediatric, pregnan; dose text | clinical geneticist or paediatrician | none | - | B-GAP batch 185 |
| med:norovirus-infections-medlineplus | infectious-disease | HIGH | yes: keywords: child, medicine | infectious diseases physician or GP | none | - | B-GAP batch 185 |
| med:nosebleed-nhs | ear-nose-throat | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | B-GAP batch 162 |
| med:nuclear-scans-medlineplus | pathology | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | B-GAP batch 162 |
| med:nursing-midwifery-who | preventive-screening | HIGH | yes: dose text | public health clinician | none | 1 | B-GAP 38-57 |
| med:nutrition-medlineplus | nutrition | HIGH | yes: keywords: baby, cancer | dietitian or public health nutritionist | none | - | B-GAP batch 163 |
| med:nutrition-older-adults-medlineplus | geriatric | HIGH | yes: keywords: cancer, medicine | geriatrician | none | - | B-GAP batch 163 |
| med:obesity-adults | endocrine-metabolic | HIGH | yes: keywords: cancer; dose text | endocrinologist or GP | none | 1 | - |
| med:obesity-children-young-people | nutrition | HIGH | yes: keywords: child, medicine | dietitian or public health nutritionist | none | - | - |
| med:obesity-in-children | nutrition | HIGH | yes: keywords: child, medicine | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:obesity-medlineplus | nutrition | HIGH | yes: keywords: medicine; dose text | dietitian or public health nutritionist | none | - | B-GAP batch 164 |
| med:obsessive-compulsive-disorder-medlineplus | mental-health | HIGH | yes: keywords: pregnan | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:oesophageal-atresia-nhs | congenital-genetic | HIGH | yes: folder; keywords: babies, baby, child | clinical geneticist or paediatrician | none | - | B-GAP batch 165 |
| med:older-adults-mental-health-who | mental-health | HIGH | yes: dose text | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:older-children-young-adolescent-mortality | adolescent-paediatric | HIGH | yes: folder; keywords: child; dose text | paediatrician | none | 1 | B-GAP 1-20 |
| med:onchocerciasis-who | infectious-disease | HIGH | yes: keywords: drug; dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:one-health-who | infectious-disease | HIGH | yes: dose text | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:opioid-overdose | emergency-poisoning | HIGH | yes: folder; keywords: dose, drug, overdos; dose text | medical toxicologist or emergency physician | none | 1 | B-GAP 1-20 |
| med:opioid-use-disorder-treatment | mental-health | HIGH | yes: keywords: dose, medicine; dose text | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:opioids-and-opioid-use-disorder | mental-health | HIGH | yes: keywords: dose, medicine; dose text | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:oral-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:oral-contraceptives-who | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: cancer, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 38-57 |
| med:oral-health-local-approaches | dental-oral-health | HIGH | yes: keywords: child | dentist | none | - | - |
| med:oral-thrush-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, babies, baby, child | infectious diseases physician or GP | none | - | B-GAP batch 161 |
| med:orf-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, vaccin | infectious diseases physician or GP | none | - | B-GAP batch 165 |
| med:organ-transplantation-medlineplus | health-systems | HIGH | yes: keywords: drug, medicine | GP or relevant specialist | none | - | B-GAP batch 166 |
| med:oropouche-virus-disease-who | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:osteoarthritis | musculoskeletal | HIGH | yes: keywords: contraindicat, pregnan | rheumatologist or orthopaedic clinician | none | 1 | - |
| med:osteoarthritis-who | musculoskeletal | HIGH | yes: dose text | rheumatologist or orthopaedic clinician | none | 1 | B-GAP 38-57 |
| med:osteogenesis-imperfecta-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: medicine | clinical geneticist or paediatrician | none | - | B-GAP batch 166 |
| med:osteomyelitis-nhs | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | B-GAP batch 166 |
| med:osteonecrosis-medlineplus | musculoskeletal | HIGH | yes: keywords: cancer, medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 166 |
| med:otitis-media-acute | ophthalmology-ent | HIGH | yes: keywords: antibiotic | ophthalmologist or ENT surgeon | none | - | - |
| med:ovarian-cancer | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | - |
| med:ovarian-cyst-nhs | womens-health | HIGH | yes: keywords: cancer, pregnan | gynaecologist or GP | none | - | B-GAP batch 167 |
| med:ovarian-disorders-medlineplus | womens-health | HIGH | yes: keywords: cancer, pregnan | gynaecologist or GP | none | - | B-GAP batch 167 |
| med:over-the-counter-medicines | pharmacology-toxicology | HIGH | yes: keywords: drug, medicine; dose text | GP or relevant specialist | none | - | B-GAP 1-20 |
| med:overactive-bladder-medlineplus | kidneys-and-urinary | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | B-GAP batch 168 |
| med:oxygen-therapy-medlineplus | lungs-and-breathing | HIGH | yes: keywords: cancer, poison | GP or relevant specialist | none | - | B-GAP batch 168 |
| med:ozone-medlineplus | environmental-health | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | B-GAP batch 162 |
| med:pagets-disease-bone-medlineplus | musculoskeletal | HIGH | yes: keywords: cancer, medicine | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 163 |
| med:pagets-disease-nipple-nhs | oncology | HIGH | yes: folder; keywords: cancer; dose text | oncologist | none | - | B-GAP batch 163 |
| med:pain-medlineplus | symptoms | HIGH | yes: keywords: medicine | GP | none | - | B-GAP batch 163 |
| med:pain-relievers-medlineplus | pharmacology-toxicology | HIGH | yes: keywords: drug, medicine; dose text | GP or relevant specialist | none | - | B-GAP batch 164 |
| med:palliative-care-overview | palliative-care | HIGH | yes: folder; dose text | palliative care physician | none | 1 | - |
| med:pancreas-transplantation-medlineplus | gastrointestinal | HIGH | yes: keywords: drug | gastroenterologist | none | - | GAP2 batch 14 |
| med:pancreatic-cancer | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | - |
| med:pancreatitis-medlineplus | gastrointestinal | HIGH | yes: keywords: antibiotic, medicine | gastroenterologist | none | - | GAP2 batch 14 |
| med:paracetamol-overdose | emergency-poisoning | HIGH | yes: folder; keywords: overdos, poison; dose text | medical toxicologist or emergency physician | none | - | - |
| med:parasitic-diseases-medlineplus | infectious-disease | HIGH | yes: keywords: medicine, pregnan | infectious diseases physician or GP | none | - | GAP2 batch 14 |
| med:parathyroid-disorders-medlineplus | endocrinology | HIGH | yes: keywords: tumor, tumour | GP or relevant specialist | none | - | GAP2 batch 14 |
| med:parkinsons-disease | neurological | HIGH | yes: keywords: contraindicat, interaction, medicine, pregnan | neurologist | none | 1 | - |
| med:patau-syndrome-nhs | congenital-genetic | HIGH | yes: folder; keywords: babies, baby, child, pregnan | clinical geneticist or paediatrician | none | - | GAP2 batch 15 |
| med:patient-safety-medlineplus | preventive-screening | HIGH | yes: keywords: medication, medicine | public health clinician | none | - | B-GAP 38-57 |
| med:patient-safety-who | preventive-screening | HIGH | yes: keywords: medication; dose text | public health clinician | none | 1 | B-GAP 64 |
| med:pelvic-inflammatory-disease-medlineplus | sexual-health | HIGH | yes: keywords: medicine, pregnan | GP or relevant specialist | none | - | GAP2 batch 15 |
| med:pelvic-inflammatory-disease-nhs | sexual-health | HIGH | yes: keywords: antibiotic, pregnan | GP or relevant specialist | none | - | GAP2 batch 15 |
| med:pelvic-organ-prolapse-nhs | womens-health | HIGH | yes: keywords: child | gynaecologist or GP | none | - | GAP2 batch 16 |
| med:pemphigus-medlineplus | dermatology | HIGH | yes: keywords: drug, medicine, tumor | dermatologist | none | - | GAP2 batch 16 |
| med:pemphigus-vulgaris-nhs | dermatology | HIGH | yes: keywords: drug, medicine | dermatologist | none | - | GAP2 batch 16 |
| med:peptic-ulcer-medlineplus | gastrointestinal | HIGH | yes: keywords: medicine | gastroenterologist | none | - | GAP2 batch 16 |
| med:pericarditis-nhs | heart-and-circulation | HIGH | yes: keywords: 999 | GP or relevant specialist | none | - | GAP2 batch 17 |
| med:period-pain-medlineplus | womens-health | HIGH | yes: keywords: child | gynaecologist or GP | none | - | GAP2 batch 17 |
| med:periods-nhs | womens-health | HIGH | yes: keywords: cancer, pregnan; dose text | gynaecologist or GP | none | - | GAP2 batch 17 |
| med:peripheral-arterial-disease-medlineplus | heart-and-circulation | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 17 |
| med:peripheral-nerve-disorders-medlineplus | neurological | HIGH | yes: keywords: cancer | neurologist | none | - | GAP2 batch 18 |
| med:peripheral-neuropathy-nhs | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | GAP2 batch 18 |
| med:peritonitis-nhs | gastrointestinal | HIGH | yes: keywords: 111, antibiotic | gastroenterologist | none | - | GAP2 batch 18 |
| med:pesticides-medlineplus | environmental-health | HIGH | yes: keywords: child | GP or relevant specialist | none | - | GAP2 batch 19 |
| med:phaeochromocytoma-nhs | endocrinology | HIGH | yes: keywords: cancer, tumour | GP or relevant specialist | none | - | GAP2 batch 19 |
| med:phenylketonuria-medlineplus | metabolic | HIGH | yes: keywords: babies, child | GP or relevant specialist | none | - | GAP2 batch 19 |
| med:phlebitis-nhs | heart-and-circulation | HIGH | yes: keywords: 111 | GP or relevant specialist | none | - | GAP2 batch 20 |
| med:phobias-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:physical-activity-who | preventive-screening | HIGH | yes: dose text | public health clinician | none | 1 | B-GAP 38-57 |
| med:piles-haemorrhoids-nhs | gastrointestinal | HIGH | yes: keywords: emergency | gastroenterologist | none | - | B-GAP 128 |
| med:pilonidal-sinus-nhs | dermatology | HIGH | yes: keywords: drug | dermatologist | none | - | GAP2 batch 20 |
| med:pink-eye-medlineplus | ophthalmology | HIGH | yes: keywords: antibiotic | GP or relevant specialist | none | - | GAP2 batch 20 |
| med:pinworms-medlineplus | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | GAP2 batch 20 |
| med:pituitary-tumours-medlineplus | oncology | HIGH | yes: folder; keywords: drug, tumour | oncologist | none | - | B-GAP 21-37 |
| med:pityriasis-rosea-nhs | dermatology | HIGH | yes: keywords: pregnan | dermatologist | none | - | GAP2 batch 21 |
| med:plague-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:plague-who | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | 1 | B-GAP 64 |
| med:platelet-disorders-medlineplus | haematology | HIGH | yes: keywords: medicine | haematologist | none | - | GAP2 batch 21 |
| med:pleurisy-nhs | lungs-and-breathing | HIGH | yes: keywords: 999, antibiotic | GP or relevant specialist | none | - | GAP2 batch 22 |
| med:pms-nhs | womens-health | HIGH | yes: keywords: medicine, supplement | gynaecologist or GP | none | - | GAP2 batch 22 |
| med:pneumocystis-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, child | infectious diseases physician or GP | none | - | GAP2 batch 22 |
| med:pneumonia | respiratory | HIGH | yes: keywords: 999, antibiotic, babies, child, contraindicat, medicine, pregnan | respiratory physician or GP | none | 1 | - |
| med:pneumonia-medlineplus | lungs-and-breathing | HIGH | yes: keywords: child, infant, newborn | GP or relevant specialist | none | - | GAP2 batch 22 |
| med:poison-ivy-oak-sumac | emergency-injury | HIGH | yes: folder; keywords: medicine, poison | emergency medicine physician | none | - | B-GAP 21-37 |
| med:polio-and-post-polio-syndrome-medlineplus | immunisation | HIGH | yes: folder; keywords: vaccin | public health or immunisation clinician (paediatric) | none | - | GAP2 batch 23 |
| med:poliomyelitis | immunisation | HIGH | yes: folder; keywords: vaccin | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:polycystic-ovary-syndrome | womens-health | HIGH | yes: dose text | gynaecologist or GP | none | 1 | - |
| med:polyendocrine-metabolic-ovarian-syndrome-nhs | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | - | GAP2 batch 15 |
| med:polyhydramnios-nhs | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: 111, baby, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | GAP2 batch 23 |
| med:polymyalgia-rheumatica-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 23 |
| med:polymyalgia-rheumatica-nhs | musculoskeletal | HIGH | yes: keywords: medicine; dose text | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 23 |
| med:pompholyx-nhs | dermatology | HIGH | yes: keywords: antibiotic, medicine | dermatologist | none | - | GAP2 batch 23 |
| med:porphyria-medlineplus | metabolic | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 23 |
| med:post-covid-19-condition-who | infectious-disease | HIGH | yes: keywords: medication | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:post-herpetic-neuralgia-nhs | neurological | HIGH | yes: keywords: dose, vaccin; dose text | neurologist | none | - | GAP2 batch 24 |
| med:postnatal-care | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:postpartum-care-medlineplus | womens-health | HIGH | yes: keywords: baby, breastfe | gynaecologist or GP | none | - | GAP2 batch 24 |
| med:postpartum-depression-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, child | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 21-37 |
| med:postural-tachycardia-syndrome-nhs | heart-and-circulation | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 24 |
| med:potassium-medlineplus | nutrition | HIGH | yes: keywords: medicine | dietitian or public health nutritionist | none | - | GAP2 batch 24 |
| med:prader-willi-syndrome-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: babies | clinical geneticist or paediatrician | none | - | GAP2 batch 24 |
| med:prader-willi-syndrome-nhs | congenital-genetic | HIGH | yes: folder; keywords: child | clinical geneticist or paediatrician | none | - | GAP2 batch 24 |
| med:pre-eclampsia | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, breastfe, contraindicat, drug, medicine, paediatric, pregnan; dose text | obstetrician or midwife (neonatal: neonatologist) | 2 conflicting | - | - |
| med:pre-eclampsia-who-fact-sheet | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: dose; dose text | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 1-20 |
| med:prediabetes-medlineplus | endocrine-metabolic | HIGH | yes: dose text | endocrinologist or GP | none | - | GAP2 batch 25 |
| med:pregnancy-and-medicines | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: medicine, pregnan; dose text | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:pregnancy-and-nutrition | nutrition | HIGH | yes: keywords: baby, pregnan, supplement | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:pregnancy-and-opioids | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, neonat; dose text | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:pregnancy-and-substance-use | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, child, drug, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:pregnancy-care-overview | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:pregnancy-overview | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: dose, medicine, pregnan; dose text | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:premature-babies | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, baby, neonat, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:premenstrual-syndrome-medlineplus | womens-health | HIGH | yes: keywords: herbal, medicine | gynaecologist or GP | none | - | GAP2 batch 25 |
| med:prenatal-care-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, baby, child, drug, medicine, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | GAP2 batch 25 |
| med:prenatal-testing-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | GAP2 batch 25 |
| med:prequalification-health-products-who | preventive-screening | HIGH | yes: keywords: medicine, vaccin | public health clinician | none | 1 | B-GAP 38-57 |
| med:prescription-drug-misuse | mental-health | HIGH | yes: keywords: drug, medicine; dose text | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:preterm-birth | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, drug, infant, paediatric, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | 1 | - |
| med:preterm-labour | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:primary-biliary-cholangitis-nhs | gastrointestinal | HIGH | yes: keywords: medicine | gastroenterologist | none | - | GAP2 batch 26 |
| med:primary-health-care-who | preventive-screening | HIGH | yes: dose text | public health clinician | none | 1 | B-GAP 38-57 |
| med:primary-ovarian-insufficiency-medlineplus | womens-health | HIGH | yes: keywords: cancer, pregnan; dose text | gynaecologist or GP | none | - | GAP2 batch 26 |
| med:progressive-supranuclear-palsy-medlineplus | neurological | HIGH | yes: keywords: drug | neurologist | none | - | GAP2 batch 26 |
| med:progressive-supranuclear-palsy-nhs | neurological | HIGH | yes: keywords: child | neurologist | none | - | GAP2 batch 26 |
| med:prostate-cancer | oncology | HIGH | yes: folder; keywords: cancer, contraindicat, pregnan | oncologist | none | - | - |
| med:prostate-cancer-screening | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | - |
| med:prostate-cancer-screening-medlineplus | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | B-GAP 21-37 |
| med:prostate-diseases-medlineplus | mens-health | HIGH | yes: keywords: antibiotic, cancer | urologist or GP | none | - | GAP2 batch 26 |
| med:prostatitis | mens-health | HIGH | yes: keywords: antibiotic | urologist or GP | none | - | - |
| med:psoriasis | dermatology | HIGH | yes: keywords: 999, contraindicat, medicine, pregnan | dermatologist | none | - | - |
| med:psoriatic-arthritis-medlineplus | rheumatology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 26 |
| med:psoriatic-arthritis-nhs | rheumatology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 26 |
| med:psychotic-disorders-medlineplus | mental-health | HIGH | yes: keywords: drug | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:ptsd | mental-health | HIGH | yes: dose text | psychiatrist or mental-health clinician | none | 1 | - |
| med:puberty-medlineplus | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | GAP2 batch 27 |
| med:pubic-lice-medlineplus | sexual-health | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | GAP2 batch 27 |
| med:pulmonary-embolism-medlineplus-nhs | cardiovascular | HIGH | yes: keywords: 999, child | cardiologist or GP | none | - | B-GAP 38-57 |
| med:pulmonary-hypertension-medlineplus | heart-and-circulation | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | GAP2 batch 27 |
| med:pulmonary-hypertension-nhs | heart-and-circulation | HIGH | yes: keywords: 999, medicine | GP or relevant specialist | none | - | GAP2 batch 27 |
| med:pulmonary-rehabilitation-medlineplus | lungs-and-breathing | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 27 |
| med:pyoderma-gangrenosum-nhs | dermatology | HIGH | yes: keywords: medicine | dermatologist | none | - | GAP2 batch 28 |
| med:q-fever-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, pregnan, vaccin | infectious diseases physician or GP | none | - | GAP2 batch 28 |
| med:quitting-smoking-medlineplus | substance-use | HIGH | yes: keywords: cancer, drug, medicine, pregnan | GP or relevant specialist | none | - | GAP2 batch 28 |
| med:rabies | infectious-disease | HIGH | yes: keywords: child, vaccin; dose text | infectious diseases physician or GP | none | 1 | - |
| med:rabies-medlineplus | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | GAP2 batch 28 |
| med:radiation-emergencies | environmental-occupational | HIGH | yes: keywords: dose, emergency; dose text | occupational physician or public health clinician | none | 1 | B-GAP 1-20 |
| med:radiation-exposure-medlineplus | environmental-health | HIGH | yes: keywords: cancer, dose, emergency, infant; dose text | GP or relevant specialist | none | - | GAP2 batch 28 |
| med:radiation-therapy-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, dose; dose text | oncologist | none | - | GAP2 batch 29 |
| med:radon-medlineplus | environmental-occupational | HIGH | yes: keywords: cancer | occupational physician or public health clinician | none | - | B-GAP 38-57 |
| med:radon-who | environmental-occupational | HIGH | yes: keywords: cancer; dose text | occupational physician or public health clinician | none | 1 | B-GAP 64 |
| med:rashes-medlineplus | dermatology | HIGH | yes: keywords: poison | dermatologist | none | - | GAP2 batch 29 |
| med:raynaud-phenomenon-medlineplus | heart-and-circulation | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 29 |
| med:raynauds-nhs | heart-and-circulation | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 29 |
| med:reactive-arthritis-nhs | musculoskeletal | HIGH | yes: keywords: poison | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 29 |
| med:rectal-disorders-medlineplus | gastrointestinal | HIGH | yes: keywords: cancer | gastroenterologist | none | - | GAP2 batch 30 |
| med:reflux-in-babies | adolescent-paediatric | HIGH | yes: folder; keywords: babies, baby, medicine; dose text | paediatrician | none | - | B-GAP 1-20 |
| med:reflux-in-children | gastrointestinal | HIGH | yes: keywords: child, medicine | gastroenterologist | none | - | B-GAP 1-20 |
| med:reflux-in-infants | gastrointestinal | HIGH | yes: keywords: babies, baby, medicine | gastroenterologist | none | - | B-GAP 1-20 |
| med:refractive-errors-medlineplus | ophthalmology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | GAP2 batch 30 |
| med:refugee-migrant-health-who | preventive-screening | HIGH | yes: keywords: child | public health clinician | none | 1 | B-GAP 38-57 |
| med:refugee-migrant-mental-health-who | mental-health | HIGH | yes: dose text | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:rehabilitation-who | rehabilitation | HIGH | yes: keywords: child; dose text | rehabilitation physician or physiotherapist | none | 1 | B-GAP 65 |
| med:reproductive-hazards-medlineplus | environmental-occupational | HIGH | yes: keywords: cancer, child, drug, pregnan | occupational physician or public health clinician | none | - | GAP2 batch 30 |
| med:respiratory-failure-medlineplus | lungs-and-breathing | HIGH | yes: keywords: drug, emergency, medicine | GP or relevant specialist | none | - | GAP2 batch 30 |
| med:respiratory-syncytial-virus-infections-medlineplus | infectious-disease | HIGH | yes: keywords: child, infant, medicine, vaccin | infectious diseases physician or GP | none | - | GAP2 batch 30 |
| med:respiratory-tract-infections-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, dose; dose text | infectious diseases physician or GP | none | - | GAP2 batch 31 |
| med:restless-legs-medlineplus | neurological | HIGH | yes: keywords: medicine, pregnan | neurologist | none | - | GAP2 batch 31 |
| med:restless-legs-syndrome-nhs | neurological | HIGH | yes: keywords: medicine, supplement | neurologist | none | - | GAP2 batch 31 |
| med:restricted-growth-nhs | congenital-genetic | HIGH | yes: folder; keywords: child, medicine | clinical geneticist or paediatrician | none | - | - |
| med:retinal-disorders-medlineplus | ophthalmology | HIGH | yes: keywords: cancer, medicine | GP or relevant specialist | none | - | GAP2 batch 31 |
| med:retinal-ocular-migraine-nhs | ophthalmology | HIGH | yes: keywords: 999 | GP or relevant specialist | none | - | B-GAP batch 164 |
| med:retinoblastoma | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 1-20 |
| med:rett-syndrome-nhs | congenital-genetic | HIGH | yes: folder; keywords: child, medicine; dose text | clinical geneticist or paediatrician | none | - | GAP2 batch 31 |
| med:reyes-syndrome-nhs | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | GAP2 batch 32 |
| med:rh-incompatibility-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | GAP2 batch 32 |
| med:rheumatic-fever-nhs | cardiovascular | HIGH | yes: keywords: antibiotic, child | cardiologist or GP | none | - | GAP2 batch 32 |
| med:rheumatic-heart-disease-who | cardiovascular | HIGH | yes: keywords: child, pregnan | cardiologist or GP | none | 1 | B-GAP 38-57 |
| med:rheumatoid-arthritis | musculoskeletal | HIGH | yes: keywords: breastfe, contraindicat, medicine, pregnan | rheumatologist or orthopaedic clinician | none | 1 | - |
| med:rickets-medlineplus | musculoskeletal | HIGH | yes: keywords: child | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 32 |
| med:rift-valley-fever-who | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:ringworm-nhs | dermatology | HIGH | yes: keywords: child, medicine | dermatologist | none | - | GAP2 batch 32 |
| med:ringworm-who | dermatology | HIGH | yes: keywords: child, drug, medication; dose text | dermatologist | none | 1 | B-GAP 65 |
| med:road-traffic-injuries | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | 1 | - |
| med:roseola-nhs | infectious-disease | HIGH | yes: keywords: 999, baby, child | infectious diseases physician or GP | none | - | GAP2 batch 33 |
| med:rotavirus-infections-medlineplus | infectious-disease | HIGH | yes: keywords: child, vaccin | infectious diseases physician or GP | none | - | GAP2 batch 33 |
| med:rsv-nhs | infectious-disease | HIGH | yes: keywords: babies, child, vaccin | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:rsv-who | infectious-disease | HIGH | yes: keywords: child, infant, paediatric, vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 65 |
| med:rubella-medlineplus-who | infectious-disease | HIGH | yes: keywords: pregnan, vaccin | infectious diseases physician or GP | none | 1 | B-GAP 65 |
| med:rubella-nhs | infectious-disease | HIGH | yes: keywords: pregnan | infectious diseases physician or GP | none | - | - |
| med:safe-opioid-use | palliative-care | HIGH | yes: folder; keywords: dose, drug, medicine, overdos; dose text | palliative care physician | none | - | B-GAP 1-20 |
| med:salivary-gland-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, tumour | oncologist | none | - | B-GAP 21-37 |
| med:salivary-gland-disorders-medlineplus | ear-nose-throat | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | GAP2 batch 33 |
| med:salmonella-infections-medlineplus | infectious-disease | HIGH | yes: keywords: infant | infectious diseases physician or GP | none | - | GAP2 batch 34 |
| med:salmonella-who | gastrointestinal | HIGH | yes: keywords: child | gastroenterologist | none | 1 | B-GAP 65 |
| med:sand-dust-storms-who | environmental-occupational | HIGH | yes: dose text | occupational physician or public health clinician | none | 1 | B-GAP 65 |
| med:sanitation-who | environmental-occupational | HIGH | yes: dose text | occupational physician or public health clinician | none | 1 | B-GAP 65 |
| med:sarcoidosis-nhs | lungs-and-breathing | HIGH | yes: keywords: dose, medicine, supplement; dose text | GP or relevant specialist | none | - | GAP2 batch 34 |
| med:scarlet-fever-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, child, dose; dose text | infectious diseases physician or GP | none | - | GAP2 batch 34 |
| med:scars-nhs | dermatology | HIGH | yes: keywords: 111 | dermatologist | none | - | GAP2 batch 34 |
| med:schistosomiasis-who | infectious-disease | HIGH | yes: keywords: child, drug | infectious diseases physician or GP | none | 1 | B-GAP 66 |
| med:sciatica-medlineplus | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | GAP2 batch 35 |
| med:scleroderma-medlineplus | rheumatology | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | GAP2 batch 35 |
| med:scleroderma-nhs | rheumatology | HIGH | yes: keywords: child, pregnan | GP or relevant specialist | none | - | GAP2 batch 35 |
| med:scoliosis-medlineplus | musculoskeletal | HIGH | yes: keywords: child | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 35 |
| med:scoliosis-nhs | musculoskeletal | HIGH | yes: keywords: babies, baby, child | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 35 |
| med:scurvy-nhs | nutrition | HIGH | yes: keywords: supplement | dietitian or public health nutritionist | none | - | GAP2 batch 35 |
| med:sea-creature-stings | emergency-injury | HIGH | yes: folder; keywords: 999 | emergency medicine physician | none | - | B-GAP 21-37 |
| med:sealant-versus-fluoride-varnish | dental-oral-health | HIGH | yes: keywords: child | dentist | none | - | - |
| med:seasonal-affective-disorder-medlineplus | mental-health | HIGH | yes: keywords: medicine | psychiatrist or mental-health clinician | none | - | GAP2 batch 35 |
| med:secondhand-smoke-medlineplus | environmental-health | HIGH | yes: keywords: child | GP or relevant specialist | none | - | GAP2 batch 35 |
| med:seizures | neurological | HIGH | yes: keywords: emergency, medicine; dose text | neurologist | none | - | B-GAP 1-20 |
| med:self-care-who | preventive-screening | HIGH | yes: keywords: drug | public health clinician | none | 1 | B-GAP 66 |
| med:self-harm-medlineplus | mental-health | HIGH | yes: keywords: self-harm, suicid | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sepsis | infectious-disease | HIGH | yes: keywords: 999, antibiotic, child; dose text | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:septic-arthritis-nhs | musculoskeletal | HIGH | yes: keywords: antibiotic | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 36 |
| med:sexual-assault-medlineplus | sexual-health | HIGH | yes: keywords: 911, child, drug | GP or relevant specialist | none | - | GAP2 batch 36 |
| med:sexual-problems-in-men-medlineplus | sexual-health | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 36 |
| med:sexual-problems-in-women-medlineplus | sexual-health | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | GAP2 batch 36 |
| med:shin-splints-nhs | musculoskeletal | HIGH | yes: keywords: 111 | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 36 |
| med:shingles-medlineplus | infectious-disease | HIGH | yes: keywords: medicine, vaccin | infectious diseases physician or GP | none | - | GAP2 batch 37 |
| med:shingles-nhs | infectious-disease | HIGH | yes: keywords: 111, medicine, pregnan, vaccin | infectious diseases physician or GP | none | - | GAP2 batch 37 |
| med:shingles-who | infectious-disease | HIGH | yes: keywords: medication, vaccin | infectious diseases physician or GP | none | 1 | B-GAP 66 |
| med:shock | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:short-sightedness-nhs | ophthalmology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | B-GAP batch 182 |
| med:shoulder-injuries-and-disorders-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 37 |
| med:sickle-cell-disease | haematology | HIGH | yes: dose text | haematologist | none | - | - |
| med:sickle-cell-disease-medlineplus-nhs-who | haematology | HIGH | yes: keywords: newborn, vaccin | haematologist | none | 1 | B-GAP 66 |
| med:silicosis-nhs | lungs-and-breathing | HIGH | yes: keywords: antibiotic, medicine | GP or relevant specialist | none | - | GAP2 batch 37 |
| med:sinusitis-acute | ophthalmology-ent | HIGH | yes: keywords: antibiotic, dose; dose text | ophthalmologist or ENT surgeon | none | - | - |
| med:sinusitis-medlineplus | ear-nose-throat | HIGH | yes: keywords: antibiotic | GP or relevant specialist | none | - | GAP2 batch 37 |
| med:sinusitis-nhs | ear-nose-throat | HIGH | yes: keywords: 111, child, medicine | GP or relevant specialist | none | - | GAP2 batch 38 |
| med:sjogrens-disease-medlineplus | rheumatology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 38 |
| med:sjogrens-syndrome-nhs | rheumatology | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | GAP2 batch 38 |
| med:skin-abscess-nhs | dermatology | HIGH | yes: keywords: antibiotic | dermatologist | none | - | GAP2 batch 38 |
| med:skin-aging-medlineplus | dermatology | HIGH | yes: keywords: drug | dermatologist | none | - | GAP2 batch 38 |
| med:skin-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:skin-infections-medlineplus | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | GAP2 batch 39 |
| med:skin-pigmentation-disorders-medlineplus | dermatology | HIGH | yes: keywords: pregnan | dermatologist | none | - | GAP2 batch 39 |
| med:slapped-cheek-syndrome-nhs | infectious-disease | HIGH | yes: keywords: 111, child | infectious diseases physician or GP | none | - | GAP2 batch 39 |
| med:sleep-apnea-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sleep-paralysis-nhs | mental-health | HIGH | yes: keywords: medicine; dose text | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sleepwalking-nhs | neurological | HIGH | yes: keywords: child, medicine | neurologist | none | - | GAP2 batch 39 |
| med:smallpox-medlineplus | infectious-disease | HIGH | yes: keywords: medicine, vaccin | infectious diseases physician or GP | none | - | GAP2 batch 40 |
| med:smoking-and-youth-medlineplus | substance-use | HIGH | yes: keywords: drug | GP or relevant specialist | none | - | GAP2 batch 40 |
| med:smoking-medlineplus | substance-use | HIGH | yes: keywords: baby, cancer, child, drug, pregnan | GP or relevant specialist | none | - | GAP2 batch 40 |
| med:snake-bites | emergency-injury | HIGH | yes: folder; keywords: 999, medicine | emergency medicine physician | none | - | B-GAP 21-37 |
| med:snakebite-envenoming | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | 1 | - |
| med:social-determinants-health-who | preventive-screening | HIGH | yes: keywords: child | public health clinician | none | 1 | B-GAP 66 |
| med:sodium-reduction-who | nutrition | HIGH | yes: dose text | dietitian or public health nutritionist | none | 1 | B-GAP 67 |
| med:soft-tissue-sarcoma-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, tumour | oncologist | none | - | B-GAP 21-37 |
| med:soil-transmitted-helminth-who | infectious-disease | HIGH | yes: keywords: child, medicine; dose text | infectious diseases physician or GP | none | 1 | B-GAP 67 |
| med:sore-throat-acute | ophthalmology-ent | HIGH | yes: keywords: antibiotic | ophthalmologist or ENT surgeon | none | - | - |
| med:sore-throat-medlineplus | ear-nose-throat | HIGH | yes: keywords: child | GP or relevant specialist | none | - | GAP2 batch 41 |
| med:speech-and-language-problems-children | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | B-GAP 1-20 |
| med:spider-bites | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 21-37 |
| med:spina-bifida-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: baby, pregnan | clinical geneticist or paediatrician | none | - | GAP2 batch 41 |
| med:spina-bifida-nhs | congenital-genetic | HIGH | yes: folder; keywords: babies, baby, child, pregnan | clinical geneticist or paediatrician | none | - | GAP2 batch 41 |
| med:spinal-cord-injury | rehabilitation | HIGH | yes: keywords: medicine | rehabilitation physician or physiotherapist | none | - | - |
| med:spinal-muscular-atrophy-medlineplus | neurological | HIGH | yes: keywords: babies, child, newborn | neurologist | none | - | GAP2 batch 42 |
| med:spinal-muscular-atrophy-nhs | neurological | HIGH | yes: keywords: child, medicine, pregnan | neurologist | none | - | GAP2 batch 42 |
| med:spinal-stenosis-medlineplus | musculoskeletal | HIGH | yes: keywords: medication | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 42 |
| med:sporotrichosis-who | infectious-disease | HIGH | yes: keywords: drug | infectious diseases physician or GP | none | 1 | B-GAP 67 |
| med:sprains-and-strains-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 43 |
| med:squint-nhs | ophthalmology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | GAP2 batch 43 |
| med:st-johns-wort | traditional | HIGH | yes: folder; keywords: interaction, medicine, paediatric, pregnan | clinical pharmacist or pharmacologist (herbal/supplement safety) | 1 conflicting | - | - |
| med:stammering-nhs | neurological | HIGH | yes: keywords: child, drug | neurologist | none | - | GAP2 batch 43 |
| med:staphylococcal-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, poison | infectious diseases physician or GP | none | - | GAP2 batch 44 |
| med:staphylococcal-infections-nhs | infectious-disease | HIGH | yes: keywords: 111, antibiotic | infectious diseases physician or GP | none | - | GAP2 batch 44 |
| med:statins | cardiovascular | HIGH | yes: keywords: dose, medicine; dose text | cardiologist or GP | none | - | B-GAP 1-20 |
| med:steatotic-liver-disease-medlineplus | gastrointestinal | HIGH | yes: keywords: cancer, medicine, supplement, vaccin | gastroenterologist | none | - | GAP2 batch 44 |
| med:stem-cells-medlineplus | genetics | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | GAP2 batch 44 |
| med:steroids | immunology-allergy | HIGH | yes: keywords: dose; dose text | immunologist or allergist | none | - | B-GAP 1-20 |
| med:stevens-johnson-syndrome-nhs | dermatology | HIGH | yes: keywords: 999, emergency, medicine | dermatologist | none | - | GAP2 batch 44 |
| med:stillbirth-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, baby, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | GAP2 batch 44 |
| med:stillbirth-nhs | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | GAP2 batch 44 |
| med:stomach-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:stomach-ulcer-nhs | gastrointestinal | HIGH | yes: keywords: antibiotic, medicine | gastroenterologist | none | - | GAP2 batch 17 |
| med:strep-a-nhs | infectious-disease | HIGH | yes: keywords: 111, antibiotic, child | infectious diseases physician or GP | none | - | GAP2 batch 45 |
| med:streptococcal-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, child, newborn, pregnan | infectious diseases physician or GP | none | - | GAP2 batch 45 |
| med:stroke-and-tia | cardiovascular | HIGH | yes: keywords: 999, contraindicat, emergency; dose text | cardiologist or GP | none | 1 | - |
| med:stroke-medlineplus | cardiovascular | HIGH | yes: keywords: 911; dose text | cardiologist or GP | none | - | B-GAP 38-57 |
| med:strong-opioids-palliative | palliative-care | HIGH | yes: folder; keywords: dose; dose text | palliative care physician | none | - | - |
| med:stuttering-medlineplus | neurological | HIGH | yes: keywords: child, medicine; dose text | neurologist | none | - | GAP2 batch 45 |
| med:subarachnoid-haemorrhage | neurological | HIGH | yes: keywords: emergency | neurologist | none | - | B-GAP 1-20 |
| med:subdural-haematoma-nhs | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | GAP2 batch 46 |
| med:substandard-falsified-medical-products-who | pharmacology-toxicology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | 1 | B-GAP 67 |
| med:sudden-infant-death-syndrome | adolescent-paediatric | HIGH | yes: folder; keywords: babies, baby, child | paediatrician | none | - | B-GAP 1-20 |
| med:sugars-dental-caries-who | dental-oral-health | HIGH | yes: keywords: child; dose text | dentist | none | 1 | B-GAP 67 |
| med:suicide-medlineplus | mental-health | HIGH | yes: keywords: suicid | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:suicide-prevention-overview | mental-health | HIGH | yes: keywords: self-harm, suicid | psychiatrist or mental-health clinician | none | 1 | - |
| med:sun-exposure-medlineplus | dermatology | HIGH | yes: keywords: cancer; dose text | dermatologist | none | - | GAP2 batch 46 |
| med:sunburn-nhs | dermatology | HIGH | yes: keywords: 111, cancer | dermatologist | none | - | GAP2 batch 46 |
| med:suspected-sepsis | emergency-poisoning | HIGH | yes: folder; keywords: antibiotic; dose text | medical toxicologist or emergency physician | none | - | - |
| med:syphilis-medlineplus-nhs-who | infectious-disease | HIGH | yes: keywords: antibiotic, baby, pregnan; dose text | infectious diseases physician or GP | none | 1 | B-GAP 67 |
| med:syringomyelia-medlineplus | neurological | HIGH | yes: keywords: tumor | neurologist | none | - | GAP2 batch 47 |
| med:taeniasis-cysticercosis-who | infectious-disease | HIGH | yes: dose text | infectious diseases physician or GP | none | 1 | B-GAP 68 |
| med:talking-with-your-doctor-medlineplus | health-systems | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 47 |
| med:tanning-medlineplus | dermatology | HIGH | yes: keywords: cancer | dermatologist | none | - | GAP2 batch 48 |
| med:tay-sachs-disease-medlineplus | genetics | HIGH | yes: keywords: child, infant, medicine; dose text | GP or relevant specialist | none | - | GAP2 batch 48 |
| med:teen-depression-medlineplus | mental-health | HIGH | yes: keywords: child, suicid | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:teen-development-medlineplus | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | GAP2 batch 48 |
| med:teen-health-medlineplus | adolescent-paediatric | HIGH | yes: folder; keywords: cancer | paediatrician | none | - | GAP2 batch 48 |
| med:teen-sexual-health-medlineplus | sexual-health | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | GAP2 batch 49 |
| med:teenage-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: baby, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:telehealth-medlineplus | health-systems | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 49 |
| med:temporal-arteritis-nhs | rheumatology | HIGH | yes: keywords: 111, dose, medicine; dose text | GP or relevant specialist | none | - | - |
| med:temporomandibular-disorders-medlineplus | dental-oral-health | HIGH | yes: keywords: drug, medicine | dentist | none | - | GAP2 batch 49 |
| med:tendinitis-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 49 |
| med:testicular-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, dose; dose text | oncologist | none | - | B-GAP 21-37 |
| med:tetanus | immunisation | HIGH | yes: folder; keywords: vaccin | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:tetanus-diphtheria-pertussis-vaccines | immunisation | HIGH | yes: folder; keywords: dose, vaccin; dose text | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:thalassaemia | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | - | - |
| med:thoracic-outlet-syndrome-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 50 |
| med:thoracic-outlet-syndrome-nhs | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 50 |
| med:threadworms-nhs | infectious-disease | HIGH | yes: keywords: child, medicine | infectious diseases physician or GP | none | - | GAP2 batch 50 |
| med:throat-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:thrombophilia-nhs | heart-and-circulation | HIGH | yes: keywords: medicine, pregnan | GP or relevant specialist | none | - | GAP2 batch 51 |
| med:thrush-in-men-and-women-nhs | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | GAP2 batch 51 |
| med:thymus-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, child | oncologist | none | - | B-GAP 21-37 |
| med:thyroid-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:thyroid-tests-medlineplus | endocrinology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 51 |
| med:tick-bites | emergency-injury | HIGH | yes: folder; keywords: child | emergency medicine physician | none | - | B-GAP 21-37 |
| med:tick-borne-encephalitis-nhs | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | GAP2 batch 51 |
| med:tics-nhs | neurological | HIGH | yes: keywords: child | neurologist | none | - | GAP2 batch 52 |
| med:tight-foreskin-phimosis-nhs | mens-health | HIGH | yes: keywords: babies, emergency | urologist or GP | none | - | - |
| med:tobacco-use | mental-health | HIGH | yes: keywords: pregnan | psychiatrist or mental-health clinician | none | 1 | - |
| med:toddler-development | adolescent-paediatric | HIGH | yes: folder; keywords: child | paediatrician | none | - | B-GAP 1-20 |
| med:toddler-health | adolescent-paediatric | HIGH | yes: folder; keywords: child, vaccin | paediatrician | none | - | B-GAP 1-20 |
| med:toe-injuries-and-disorders-medlineplus | musculoskeletal | HIGH | yes: keywords: medicine | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 52 |
| med:tongue-tie-nhs | dental-oral-health | HIGH | yes: keywords: babies | dentist | none | - | GAP2 batch 52 |
| med:tonsillitis-medlineplus | ear-nose-throat | HIGH | yes: keywords: child, medicine | GP or relevant specialist | none | - | GAP2 batch 53 |
| med:tonsillitis-nhs | ear-nose-throat | HIGH | yes: keywords: 999, child, emergency | GP or relevant specialist | none | - | GAP2 batch 28 |
| med:tooth-decay-medlineplus | dental-oral-health | HIGH | yes: keywords: babies | dentist | none | - | GAP2 batch 53 |
| med:tooth-decay-nhs | dental-oral-health | HIGH | yes: keywords: child | dentist | none | - | GAP2 batch 53 |
| med:top-10-causes-of-death-who | epidemiology | HIGH | yes: dose text | GP or relevant specialist | none | 1 | B-GAP 68 |
| med:tornadoes-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | GAP2 batch 53 |
| med:tourette-syndrome-medlineplus | neurological | HIGH | yes: keywords: child | neurologist | none | - | GAP2 batch 53 |
| med:tourette-syndrome-nhs | neurological | HIGH | yes: keywords: child, medicine | neurologist | none | - | GAP2 batch 53 |
| med:toxic-shock-syndrome | infectious-disease | HIGH | yes: keywords: 999, antibiotic | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:toxocariasis-nhs | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | GAP2 batch 53 |
| med:toxoplasmosis-nhs | infectious-disease | HIGH | yes: keywords: baby, medicine, pregnan | infectious diseases physician or GP | none | - | GAP2 batch 54 |
| med:traditional-medicine-who-overview | traditional | HIGH | yes: folder; keywords: medicine | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | 1 | - |
| med:trans-fat-who | nutrition | HIGH | yes: dose text | dietitian or public health nutritionist | none | 1 | B-GAP 68 |
| med:traumatic-brain-injury-medlineplus | injury-and-poisoning | HIGH | yes: keywords: child | GP or relevant specialist | none | - | GAP2 batch 54 |
| med:travelers-health-medlineplus | travel-medicine | HIGH | yes: keywords: vaccin | GP or relevant specialist | none | - | GAP2 batch 54 |
| med:tremor-medlineplus | neurological | HIGH | yes: keywords: medicine | neurologist | none | - | GAP2 batch 54 |
| med:trichomoniasis-medlineplus-nhs-who | infectious-disease | HIGH | yes: keywords: drug, pregnan | infectious diseases physician or GP | none | 1 | B-GAP 68 |
| med:trigeminal-neuralgia-medlineplus | neurological | HIGH | yes: keywords: medicine, tumor | neurologist | none | - | GAP2 batch 54 |
| med:trigeminal-neuralgia-nhs | neurological | HIGH | yes: keywords: dose, medicine, tumour; dose text | neurologist | none | - | GAP2 batch 54 |
| med:triglycerides-medlineplus | metabolic | HIGH | yes: dose text | GP or relevant specialist | none | - | GAP2 batch 55 |
| med:trypanosomiasis-human-african-who | infectious-disease | HIGH | yes: keywords: drug; dose text | infectious diseases physician or GP | none | 1 | B-GAP 68 |
| med:tsunamis-medlineplus | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | GAP2 batch 55 |
| med:tuberculosis | infectious-disease | HIGH | yes: keywords: 999, antibiotic, child, contraindicat, drug, medicine, pregnan, vaccin | infectious diseases physician or GP | none | 1 | - |
| med:tuberculosis-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | GAP2 batch 55 |
| med:tuberous-sclerosis-medlineplus | congenital-genetic | HIGH | yes: folder; keywords: medicine, tumor | clinical geneticist or paediatrician | none | - | GAP2 batch 55 |
| med:tumours-and-pregnancy | oncology | HIGH | yes: folder; keywords: cancer, pregnan, tumour | oncologist | none | - | B-GAP 1-20 |
| med:turner-syndrome-nhs | genetics | HIGH | yes: keywords: babies, child, pregnan | GP or relevant specialist | none | - | GAP2 batch 56 |
| med:twins-triplets-multiple-births-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder; keywords: babies, pregnan | obstetrician or midwife (neonatal: neonatologist) | none | - | GAP2 batch 56 |
| med:typhoid | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | - |
| med:typhoid-fever-nhs | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | GAP2 batch 56 |
| med:typhus-nhs | infectious-disease | HIGH | yes: keywords: antibiotic, vaccin | infectious diseases physician or GP | none | - | GAP2 batch 56 |
| med:ulcerative-colitis-medlineplus | gastroenterology | HIGH | yes: keywords: child, drug | GP or relevant specialist | none | - | GAP2 batch 56 |
| med:umbilical-hernia-nhs | gastrointestinal | HIGH | yes: keywords: babies, child | gastroenterologist | none | - | B-GAP batch 132 |
| med:uncommon-infant-and-newborn-problems | adolescent-paediatric | HIGH | yes: folder; keywords: baby | paediatrician | none | - | B-GAP 1-20 |
| med:underage-drinking-medlineplus | substance-use | HIGH | yes: keywords: child | GP or relevant specialist | none | - | GAP2 batch 56 |
| med:understanding-medical-research-medlineplus | epidemiology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 57 |
| med:undescended-testicles-nhs | mens-health | HIGH | yes: keywords: baby, child, newborn | urologist or GP | none | - | GAP2 batch 57 |
| med:urban-health-who | health-systems | HIGH | yes: dose text | GP or relevant specialist | none | 1 | B-GAP 68 |
| med:ureteral-disorders-medlineplus | kidneys-and-urinary | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 57 |
| med:urethral-disorders-medlineplus | kidneys-and-urinary | HIGH | yes: keywords: cancer, medicine | GP or relevant specialist | none | - | GAP2 batch 57 |
| med:urethritis-nhs | sexual-health | HIGH | yes: keywords: antibiotic | GP or relevant specialist | none | - | GAP2 batch 57 |
| med:urinalysis-medlineplus | kidneys-and-urinary | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | GAP2 batch 57 |
| med:urinary-incontinence-medlineplus | kidneys-and-urinary | HIGH | yes: keywords: child, medicine, pregnan | GP or relevant specialist | none | - | GAP2 batch 58 |
| med:urinary-tract-infection | renal-urological | HIGH | yes: keywords: 111, antibiotic, child, contraindicat, pregnan; dose text | nephrologist or urologist | none | - | - |
| med:uterine-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:uterine-diseases-medlineplus | womens-health | HIGH | yes: keywords: cancer, medicine, pregnan | gynaecologist or GP | none | - | GAP2 batch 58 |
| med:uterine-fibroids-medlineplus | womens-health | HIGH | yes: keywords: cancer, pregnan, tumor | gynaecologist or GP | none | - | GAP2 batch 58 |
| med:uveitis-nhs | ophthalmology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 58 |
| med:vaccine-preventable-diseases-overview | immunisation | HIGH | yes: folder; keywords: child, dose, vaccin; dose text | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:vaccine-safety | immunisation | HIGH | yes: folder; keywords: vaccin | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:vaccines-overview | immunisation | HIGH | yes: folder; keywords: vaccin | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:vaginal-bleeding | womens-health | HIGH | yes: keywords: medicine, pregnan | gynaecologist or GP | none | - | B-GAP 1-20 |
| med:vaginal-cancer-medlineplus-nhs | oncology | HIGH | yes: folder; keywords: cancer, vaccin | oncologist | none | - | B-GAP 21-37 |
| med:vaginal-diseases-medlineplus | womens-health | HIGH | yes: keywords: cancer | gynaecologist or GP | none | - | GAP2 batch 59 |
| med:vaginitis-medlineplus | womens-health | HIGH | yes: keywords: antibiotic, pregnan | gynaecologist or GP | none | - | GAP2 batch 59 |
| med:vaginitis-nhs | sexual-health | HIGH | yes: keywords: breastfe | GP or relevant specialist | none | - | GAP2 batch 59 |
| med:valley-fever-medlineplus | infectious-disease | HIGH | yes: keywords: drug, pregnan | infectious diseases physician or GP | none | - | GAP2 batch 59 |
| med:varicose-veins-medlineplus | heart-and-circulation | HIGH | yes: keywords: pregnan | GP or relevant specialist | none | - | GAP2 batch 59 |
| med:vascular-diseases-medlineplus | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | GAP2 batch 60 |
| med:vasculitis-medlineplus | heart-and-circulation | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 60 |
| med:vasculitis-nhs | heart-and-circulation | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 60 |
| med:vasectomy-medlineplus | mens-health | HIGH | yes: keywords: pregnan | urologist or GP | none | - | GAP2 batch 60 |
| med:vector-borne-diseases-who | infectious-disease | HIGH | yes: keywords: child; dose text | infectious diseases physician or GP | none | 1 | B-GAP 69 |
| med:veterans-and-military-health-medlineplus | environmental-occupational | HIGH | yes: keywords: drug, suicid | occupational physician or public health clinician | none | - | GAP2 batch 61 |
| med:violence-against-children | harmful-practices | HIGH | yes: folder; keywords: child, infant | safeguarding or FGM specialist clinician | none | 2 | B-GAP 1-20 |
| med:violence-against-women-who | violence-and-injury | HIGH | yes: dose text | GP or relevant specialist | none | 1 | B-GAP 69 |
| med:viral-infections-medlineplus | infectious-disease | HIGH | yes: keywords: medicine, pregnan, vaccin | infectious diseases physician or GP | none | - | GAP2 batch 61 |
| med:vision-impairment-and-blindness-medlineplus | ophthalmology | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 61 |
| med:vision-loss-nhs | ophthalmology | HIGH | yes: keywords: child | GP or relevant specialist | none | - | GAP2 batch 62 |
| med:vital-signs-medlineplus | preventive-screening | HIGH | yes: keywords: emergency, medicine | public health clinician | none | - | GAP2 batch 62 |
| med:vitamin-a-medlineplus | nutrition | HIGH | yes: keywords: child, supplement | dietitian or public health nutritionist | none | - | GAP2 batch 62 |
| med:vitamin-c-medlineplus | nutrition | HIGH | yes: keywords: pregnan | dietitian or public health nutritionist | none | - | GAP2 batch 62 |
| med:vitamin-d-deficiency-medlineplus | nutrition | HIGH | yes: keywords: babies, breastfe, cancer, child, pregnan; dose text | dietitian or public health nutritionist | none | - | GAP2 batch 62 |
| med:vitamin-d-medlineplus | nutrition | HIGH | yes: keywords: cancer, supplement | dietitian or public health nutritionist | none | - | GAP2 batch 62 |
| med:vitamin-e-medlineplus | nutrition | HIGH | yes: keywords: supplement | dietitian or public health nutritionist | none | - | GAP2 batch 63 |
| med:vitamin-k-medlineplus | nutrition | HIGH | yes: keywords: newborn | dietitian or public health nutritionist | none | - | GAP2 batch 63 |
| med:vitamins-medlineplus | nutrition | HIGH | yes: keywords: dose, supplement; dose text | dietitian or public health nutritionist | none | - | GAP2 batch 63 |
| med:vitiligo-medlineplus | dermatology | HIGH | yes: keywords: medicine | dermatologist | none | - | GAP2 batch 63 |
| med:vldl-cholesterol-medlineplus | heart-and-circulation | HIGH | yes: keywords: medicine; dose text | GP or relevant specialist | none | - | GAP2 batch 63 |
| med:voice-disorders-medlineplus | ear-nose-throat | HIGH | yes: keywords: cancer | GP or relevant specialist | none | - | GAP2 batch 63 |
| med:volcanoes-medlineplus | emergency-injury | HIGH | yes: folder; keywords: infant, poison | emergency medicine physician | none | - | GAP2 batch 64 |
| med:von-hippel-lindau-syndrome-medlineplus | genetics | HIGH | yes: keywords: tumor | GP or relevant specialist | none | - | GAP2 batch 64 |
| med:von-willebrand-disease-nhs | haematology | HIGH | yes: keywords: cancer, child | haematologist | none | - | GAP2 batch 64 |
| med:vulvar-cancer-medlineplus | oncology | HIGH | yes: folder; keywords: cancer, drug | oncologist | none | - | B-GAP 21-37 |
| med:vulvar-disorders-medlineplus | womens-health | HIGH | yes: keywords: cancer | gynaecologist or GP | none | - | GAP2 batch 64 |
| med:warts-medlineplus | dermatology | HIGH | yes: keywords: child | dermatologist | none | - | GAP2 batch 64 |
| med:water-pollution-medlineplus | environmental-health | HIGH | yes: keywords: medicine | GP or relevant specialist | none | - | GAP2 batch 65 |
| med:water-safety-recreational-medlineplus | emergency-injury | HIGH | yes: folder; keywords: child | emergency medicine physician | none | - | GAP2 batch 65 |
| med:weight-control-medlineplus | nutrition | HIGH | yes: keywords: cancer, medicine | dietitian or public health nutritionist | none | - | GAP2 batch 65 |
| med:west-nile-virus-medlineplus-who | infectious-disease | HIGH | yes: keywords: pregnan, vaccin | infectious diseases physician or GP | none | 1 | B-GAP 69 |
| med:who-global-traditional-medicine-centre | traditional | HIGH | yes: folder; keywords: medicine | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | 1 | - |
| med:whooping-cough | infectious-disease | HIGH | yes: keywords: babies | infectious diseases physician or GP | none | - | - |
| med:wildfires-medlineplus-who | environmental-health | HIGH | yes: keywords: emergency; dose text | GP or relevant specialist | none | 1 | B-GAP 69 |
| med:wilms-tumour-medlineplus | oncology | HIGH | yes: folder; keywords: child, tumour | oncologist | none | - | B-GAP 21-37 |
| med:wilson-disease-medlineplus | genetics | HIGH | yes: keywords: drug, medicine, poison | GP or relevant specialist | none | - | GAP2 batch 65 |
| med:winter-weather-emergencies | emergency-injury | HIGH | yes: folder; keywords: poison | emergency medicine physician | none | - | B-GAP 1-20 |
| med:wolff-parkinson-white-syndrome-nhs | cardiovascular | HIGH | yes: keywords: child | cardiologist or GP | none | - | GAP2 batch 66 |
| med:womb-cancer-nhs | oncology | HIGH | yes: folder; keywords: cancer | oncologist | none | - | B-GAP 21-37 |
| med:womens-health-checkup-medlineplus | womens-health | HIGH | yes: keywords: cancer, vaccin | gynaecologist or GP | none | - | GAP2 batch 66 |
| med:womens-health-medlineplus | womens-health | HIGH | yes: keywords: cancer, pregnan | gynaecologist or GP | none | - | GAP2 batch 66 |
| med:wrist-injuries-and-disorders-medlineplus | musculoskeletal | HIGH | yes: keywords: cancer | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 66 |
| med:x-rays-medlineplus | health-systems | HIGH | yes: keywords: cancer, pregnan | GP or relevant specialist | none | - | GAP2 batch 66 |
| med:yaws-who | infectious-disease | HIGH | yes: keywords: child, dose; dose text | infectious diseases physician or GP | none | 1 | B-GAP 69 |
| med:yeast-infections-medlineplus | infectious-disease | HIGH | yes: keywords: antibiotic, medicine | infectious diseases physician or GP | none | - | GAP2 batch 67 |
| med:yellow-fever-nhs-who | infectious-disease | HIGH | yes: keywords: 111, vaccin; dose text | infectious diseases physician or GP | none | 1 | B-GAP 69 |
| med:zika-virus-medlineplus-nhs-who | infectious-disease | HIGH | yes: keywords: babies, baby, child, emergency, pregnan, vaccin | infectious diseases physician or GP | none | 1 | B-GAP 70 |
| med:zoonoses-who | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | B-GAP 70 |
| med:abdominal-pain-adults | symptoms | LOW | no | GP | none | - | - |
| med:abdominal-pain-medlineplus | gastroenterology | LOW | no | GP or relevant specialist | none | - | B-GAP 70 |
| med:abscess-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | B-GAP 70 |
| med:acoustic-neuroma-nhs | neurology | LOW | no | GP or relevant specialist | none | - | B-GAP 71 |
| med:acupuncture-medlineplus | complementary-medicine | LOW | no | GP or relevant specialist | none | - | B-GAP 71 |
| med:acute-pancreatitis-nhs | gastroenterology | LOW | no | GP or relevant specialist | none | - | B-GAP 72 |
| med:adenoids-medlineplus | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | B-GAP 72 |
| med:adhesions-medlineplus | gastroenterology | LOW | no | GP or relevant specialist | none | - | B-GAP 72 |
| med:after-surgery-medlineplus | perioperative-care | LOW | no | GP or relevant specialist | none | - | - |
| med:age-related-macular-degeneration | vision | LOW | no | optometrist or ophthalmologist | none | - | - |
| med:alcohol-related-liver-disease-nhs | gastroenterology | LOW | no | GP or relevant specialist | none | - | - |
| med:alzheimers-caregivers-medlineplus | geriatric | LOW | no | geriatrician | none | - | - |
| med:alzheimers-disease | neurological | LOW | no | neurologist | none | - | - |
| med:alzheimers-disease-medlineplus | geriatric | LOW | no | geriatrician | none | - | - |
| med:amblyopia-optical-treatment | vision | LOW | no | optometrist or ophthalmologist | none | - | - |
| med:amino-acid-metabolism-disorders-medlineplus | metabolic | LOW | no | GP or relevant specialist | none | - | - |
| med:amyloidosis-medlineplus-nhs | haematology | LOW | no | haematologist | none | - | - |
| med:amyotrophic-lateral-sclerosis-medlineplus | neurology | LOW | no | GP or relevant specialist | none | - | - |
| med:anal-disorders-medlineplus | gastroenterology | LOW | no | GP or relevant specialist | none | - | - |
| med:anal-fistula-nhs | gastroenterology | LOW | no | GP or relevant specialist | none | - | - |
| med:angioedema | immunology-allergy | LOW | no | immunologist or allergist | none | - | - |
| med:ankle-injuries-medlineplus | injury-and-poisoning | LOW | no | GP or relevant specialist | none | - | - |
| med:ankylosing-spondylitis-medlineplus-nhs | rheumatology | LOW | no | GP or relevant specialist | none | - | - |
| med:anxiety-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:aphasia-medlineplus-nhs | neurology | LOW | no | GP or relevant specialist | none | - | - |
| med:aplastic-anaemia-medlineplus | haematology | LOW | no | haematologist | none | - | - |
| med:arteriovenous-malformations-medlineplus | heart-and-circulation | LOW | no | GP or relevant specialist | none | - | - |
| med:asbestos-medlineplus | environmental-occupational | LOW | no | occupational physician or public health clinician | none | - | - |
| med:asbestosis-nhs | lungs-and-breathing | LOW | no | GP or relevant specialist | none | - | - |
| med:assistive-devices-medlineplus | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | - |
| med:assistive-technology-who | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | 2 | B-GAP 21-37 |
| med:ataxia-nhs | neurology | LOW | no | GP or relevant specialist | none | - | - |
| med:atherosclerosis-medlineplus-nhs | heart-and-circulation | LOW | no | GP or relevant specialist | none | - | - |
| med:autoimmune-diseases-medlineplus | immunology | LOW | no | GP or relevant specialist | none | - | - |
| med:autonomic-nervous-system-disorders-medlineplus | neurology | LOW | no | GP or relevant specialist | none | - | - |
| med:b-vitamins-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:bartholins-cyst-nhs | womens-health | LOW | no | gynaecologist or GP | none | - | - |
| med:bedbugs-medlineplus-nhs | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:behcets-syndrome-medlineplus | immunology | LOW | no | GP or relevant specialist | none | - | - |
| med:benefits-of-exercise-medlineplus | lifestyle | LOW | no | GP or relevant specialist | none | - | - |
| med:bereavement-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | - |
| med:biodefense-and-bioterrorism-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:bipolar-disorder | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | - |
| med:bird-flu-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:birthmarks-medlineplus-nhs | dermatology | LOW | no | dermatologist | none | - | - |
| med:bladder-pain-syndrome-nhs | kidneys-and-urinary | LOW | no | GP or relevant specialist | none | - | - |
| med:blindness-and-vision-impairment-who | vision | LOW | no | optometrist or ophthalmologist | none | 1 | B-GAP 21-37 |
| med:blood-clots-medlineplus | haematology | LOW | no | haematologist | none | - | - |
| med:blood-glucose-medlineplus | endocrinology | LOW | no | GP or relevant specialist | none | - | - |
| med:blood-medlineplus | haematology | LOW | no | haematologist | none | - | - |
| med:blood-transfusion-and-donation-medlineplus | haematology | LOW | no | haematologist | none | - | - |
| med:body-lice-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:body-weight-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:bone-density-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:bone-marrow-transplantation-medlineplus | haematology | LOW | no | haematologist | none | - | - |
| med:bowel-movement-medlineplus | gastroenterology | LOW | no | GP or relevant specialist | none | - | - |
| med:brain-aneurysm-nhs | neurology | LOW | no | GP or relevant specialist | none | - | - |
| med:broken-hip | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | - |
| med:broken-leg-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:bruises-medlineplus | injury-and-poisoning | LOW | no | GP or relevant specialist | none | - | - |
| med:bullying-and-cyberbullying-medlineplus | violence-and-injury | LOW | no | GP or relevant specialist | none | - | - |
| med:bunions-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:buruli-ulcer-who | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:canker-sores-medlineplus | dental-oral-health | LOW | no | dentist | none | - | - |
| med:carbohydrates-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:cardiac-rehabilitation-heart-failure | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | - |
| med:carotid-artery-disease-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:carpal-tunnel-syndrome-medlineplus-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:cartilage-disorders-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 171 |
| med:charcot-marie-tooth-disease-medlineplus-nhs | neurological | LOW | no | neurologist | none | - | - |
| med:chilblains-nhs | dermatology | LOW | no | dermatologist | none | - | - |
| med:chlamydia-nhs | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:cholera-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:cholesteatoma-nhs | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | - |
| med:cholesterol-levels-what-you-need-to-know-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:cholesterol-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:chronic-bronchitis-medlineplus | lungs-and-breathing | LOW | no | GP or relevant specialist | none | - | - |
| med:chronic-fatigue-syndrome-nhs | neurological | LOW | no | neurologist | none | - | - |
| med:chronic-lymphocytic-leukaemia-medlineplus | haematology | LOW | no | haematologist | none | - | B-GAP 21-37 |
| med:chronic-pain-medlineplus | symptoms | LOW | no | GP | none | - | - |
| med:cleaning-disinfecting-sanitizing-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:climate-change-medlineplus | environmental-occupational | LOW | no | occupational physician or public health clinician | none | - | B-GAP 38-57 |
| med:climate-change-who | environmental-occupational | LOW | no | occupational physician or public health clinician | none | 1 | B-GAP 62 |
| med:clinical-trials-medlineplus | health-systems | LOW | no | GP or relevant specialist | none | - | - |
| med:cloning-medlineplus | genetics | LOW | no | GP or relevant specialist | none | - | B-GAP batch 172 |
| med:coeliac-disease | gastrointestinal | LOW | no | gastroenterologist | none | - | - |
| med:coma-medlineplus | neurological | LOW | no | neurologist | none | - | - |
| med:commercial-determinants-who | environmental-occupational | LOW | no | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:community-based-health-insurance-who | preventive-screening | LOW | no | public health clinician | none | 1 | B-GAP 38-57 |
| med:compulsive-gambling-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:condoms-who | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:contact-dermatitis-nhs | dermatology | LOW | no | dermatologist | none | - | - |
| med:coping-with-disasters-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | - |
| med:corns-and-calluses-medlineplus-nhs | dermatology | LOW | no | dermatologist | none | - | - |
| med:coronary-heart-disease-nhs | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:corticobasal-degeneration-nhs | neurological | LOW | no | neurologist | none | - | - |
| med:cough | symptoms | LOW | no | GP | none | - | - |
| med:covid-19-testing-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:creutzfeldt-jakob-disease-nhs | neurological | LOW | no | neurologist | none | - | - |
| med:cryptosporidiosis-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:cvd-prevention-risk-assessment | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:dandruff-nhs | dermatology | LOW | no | dermatologist | none | - | - |
| med:dash-eating-plan-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:dementia-with-lewy-bodies | geriatric | LOW | no | geriatrician | none | - | - |
| med:dengue | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | - |
| med:dental-caries-silver-diamine-fluoride | dental-oral-health | LOW | no | dentist | none | - | - |
| med:dentures-medlineplus | dental-oral-health | LOW | no | dentist | none | - | - |
| med:detached-retina | vision | LOW | no | optometrist or ophthalmologist | none | - | - |
| med:diabetes-and-kidney-disease-medlineplus | kidneys-and-urinary | LOW | no | GP or relevant specialist | none | - | - |
| med:diabetes-complications-medlineplus | endocrinology | LOW | no | GP or relevant specialist | none | - | - |
| med:diabetes-type-1-medlineplus | endocrinology | LOW | no | GP or relevant specialist | none | - | - |
| med:diabetes-type-2-medlineplus | endocrinology | LOW | no | GP or relevant specialist | none | - | - |
| med:diabetic-diet-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:diabetic-eye-problems-medlineplus | ophthalmology | LOW | no | GP or relevant specialist | none | - | - |
| med:diabetic-foot-medlineplus | endocrinology | LOW | no | GP or relevant specialist | none | - | - |
| med:diabetic-heart-disease-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:dialysis-medlineplus | kidneys-and-urinary | LOW | no | GP or relevant specialist | none | - | - |
| med:dietary-fats-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:dietary-fiber-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:dietary-proteins-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:disabilities-medlineplus | social-care | LOW | no | GP or relevant specialist | none | - | - |
| med:discoid-eczema-nhs | dermatology | LOW | no | dermatologist | none | - | - |
| med:diverticular-disease-and-diverticulitis-nhs | gastroenterology | LOW | no | GP or relevant specialist | none | - | - |
| med:diverticulosis-and-diverticulitis-medlineplus | gastroenterology | LOW | no | GP or relevant specialist | none | - | - |
| med:dracunculiasis-who | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:drinking-water-medlineplus | environmental-occupational | LOW | no | occupational physician or public health clinician | none | - | B-GAP 38-57 |
| med:dry-mouth-medlineplus | dental-oral-health | LOW | no | dentist | none | - | - |
| med:dupuytrens-contracture-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:dystonia-nhs | neurological | LOW | no | neurologist | none | - | - |
| med:eating-disorders | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | - |
| med:eating-disorders-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:ebola-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:ectropion-nhs | ophthalmology | LOW | no | GP or relevant specialist | none | - | - |
| med:ehlers-danlos-syndromes-eds-nhs | genetics | LOW | no | GP or relevant specialist | none | - | - |
| med:elbow-injuries-and-disorders-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:emphysema-medlineplus | lungs-and-breathing | LOW | no | GP or relevant specialist | none | - | - |
| med:endometriosis-medlineplus | womens-health | LOW | no | gynaecologist or GP | none | - | B-GAP 38-57 |
| med:endometriosis-nhs-who | womens-health | LOW | no | gynaecologist or GP | none | 1 | B-GAP 66 |
| med:enso-who | environmental-occupational | LOW | no | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:eosinophilic-esophagitis-medlineplus | gastroenterology | LOW | no | GP or relevant specialist | none | - | - |
| med:erectile-dysfunction | mens-health | LOW | no | urologist or GP | none | - | - |
| med:erythromelalgia-nhs | neurological | LOW | no | neurologist | none | - | - |
| med:esophagus-disorders-medlineplus | gastroenterology | LOW | no | GP or relevant specialist | none | - | - |
| med:evaluating-health-information-medlineplus | health-systems | LOW | no | GP or relevant specialist | none | - | - |
| med:exercise-and-physical-fitness-medlineplus | lifestyle | LOW | no | GP or relevant specialist | none | - | - |
| med:exercise-for-older-adults-medlineplus | geriatric | LOW | no | geriatrician | none | - | - |
| med:eye-diseases-medlineplus | ophthalmology | LOW | no | GP or relevant specialist | none | - | - |
| med:eye-movement-disorders-medlineplus | vision | LOW | no | optometrist or ophthalmologist | none | - | - |
| med:face-blindness-nhs | neurological | LOW | no | neurologist | none | - | - |
| med:fainting | symptoms | LOW | no | GP | none | - | - |
| med:fatigue-medlineplus | symptoms | LOW | no | GP | none | - | - |
| med:fever-adults | symptoms | LOW | no | GP | none | - | - |
| med:fibromyalgia | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:fifth-disease-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:finger-injuries-and-disorders-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:fire-safety-medlineplus | injury-and-poisoning | LOW | no | GP or relevant specialist | none | - | B-GAP batch 177 |
| med:fluid-and-electrolyte-balance-medlineplus | metabolic | LOW | no | GP or relevant specialist | none | - | - |
| med:food-additives-who | nutrition | LOW | no | dietitian or public health nutritionist | none | 1 | B-GAP 38-57 |
| med:food-intolerance-nhs | gastrointestinal | LOW | no | gastroenterologist | none | - | - |
| med:foot-drop-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:foot-health-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:fractures-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:fragility-fractures-who | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | 1 | B-GAP 38-57 |
| med:free-health-care-policies-who | preventive-screening | LOW | no | public health clinician | none | 1 | B-GAP 38-57 |
| med:frontotemporal-dementia | geriatric | LOW | no | geriatrician | none | - | - |
| med:frozen-shoulder | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:gallbladder-diseases-medlineplus | gastrointestinal | LOW | no | gastroenterologist | none | - | - |
| med:gallstones | gastrointestinal | LOW | no | gastroenterologist | none | - | - |
| med:ganglion-cyst-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:gas-medlineplus | gastrointestinal | LOW | no | gastroenterologist | none | - | - |
| med:genes-and-gene-therapy-medlineplus | genetics | LOW | no | GP or relevant specialist | none | - | - |
| med:genetic-disorders-medlineplus | genetics | LOW | no | GP or relevant specialist | none | - | - |
| med:genetic-testing-medlineplus | genetics | LOW | no | GP or relevant specialist | none | - | - |
| med:germs-and-hygiene-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:giant-cell-arteritis-medlineplus | rheumatology | LOW | no | GP or relevant specialist | none | - | - |
| med:gilberts-syndrome-nhs | gastrointestinal | LOW | no | gastroenterologist | none | - | - |
| med:glomerulonephritis | renal-urological | LOW | no | nephrologist or urologist | none | - | - |
| med:guide-to-good-posture-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP 127 |
| med:gum-disease | dental-oral-health | LOW | no | dentist | none | - | - |
| med:hamstring-injury-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP 128 |
| med:hantavirus-nhs | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | B-GAP 38-57 |
| med:hdl-good-cholesterol-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP batch 129 |
| med:head-lice-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | B-GAP batch 129 |
| med:headache-medlineplus | symptoms | LOW | no | GP | none | - | B-GAP batch 129 |
| med:heart-block-nhs | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP batch 129 |
| med:heart-disease-in-women-medlineplus | womens-health | LOW | no | gynaecologist or GP | none | - | B-GAP batch 129 |
| med:heart-health-tests-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP batch 130 |
| med:heart-valve-diseases-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP batch 130 |
| med:heavy-menstrual-bleeding | womens-health | LOW | no | gynaecologist or GP | none | - | - |
| med:hemophilia-medlineplus | haematology | LOW | no | haematologist | none | - | B-GAP batch 131 |
| med:hernia-medlineplus | gastrointestinal | LOW | no | gastroenterologist | none | - | B-GAP batch 132 |
| med:herpetic-whitlow-nhs | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | B-GAP batch 133 |
| med:hiatal-hernia-medlineplus | gastrointestinal | LOW | no | gastroenterologist | none | - | B-GAP batch 133 |
| med:hiccups-medlineplus | symptoms | LOW | no | GP | none | - | B-GAP batch 133 |
| med:hidradenitis-suppurativa-medlineplus | dermatology | LOW | no | dermatologist | none | - | B-GAP batch 133 |
| med:high-cholesterol-nhs | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:histoplasmosis-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | B-GAP batch 134 |
| med:home-care-services-medlineplus | social-care | LOW | no | GP or relevant specialist | none | - | B-GAP batch 145 |
| med:hormone-therapy-for-menopause-medlineplus | womens-health | LOW | no | gynaecologist or GP | none | - | B-GAP batch 135 |
| med:how-much-exercise-do-i-need-medlineplus | lifestyle | LOW | no | GP or relevant specialist | none | - | B-GAP batch 135 |
| med:how-to-prevent-diabetes-medlineplus | metabolic | LOW | no | GP or relevant specialist | none | - | B-GAP batch 136 |
| med:how-to-prevent-heart-disease-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP batch 136 |
| med:how-to-prevent-high-blood-pressure-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP batch 136 |
| med:human-rights-who | preventive-screening | LOW | no | public health clinician | none | 1 | B-GAP 38-57 |
| med:hyperglycemia-medlineplus | endocrinology | LOW | no | GP or relevant specialist | none | - | B-GAP batch 137 |
| med:hyperparathyroidism-nhs | endocrinology | LOW | no | GP or relevant specialist | none | - | B-GAP batch 137 |
| med:hyperthyroidism | endocrine-metabolic | LOW | no | endocrinologist or GP | none | - | - |
| med:hypothyroidism | endocrine-metabolic | LOW | no | endocrinologist or GP | none | - | - |
| med:hypothyroidism-medlineplus | endocrinology | LOW | no | GP or relevant specialist | none | - | B-GAP batch 137 |
| med:icd-11-who | preventive-screening | LOW | no | public health clinician | none | 1 | B-GAP 38-57 |
| med:immune-system-and-disorders-medlineplus | immunology | LOW | no | GP or relevant specialist | none | - | B-GAP batch 138 |
| med:infectious-diseases-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | B-GAP batch 139 |
| med:inflammatory-bowel-disease-nhs | gastrointestinal | LOW | no | gastroenterologist | none | - | B-GAP batch 138 |
| med:ingrown-hairs-nhs | dermatology | LOW | no | dermatologist | none | - | B-GAP batch 139 |
| med:ingrown-toenail-nhs | dermatology | LOW | no | dermatologist | none | - | B-GAP batch 140 |
| med:inhalants-medlineplus | substance-use | LOW | no | GP or relevant specialist | none | - | B-GAP batch 140 |
| med:interstitial-cystitis-medlineplus | kidneys-and-urinary | LOW | no | GP or relevant specialist | none | - | B-GAP batch 140 |
| med:iron-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | B-GAP batch 141 |
| med:ischemic-stroke-medlineplus | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP 62 |
| med:joint-disorders-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 141 |
| med:keloid-scars-nhs | dermatology | LOW | no | dermatologist | none | - | B-GAP batch 142 |
| med:keratosis-pilaris-nhs | dermatology | LOW | no | dermatologist | none | - | B-GAP batch 142 |
| med:kidney-disease-who | renal-urological | LOW | no | nephrologist or urologist | none | 1 | B-GAP 38-57 |
| med:kidney-failure-medlineplus | kidneys-and-urinary | LOW | no | GP or relevant specialist | none | - | B-GAP batch 142 |
| med:kidney-tests-medlineplus | kidneys-and-urinary | LOW | no | GP or relevant specialist | none | - | B-GAP batch 146 |
| med:knee-injuries-and-disorders-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 146 |
| med:knee-replacement-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 147 |
| med:laser-eye-surgery-medlineplus | ophthalmology | LOW | no | GP or relevant specialist | none | - | B-GAP batch 148 |
| med:leprosy-who | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:lewy-body-dementia-medlineplus | geriatric | LOW | no | geriatrician | none | - | B-GAP 21-37 |
| med:lichen-planus-nhs | dermatology | LOW | no | dermatologist | none | - | B-GAP batch 150 |
| med:lipoedema-nhs | heart-and-circulation | LOW | no | GP or relevant specialist | none | - | B-GAP batch 150 |
| med:lipoma-nhs | dermatology | LOW | no | dermatologist | none | - | B-GAP batch 151 |
| med:low-blood-pressure-nhs | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:lyme-disease | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:macular-hole-nhs | ophthalmology | LOW | no | GP or relevant specialist | none | - | B-GAP batch 154 |
| med:managed-care-medlineplus | health-systems | LOW | no | GP or relevant specialist | none | - | B-GAP batch 155 |
| med:medicare-medlineplus | health-systems | LOW | no | GP or relevant specialist | none | - | B-GAP batch 157 |
| med:menieres-disease-nhs | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | B-GAP batch 183 |
| med:meniscus-tear-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 146 |
| med:mental-disorders-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:mental-health-strengthening-who | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | B-GAP 38-57 |
| med:metabolic-disorders-medlineplus | metabolic | LOW | no | GP or relevant specialist | none | - | B-GAP batch 158 |
| med:methamphetamine-medlineplus | substance-use | LOW | no | GP or relevant specialist | none | - | B-GAP batch 158 |
| med:mobility-aids-medlineplus | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | B-GAP batch 159 |
| med:molds-medlineplus | environmental-health | LOW | no | GP or relevant specialist | none | - | B-GAP batch 160 |
| med:mortons-neuroma-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 160 |
| med:mouth-disorders-medlineplus | dental-oral-health | LOW | no | dentist | none | - | B-GAP batch 161 |
| med:multiple-sclerosis | neurological | LOW | no | neurologist | none | 1 | - |
| med:myalgic-encephalomyelitis-chronic-fatigue-syndrome-medlineplus | neurological | LOW | no | neurologist | none | - | B-GAP batch 182 |
| med:myasthenia-gravis-nhs | neurological | LOW | no | neurologist | none | - | GAP2 batch 12 |
| med:mycetoma-who | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | B-GAP 38-57 |
| med:neck-injuries-and-disorders-medlineplus | injury-and-poisoning | LOW | no | GP or relevant specialist | none | - | B-GAP batch 183 |
| med:neuromuscular-disorders-medlineplus | neurological | LOW | no | neurologist | none | - | B-GAP batch 185 |
| med:nhs-health-check | preventive-screening | LOW | no | public health clinician | none | - | - |
| med:noise-medlineplus | environmental-health | LOW | no | GP or relevant specialist | none | - | B-GAP batch 185 |
| med:norovirus-nhs | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | B-GAP batch 185 |
| med:nose-injuries-medlineplus | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | B-GAP batch 162 |
| med:nursing-homes-medlineplus | health-systems | LOW | no | GP or relevant specialist | none | - | B-GAP batch 163 |
| med:nutrition-support-adults | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:obsessive-compulsive-disorder | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | - |
| med:occupational-health-healthcare-providers-medlineplus | environmental-occupational | LOW | no | occupational physician or public health clinician | none | - | B-GAP batch 164 |
| med:occupational-noise-hearing | environmental-occupational | LOW | no | occupational physician or public health clinician | none | - | - |
| med:oedema-nhs | heart-and-circulation | LOW | no | GP or relevant specialist | none | - | - |
| med:oil-spills-medlineplus | environmental-health | LOW | no | GP or relevant specialist | none | - | B-GAP batch 165 |
| med:older-adult-health-medlineplus | geriatric | LOW | no | geriatrician | none | - | B-GAP batch 165 |
| med:older-adult-mental-health-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:optic-nerve-disorders-medlineplus | ophthalmology | LOW | no | GP or relevant specialist | none | - | B-GAP batch 165 |
| med:oral-health-who | dental-oral-health | LOW | no | dentist | none | 1 | B-GAP 38-57 |
| med:organ-donation-medlineplus | health-systems | LOW | no | GP or relevant specialist | none | - | B-GAP batch 165 |
| med:osteophyte-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 167 |
| med:osteoporosis | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:ostomy-medlineplus | gastrointestinal | LOW | no | gastroenterologist | none | - | B-GAP batch 167 |
| med:otosclerosis-nhs | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | B-GAP batch 167 |
| med:outdoor-air-quality | environmental-occupational | LOW | no | occupational physician or public health clinician | none | - | - |
| med:ovarian-cysts-medlineplus | womens-health | LOW | no | gynaecologist or GP | none | - | B-GAP batch 167 |
| med:pacemakers-icd-medlineplus | heart-and-circulation | LOW | no | GP or relevant specialist | none | - | B-GAP batch 162 |
| med:pagets-disease-bone-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 13 |
| med:panic-disorder-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:paralysis-medlineplus | neurological | LOW | no | neurologist | none | - | GAP2 batch 14 |
| med:patient-rights-medlineplus | health-systems | LOW | no | GP or relevant specialist | none | - | GAP2 batch 15 |
| med:pelvic-floor-disorders-medlineplus | womens-health | LOW | no | gynaecologist or GP | none | - | GAP2 batch 15 |
| med:pelvic-pain-medlineplus | womens-health | LOW | no | gynaecologist or GP | none | - | GAP2 batch 16 |
| med:peripheral-arterial-disease-pad-nhs | heart-and-circulation | LOW | no | GP or relevant specialist | none | - | GAP2 batch 18 |
| med:personality-disorders-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:pesticide-residues-who | environmental-occupational | LOW | no | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:peyronies-disease-nhs | mens-health | LOW | no | urologist or GP | none | - | GAP2 batch 19 |
| med:piercing-and-tattoos-medlineplus | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 20 |
| med:pityriasis-versicolor-nhs | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 21 |
| med:plantar-fasciitis-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 21 |
| med:pleural-disorders-medlineplus | lungs-and-breathing | LOW | no | GP or relevant specialist | none | - | GAP2 batch 21 |
| med:pmdd-nhs | womens-health | LOW | no | gynaecologist or GP | none | - | GAP2 batch 22 |
| med:pneumococcal-infections-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | GAP2 batch 22 |
| med:podoconiosis-who | environmental-occupational | LOW | no | occupational physician or public health clinician | none | 1 | B-GAP 38-57 |
| med:polymorphic-light-eruption-nhs | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 23 |
| med:post-traumatic-stress-disorder-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:pressure-sores-medlineplus | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 25 |
| med:pressure-ulcers-nhs | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 25 |
| med:pubic-lice-nhs | sexual-health | LOW | no | GP or relevant specialist | none | - | GAP2 batch 27 |
| med:pulmonary-embolism | respiratory | LOW | no | respiratory physician or GP | none | - | - |
| med:quality-health-services-who | preventive-screening | LOW | no | public health clinician | none | 1 | B-GAP 38-57 |
| med:rehabilitation-medlineplus | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | B-GAP 38-57 |
| med:repetitive-strain-injury-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 30 |
| med:retinal-detachment-medlineplus | ophthalmology | LOW | no | GP or relevant specialist | none | - | GAP2 batch 31 |
| med:rickets-osteomalacia-nhs | nutrition | LOW | no | dietitian or public health nutritionist | none | - | B-GAP batch 166 |
| med:rosacea | dermatology | LOW | no | dermatologist | none | - | - |
| med:rotator-cuff-injuries-medlineplus | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 33 |
| med:rural-health-concerns-medlineplus | health-systems | LOW | no | GP or relevant specialist | none | - | GAP2 batch 33 |
| med:salivary-gland-stones-nhs | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | GAP2 batch 34 |
| med:sarcoidosis-medlineplus | lungs-and-breathing | LOW | no | GP or relevant specialist | none | - | GAP2 batch 34 |
| med:scabies-medlineplus-nhs-who | dermatology | LOW | no | dermatologist | none | 1 | B-GAP 66 |
| med:scars-medlineplus | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 34 |
| med:schistosomiasis-nhs | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:schizophrenia | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | - |
| med:schizophrenia-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sciatica-nhs | neurological | LOW | no | neurologist | none | - | GAP2 batch 35 |
| med:sexually-transmitted-infections | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | - |
| med:shoulder-impingement-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 37 |
| med:skin-conditions-medlineplus | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 38 |
| med:skin-cyst-nhs | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 39 |
| med:skin-tags-nhs | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 39 |
| med:sleep-apnoea-nhs | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sleep-disorders-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:slipped-disc-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 40 |
| med:snoring-medlineplus | lungs-and-breathing | LOW | no | GP or relevant specialist | none | - | GAP2 batch 41 |
| med:sodium-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | GAP2 batch 41 |
| med:spinal-cord-injury-who | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | 1 | B-GAP 67 |
| med:spleen-diseases-medlineplus | haematology | LOW | no | haematologist | none | - | GAP2 batch 42 |
| med:spondylolisthesis-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 42 |
| med:sports-fitness-medlineplus | lifestyle | LOW | no | GP or relevant specialist | none | - | GAP2 batch 43 |
| med:sports-injuries-medlineplus | injury-and-poisoning | LOW | no | GP or relevant specialist | none | - | GAP2 batch 43 |
| med:sprains-and-strains-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 43 |
| med:stress-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | GAP2 batch 45 |
| med:stretch-marks-nhs | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 45 |
| med:stroke-rehabilitation | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | - |
| med:stroke-rehabilitation-medlineplus | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | B-GAP 38-57 |
| med:stye-nhs | ophthalmology | LOW | no | GP or relevant specialist | none | - | GAP2 batch 46 |
| med:sudden-cardiac-arrest | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP 1-20 |
| med:supraventricular-tachycardia-nhs | cardiovascular | LOW | no | cardiologist or GP | none | - | GAP2 batch 46 |
| med:surgery-medlineplus | perioperative-care | LOW | no | GP or relevant specialist | none | - | GAP2 batch 46 |
| med:sweat-medlineplus | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 47 |
| med:tailbone-coccyx-pain-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | B-GAP batch 173 |
| med:taste-and-smell-disorders-medlineplus | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | GAP2 batch 48 |
| med:teen-mental-health-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:teen-violence-medlineplus | violence-and-injury | LOW | no | GP or relevant specialist | none | - | GAP2 batch 49 |
| med:temporomandibular-disorder-nhs | dental-oral-health | LOW | no | dentist | none | - | B-GAP batch 145 |
| med:tendonitis-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 49 |
| med:tennis-elbow-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 50 |
| med:tension-headaches | symptoms | LOW | no | GP | none | - | - |
| med:tetanus-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | GAP2 batch 50 |
| med:thalassemia-medlineplus | haematology | LOW | no | haematologist | none | - | GAP2 batch 50 |
| med:tinea-infections-medlineplus | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | GAP2 batch 52 |
| med:tinnitus-nhs | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | GAP2 batch 52 |
| med:toddler-nutrition | nutrition | LOW | no | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:tongue-disorders-medlineplus | dental-oral-health | LOW | no | dentist | none | - | GAP2 batch 52 |
| med:tooth-disorders-medlineplus | dental-oral-health | LOW | no | dentist | none | - | GAP2 batch 53 |
| med:tracheal-disorders-medlineplus | lungs-and-breathing | LOW | no | GP or relevant specialist | none | - | GAP2 batch 54 |
| med:trigger-finger-nhs | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | GAP2 batch 55 |
| med:tubal-ligation-medlineplus | sexual-health | LOW | no | GP or relevant specialist | none | - | GAP2 batch 55 |
| med:tungiasis-who | dermatology | LOW | no | dermatologist | none | 1 | B-GAP 68 |
| med:turner-syndrome-medlineplus | genetics | LOW | no | GP or relevant specialist | none | - | GAP2 batch 56 |
| med:ulcerative-colitis-nhs | gastroenterology | LOW | no | GP or relevant specialist | none | - | GAP2 batch 56 |
| med:universal-health-coverage-who | health-systems | LOW | no | GP or relevant specialist | none | 1 | B-GAP 68 |
| med:urinary-incontinence-nhs | kidneys-and-urinary | LOW | no | GP or relevant specialist | none | - | B-GAP batch 138 |
| med:urine-and-urination-medlineplus | kidneys-and-urinary | LOW | no | GP or relevant specialist | none | - | GAP2 batch 58 |
| med:usher-syndrome-medlineplus | genetics | LOW | no | GP or relevant specialist | none | - | GAP2 batch 58 |
| med:vaginismus-nhs | sexual-health | LOW | no | GP or relevant specialist | none | - | GAP2 batch 59 |
| med:varicose-eczema-nhs | dermatology | LOW | no | dermatologist | none | - | - |
| med:varicose-veins-nhs | heart-and-circulation | LOW | no | GP or relevant specialist | none | - | GAP2 batch 59 |
| med:vascular-dementia | geriatric | LOW | no | geriatrician | none | - | - |
| med:vegetarian-diet-medlineplus | nutrition | LOW | no | dietitian or public health nutritionist | none | - | GAP2 batch 60 |
| med:venous-leg-ulcer-nhs | cardiovascular | LOW | no | cardiologist or GP | none | - | GAP2 batch 60 |
| med:vertigo-nhs | ear-nose-throat | LOW | no | GP or relevant specialist | none | - | GAP2 batch 61 |
| med:veterans-and-military-family-health-medlineplus | social-care | LOW | no | GP or relevant specialist | none | - | GAP2 batch 61 |
| med:vitamin-b12-folate-deficiency-anaemia | haematology | LOW | no | haematologist | none | 1 | - |
| med:vitiligo-nhs | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 63 |
| med:vulvodynia-nhs | sexual-health | LOW | no | GP or relevant specialist | none | - | GAP2 batch 59 |
| med:walking-problems-medlineplus | neurological | LOW | no | neurologist | none | - | GAP2 batch 64 |
| med:warts-and-verrucas-nhs | dermatology | LOW | no | dermatologist | none | - | GAP2 batch 60 |
| med:weight-loss-surgery-medlineplus | metabolic | LOW | no | GP or relevant specialist | none | - | GAP2 batch 65 |
| med:whiplash-nhs | injury-and-poisoning | LOW | no | GP or relevant specialist | none | - | GAP2 batch 65 |
| med:white-phosphorus-who | pharmacology-toxicology | LOW | no | GP or relevant specialist | none | 1 | B-GAP 69 |
| med:wounds-and-injuries-medlineplus | injury-and-poisoning | LOW | no | GP or relevant specialist | none | - | GAP2 batch 66 |
| med:youth-violence-who | violence-and-injury | LOW | no | GP or relevant specialist | none | 1 | B-GAP 69 |
