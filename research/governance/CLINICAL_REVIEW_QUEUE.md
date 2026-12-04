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


## 4. Record review priority (generated 2026-12-04 from the 452 committed records, branch head 17b0033)

Priority counts: HIGH 378, MEDIUM 0, LOW 74. Records added by B-GAP batches 1 to 20 (131): HIGH 128, LOW 3. Records added by B-GAP batches 21 to 37 (110): HIGH 90, LOW 20. HIGH = safety-priority record (rule: folder in the safety list, or claim text on medicines, doses, pregnancy, infants or children, emergencies, poisoning, self-harm, cancer or vaccines). The rule is broad and deliberately conservative, so HIGH does not rank records against each other. Reviewer type is the clinician type needed; no reviewer is assigned. The last column counts WHO copyright-notice licence fields (a licence question, not a clinical item). The same rules were applied to all records.

| Record | Folder | Priority | Safety-priority basis | Reviewer type | Open items | WHO licence entries | Added |
|---|---|---|---|---|---|---|---|
| med:adhd-diagnosis-management | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | - |
| med:adolescent-young-adult-health-who | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | 1 | B-GAP 21-37 |
| med:autism-children | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | - |
| med:baby-health-checkup | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:bronchiolitis-children | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | - |
| med:child-development | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:child-mortality-under-5 | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | 1 | - |
| med:childrens-health | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:common-infant-and-newborn-problems | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:developmental-coordination-disorder | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:drugs-and-young-people | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:dyslexia-children | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:exercise-for-children | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:febrile-seizures | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:fever-under-5s | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | - |
| med:infant-and-newborn-care | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:infant-and-newborn-development | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:infant-safe-sleep | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | - |
| med:medicines-and-children | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:neonatal-jaundice | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | - |
| med:newborn-mortality | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | 1 | B-GAP 1-20 |
| med:newborn-screening | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:older-children-young-adolescent-mortality | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | 1 | B-GAP 1-20 |
| med:reflux-in-babies | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:speech-and-language-problems-children | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:sudden-infant-death-syndrome | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:toddler-development | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:toddler-health | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:uncommon-infant-and-newborn-problems | adolescent-paediatric | HIGH | yes: folder | paediatrician | none | - | B-GAP 1-20 |
| med:acute-coronary-syndromes | cardiovascular | HIGH | yes: keywords: 999, dose | cardiologist or GP | none | 1 | - |
| med:atrial-fibrillation | cardiovascular | HIGH | yes: keywords: 999, contraindicat, medicine, pregnan | cardiologist or GP | conflicting 1 | - | - |
| med:blood-pressure-medicines | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | B-GAP 1-20 |
| med:chest-pain | cardiovascular | HIGH | yes: keywords: 999 | cardiologist or GP | none | - | - |
| med:cholesterol-medicines | cardiovascular | HIGH | yes: keywords: medicine | cardiologist or GP | none | - | B-GAP 1-20 |
| med:cvd-prevention-risk-assessment | cardiovascular | LOW | no | cardiologist or GP | none | - | - |
| med:heart-failure | cardiovascular | HIGH | yes: keywords: 999, contraindicat, drug, medicine, pregnan | cardiologist or GP | none | - | - |
| med:high-cholesterol-children-teens | cardiovascular | HIGH | yes: keywords: child, medicine | cardiologist or GP | none | - | B-GAP 1-20 |
| med:hypertension-adult | cardiovascular | HIGH | yes: keywords: contraindicat, drug, medicine, paediatric | cardiologist or GP | conflicting 2 | - | - |
| med:statins | cardiovascular | HIGH | yes: keywords: dose, medicine | cardiologist or GP | none | - | B-GAP 1-20 |
| med:stroke-and-tia | cardiovascular | HIGH | yes: keywords: 999, contraindicat, emergency | cardiologist or GP | none | 1 | - |
| med:sudden-cardiac-arrest | cardiovascular | LOW | no | cardiologist or GP | none | - | B-GAP 1-20 |
| med:cardiovascular-diseases-overview | cardiovascular | HIGH | yes: keywords: child, drug, pregnan | cardiologist or GP | none | 1 | - |
| med:birth-defects | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | 1 | B-GAP 1-20 |
| med:congenital-anomalies | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | 1 | - |
| med:cystic-fibrosis | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | - | - |
| med:down-syndrome | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | - | - |
| med:haemophilia | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | - | - |
| med:hereditary-haemorrhagic-telangiectasia | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | - | B-GAP 1-20 |
| med:thalassaemia | congenital-genetic | HIGH | yes: folder | clinical geneticist or paediatrician | none | - | - |
| med:child-dental-health | dental-oral-health | HIGH | yes: keywords: baby, child, supplement | dentist | none | - | B-GAP 1-20 |
| med:dental-caries-silver-diamine-fluoride | dental-oral-health | LOW | no | dentist | none | - | - |
| med:gum-disease | dental-oral-health | LOW | no | dentist | none | - | - |
| med:mouth-ulcers | dental-oral-health | HIGH | yes: keywords: antibiotic | dentist | none | - | - |
| med:oral-health-local-approaches | dental-oral-health | HIGH | yes: keywords: child | dentist | none | - | - |
| med:sealant-versus-fluoride-varnish | dental-oral-health | HIGH | yes: keywords: child | dentist | none | - | - |
| med:acne | dermatology | HIGH | yes: keywords: contraindicat, pregnan, supplement | dermatologist | none | - | - |
| med:atopic-eczema | dermatology | HIGH | yes: keywords: 111, babies, child, contraindicat, medicine, pregnan | dermatologist | none | - | - |
| med:hives | dermatology | HIGH | yes: keywords: drug | dermatologist | none | - | - |
| med:psoriasis | dermatology | HIGH | yes: keywords: 999, contraindicat, medicine, pregnan | dermatologist | none | - | - |
| med:rosacea | dermatology | LOW | no | dermatologist | none | - | - |
| med:acid-and-chemical-burns | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:animal-and-human-bites | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:animal-bites | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | 1 | B-GAP 1-20 |
| med:burns | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | 1 | - |
| med:child-safety | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:choking | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | - |
| med:concussion | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:drowning | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | 1 | - |
| med:emergency-medical-services | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:heat-exhaustion-and-heatstroke | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:hypothermia | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:insect-bites-and-stings | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 21-37 |
| med:mosquito-bites | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 21-37 |
| med:poison-ivy-oak-sumac | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 21-37 |
| med:road-traffic-injuries | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | 1 | - |
| med:sea-creature-stings | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 21-37 |
| med:shock | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:snake-bites | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 21-37 |
| med:snakebite-envenoming | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | 1 | - |
| med:spider-bites | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 21-37 |
| med:tick-bites | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 21-37 |
| med:winter-weather-emergencies | emergency-injury | HIGH | yes: folder | emergency medicine physician | none | - | B-GAP 1-20 |
| med:alcohol-poisoning | emergency-poisoning | HIGH | yes: folder | medical toxicologist or emergency physician | none | - | - |
| med:carbon-monoxide-poisoning | emergency-poisoning | HIGH | yes: folder | medical toxicologist or emergency physician | none | - | - |
| med:head-injury | emergency-poisoning | HIGH | yes: folder | medical toxicologist or emergency physician | none | - | - |
| med:medication-safety-overview | emergency-poisoning | HIGH | yes: folder | medical toxicologist or emergency physician | none | - | - |
| med:opioid-overdose | emergency-poisoning | HIGH | yes: folder | medical toxicologist or emergency physician | none | 1 | B-GAP 1-20 |
| med:paracetamol-overdose | emergency-poisoning | HIGH | yes: folder | medical toxicologist or emergency physician | none | - | - |
| med:suspected-sepsis | emergency-poisoning | HIGH | yes: folder | medical toxicologist or emergency physician | none | - | - |
| med:diabetes-and-pregnancy | endocrine-metabolic | HIGH | yes: keywords: medicine, pregnan | endocrinologist or GP | none | - | B-GAP 1-20 |
| med:diabetes-children-teens | endocrine-metabolic | HIGH | yes: keywords: child, dose, medicine | endocrinologist or GP | none | - | B-GAP 1-20 |
| med:diabetes-medicines | endocrine-metabolic | HIGH | yes: keywords: medicine | endocrinologist or GP | none | - | B-GAP 1-20 |
| med:diabetes-overview | endocrine-metabolic | HIGH | yes: keywords: contraindicat, pregnan | endocrinologist or GP | none | 1 | - |
| med:diabetes-type-1 | endocrine-metabolic | HIGH | yes: keywords: 999, contraindicat, medicine, paediatric, pregnan | endocrinologist or GP | conflicting 1 | 1 | - |
| med:diabetes-type-2 | endocrine-metabolic | HIGH | yes: keywords: 111, drug, medication, medicine, pregnan | endocrinologist or GP | none | 1 | - |
| med:hyperthyroidism | endocrine-metabolic | LOW | no | endocrinologist or GP | none | - | - |
| med:hypothyroidism | endocrine-metabolic | LOW | no | endocrinologist or GP | none | - | - |
| med:obesity-adults | endocrine-metabolic | HIGH | yes: keywords: cancer | endocrinologist or GP | none | 1 | - |
| med:arsenic-medlineplus-who | environmental-occupational | HIGH | yes: keywords: cancer | occupational physician or public health clinician | none | 1 | B-GAP 21-37 |
| med:asbestos-related-disease | environmental-occupational | HIGH | yes: keywords: cancer | occupational physician or public health clinician | none | 1 | - |
| med:biodiversity-who | environmental-occupational | HIGH | yes: keywords: medicine | occupational physician or public health clinician | none | 1 | B-GAP 21-37 |
| med:chemical-emergencies | environmental-occupational | HIGH | yes: keywords: emergency | occupational physician or public health clinician | none | - | B-GAP 1-20 |
| med:household-air-pollution | environmental-occupational | HIGH | yes: keywords: child | occupational physician or public health clinician | none | 1 | - |
| med:lead-poisoning-medlineplus | environmental-occupational | HIGH | yes: keywords: child, poison, pregnan | occupational physician or public health clinician | none | 1 | B-GAP 21-37 |
| med:lead-poisoning | environmental-occupational | HIGH | yes: keywords: child, poison | occupational physician or public health clinician | none | 1 | - |
| med:occupational-noise-hearing | environmental-occupational | LOW | no | occupational physician or public health clinician | none | - | - |
| med:outdoor-air-quality | environmental-occupational | LOW | no | occupational physician or public health clinician | none | - | - |
| med:radiation-emergencies | environmental-occupational | HIGH | yes: keywords: dose, emergency | occupational physician or public health clinician | none | 1 | B-GAP 1-20 |
| med:appendicitis | gastrointestinal | HIGH | yes: keywords: 999, antibiotic | gastroenterologist | none | - | B-GAP 1-20 |
| med:coeliac-disease | gastrointestinal | LOW | no | gastroenterologist | none | - | - |
| med:diarrhoea | gastrointestinal | HIGH | yes: keywords: breastfe, child, drug, pregnan, supplement | gastroenterologist | none | 1 | - |
| med:food-poisoning | gastrointestinal | HIGH | yes: keywords: 999, child, poison | gastroenterologist | none | - | B-GAP 21-37 |
| med:gallstones | gastrointestinal | LOW | no | gastroenterologist | none | - | - |
| med:gastro-oesophageal-reflux-disease | gastrointestinal | HIGH | yes: keywords: contraindicat, dose, medicine, pregnan | gastroenterologist | none | - | - |
| med:gastrointestinal-bleeding | gastrointestinal | HIGH | yes: keywords: emergency | gastroenterologist | none | - | B-GAP 1-20 |
| med:irritable-bowel-syndrome | gastrointestinal | HIGH | yes: keywords: contraindicat, dose, medicine, pregnan | gastroenterologist | none | - | - |
| med:reflux-in-children | gastrointestinal | HIGH | yes: keywords: child, medicine | gastroenterologist | none | - | B-GAP 1-20 |
| med:reflux-in-infants | gastrointestinal | HIGH | yes: keywords: babies, baby, medicine | gastroenterologist | none | - | B-GAP 1-20 |
| med:ageing-and-health | geriatric | HIGH | yes: keywords: child, drug, pregnan | geriatrician | none | 1 | - |
| med:dementia-with-lewy-bodies | geriatric | LOW | no | geriatrician | none | - | - |
| med:dementia | geriatric | HIGH | yes: keywords: contraindicat, medicine, paediatric | geriatrician | none | 1 | - |
| med:falls | geriatric | HIGH | yes: keywords: 999, medication, medicine, pregnan | geriatrician | none | - | - |
| med:frontotemporal-dementia | geriatric | LOW | no | geriatrician | none | - | - |
| med:lewy-body-dementia-medlineplus | geriatric | LOW | no | geriatrician | none | - | B-GAP 21-37 |
| med:vascular-dementia | geriatric | LOW | no | geriatrician | none | - | - |
| med:bleeding-disorders | haematology | HIGH | yes: keywords: dose, medicine | haematologist | none | - | B-GAP 1-20 |
| med:blood-safety-and-availability-who | haematology | LOW | no | haematologist | none | 1 | B-GAP 21-37 |
| med:chronic-lymphocytic-leukaemia-medlineplus | haematology | LOW | no | haematologist | none | - | B-GAP 21-37 |
| med:chronic-lymphocytic-leukaemia | haematology | HIGH | yes: keywords: cancer | haematologist | none | - | - |
| med:chronic-myeloid-leukaemia-medlineplus | haematology | HIGH | yes: keywords: child, drug | haematologist | none | - | B-GAP 21-37 |
| med:deep-vein-thrombosis | haematology | HIGH | yes: keywords: dose | haematologist | none | - | - |
| med:iron-deficiency-anaemia-adults | haematology | HIGH | yes: keywords: pregnan | haematologist | none | - | - |
| med:iron-deficiency-anaemia-children | haematology | HIGH | yes: keywords: child, dose, supplement | haematologist | none | - | - |
| med:multiple-myeloma-medlineplus | haematology | HIGH | yes: keywords: drug | haematologist | none | - | B-GAP 21-37 |
| med:sickle-cell-disease | haematology | LOW | no | haematologist | none | - | - |
| med:vitamin-b12-folate-deficiency-anaemia | haematology | LOW | no | haematologist | none | 1 | - |
| med:child-abuse | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | - | - |
| med:child-sexual-abuse | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | - | B-GAP 1-20 |
| med:corporal-punishment-of-children | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | 1 | B-GAP 1-20 |
| med:elder-abuse | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | 1 | - |
| med:female-genital-mutilation | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | 1 | - |
| med:intimate-partner-violence | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | - | - |
| med:violence-against-children | harmful-practices | HIGH | yes: folder | safeguarding or FGM specialist clinician | none | 2 | B-GAP 1-20 |
| med:childhood-immunisation-schedules | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | - | - |
| med:childhood-vaccines | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:covid-19-vaccines | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:diphtheria | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:human-papillomavirus | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:poliomyelitis | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:tetanus-diphtheria-pertussis-vaccines | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:tetanus | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:vaccine-preventable-diseases-overview | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | 1 | - |
| med:vaccine-safety | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:vaccines-overview | immunisation | HIGH | yes: folder | public health or immunisation clinician (paediatric) | none | - | B-GAP 1-20 |
| med:allergic-rhinitis | immunology-allergy | HIGH | yes: keywords: drug, paediatric | immunologist or allergist | none | - | - |
| med:anaphylaxis | immunology-allergy | HIGH | yes: keywords: drug, emergency | immunologist or allergist | none | - | - |
| med:angioedema | immunology-allergy | LOW | no | immunologist or allergist | none | - | - |
| med:drug-allergy | immunology-allergy | HIGH | yes: keywords: drug | immunologist or allergist | none | - | - |
| med:food-allergy | immunology-allergy | HIGH | yes: keywords: infant, supplement | immunologist or allergist | none | - | - |
| med:steroids | immunology-allergy | HIGH | yes: keywords: dose | immunologist or allergist | none | - | B-GAP 1-20 |
| med:antibiotic-resistance | infectious-disease | HIGH | yes: keywords: antibiotic, drug | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:antibiotics | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:antimicrobial-resistance-who | infectious-disease | HIGH | yes: keywords: antibiotic, drug, medicine | infectious diseases physician or GP | none | 1 | B-GAP 21-37 |
| med:botulism-medlineplus-nhs-who | infectious-disease | HIGH | yes: keywords: infant, poison | infectious diseases physician or GP | none | 1 | B-GAP 21-37 |
| med:brucellosis-nhs-who | infectious-disease | HIGH | yes: keywords: antibiotic, dose, vaccin | infectious diseases physician or GP | none | 1 | B-GAP 21-37 |
| med:campylobacter-who | infectious-disease | HIGH | yes: keywords: child | infectious diseases physician or GP | none | 1 | B-GAP 21-37 |
| med:cholera | infectious-disease | HIGH | yes: keywords: antibiotic | infectious diseases physician or GP | none | 1 | - |
| med:covid-19 | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | - |
| med:crimean-congo-haemorrhagic-fever | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:dengue | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | - |
| med:haemorrhagic-fevers | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:hepatitis-b | infectious-disease | HIGH | yes: keywords: child, vaccin | infectious diseases physician or GP | none | 1 | - |
| med:hepatitis-c | infectious-disease | HIGH | yes: keywords: drug | infectious diseases physician or GP | none | 1 | - |
| med:hiv-and-pregnancy | infectious-disease | HIGH | yes: keywords: medicine, pregnan | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:hiv-drug-resistance | infectious-disease | HIGH | yes: keywords: drug | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:hiv-medicines | infectious-disease | HIGH | yes: keywords: medicine | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:hiv | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | - |
| med:infections-and-pregnancy | infectious-disease | HIGH | yes: keywords: medicine, pregnan, vaccin | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:influenza-seasonal | infectious-disease | HIGH | yes: keywords: 111, antibiotic, child, drug, pregnan, vaccin | infectious diseases physician or GP | none | 1 | - |
| med:lyme-disease | infectious-disease | LOW | no | infectious diseases physician or GP | none | - | - |
| med:malaria | infectious-disease | HIGH | yes: keywords: child | infectious diseases physician or GP | none | 1 | - |
| med:measles | infectious-disease | HIGH | yes: keywords: child, drug, pregnan, vaccin | infectious diseases physician or GP | none | 1 | - |
| med:meningitis | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | - |
| med:multidrug-resistant-gonorrhoea | infectious-disease | HIGH | yes: keywords: dose, medicine | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:neglected-tropical-diseases | infectious-disease | HIGH | yes: keywords: child | infectious diseases physician or GP | none | 3 | - |
| med:neonatal-herpes | infectious-disease | HIGH | yes: keywords: baby, dose, neonat, newborn | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:rabies | infectious-disease | HIGH | yes: keywords: child, vaccin | infectious diseases physician or GP | none | 1 | - |
| med:sepsis | infectious-disease | HIGH | yes: keywords: 999, antibiotic, child | infectious diseases physician or GP | none | 1 | B-GAP 1-20 |
| med:sexually-transmitted-infections | infectious-disease | LOW | no | infectious diseases physician or GP | none | 1 | - |
| med:toxic-shock-syndrome | infectious-disease | HIGH | yes: keywords: 999, antibiotic | infectious diseases physician or GP | none | - | B-GAP 1-20 |
| med:tuberculosis | infectious-disease | HIGH | yes: keywords: 999, antibiotic, child, contraindicat, drug, medicine, pregnan, vaccin | infectious diseases physician or GP | none | 1 | - |
| med:typhoid | infectious-disease | HIGH | yes: keywords: vaccin | infectious diseases physician or GP | none | 1 | - |
| med:whooping-cough | infectious-disease | HIGH | yes: keywords: babies | infectious diseases physician or GP | none | - | - |
| med:benign-prostatic-hyperplasia-alpha-blockers | mens-health | LOW | no | urologist or GP | none | - | - |
| med:enlarged-prostate | mens-health | LOW | no | urologist or GP | none | - | - |
| med:epididymitis | mens-health | HIGH | yes: keywords: antibiotic | urologist or GP | none | - | - |
| med:erectile-dysfunction | mens-health | LOW | no | urologist or GP | none | - | - |
| med:lower-urinary-tract-symptoms-men | mens-health | HIGH | yes: keywords: drug | urologist or GP | none | - | - |
| med:prostatitis | mens-health | HIGH | yes: keywords: antibiotic | urologist or GP | none | - | - |
| med:adhd-adults-nhs | mental-health | HIGH | yes: keywords: medicine | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:adolescent-mental-health-who | mental-health | HIGH | yes: keywords: suicid | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:alcohol-use-disorders | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | - |
| med:anabolic-steroid-misuse | mental-health | HIGH | yes: keywords: medicine | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:anabolic-steroids | mental-health | HIGH | yes: keywords: dose | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:antidepressants | mental-health | HIGH | yes: keywords: dose, medicine | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:anxiety-disorders-who | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:anxiety-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:autism-spectrum-disorder-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:bipolar-disorder-medlineplus | mental-health | HIGH | yes: keywords: suicid | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:bipolar-disorder | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | - |
| med:child-behaviour-disorders | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:child-mental-health | mental-health | HIGH | yes: keywords: child, medicine | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:club-drugs | mental-health | HIGH | yes: keywords: drug | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:compulsive-gambling-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:depression | mental-health | HIGH | yes: keywords: contraindicat, interaction, medicine, pregnan, suicid | psychiatrist or mental-health clinician | none | 1 | - |
| med:drug-use-and-addiction-overview | mental-health | HIGH | yes: keywords: drug | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:drug-use-and-addiction | mental-health | HIGH | yes: keywords: drug | psychiatrist or mental-health clinician | none | - | - |
| med:eating-disorders-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:eating-disorders | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | - |
| med:gambling-who | mental-health | HIGH | yes: keywords: suicid | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:generalised-anxiety-disorder | mental-health | HIGH | yes: keywords: child, contraindicat, drug, medicine, pregnan | psychiatrist or mental-health clinician | none | 1 | - |
| med:improve-mental-health-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:mental-disorders-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:mental-disorders-overview | mental-health | HIGH | yes: keywords: drug, pregnan, self-harm | psychiatrist or mental-health clinician | none | 1 | - |
| med:mental-health-at-work-who | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:mental-health-in-emergencies | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | B-GAP 1-20 |
| med:mental-health-medlineplus-who | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:obsessive-compulsive-disorder-medlineplus | mental-health | HIGH | yes: keywords: pregnan | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:obsessive-compulsive-disorder | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | - |
| med:older-adult-mental-health-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:older-adults-mental-health-who | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:opioid-use-disorder-treatment | mental-health | HIGH | yes: keywords: dose, medicine | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:opioids-and-opioid-use-disorder | mental-health | HIGH | yes: keywords: dose, medicine | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:panic-disorder-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:personality-disorders-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:phobias-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:post-traumatic-stress-disorder-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:prescription-drug-misuse | mental-health | HIGH | yes: keywords: drug, medicine | psychiatrist or mental-health clinician | none | - | B-GAP 1-20 |
| med:psychotic-disorders-medlineplus | mental-health | HIGH | yes: keywords: drug | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:ptsd | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | - |
| med:refugee-migrant-mental-health-who | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | B-GAP 21-37 |
| med:schizophrenia-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:schizophrenia | mental-health | LOW | no | psychiatrist or mental-health clinician | none | 1 | - |
| med:self-harm-medlineplus | mental-health | HIGH | yes: keywords: self-harm, suicid | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sleep-apnea-medlineplus | mental-health | HIGH | yes: keywords: child | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sleep-apnoea-nhs | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sleep-disorders-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:sleep-paralysis-nhs | mental-health | HIGH | yes: keywords: medicine | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:suicide-medlineplus | mental-health | HIGH | yes: keywords: suicid | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:suicide-prevention-overview | mental-health | HIGH | yes: keywords: self-harm, suicid | psychiatrist or mental-health clinician | none | 1 | - |
| med:teen-depression-medlineplus | mental-health | HIGH | yes: keywords: child, suicid | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:teen-mental-health-medlineplus | mental-health | LOW | no | psychiatrist or mental-health clinician | none | - | B-GAP 21-37 |
| med:tobacco-use | mental-health | HIGH | yes: keywords: pregnan | psychiatrist or mental-health clinician | none | 1 | - |
| med:frozen-shoulder | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:gout | musculoskeletal | HIGH | yes: keywords: contraindicat, drug | rheumatologist or orthopaedic clinician | none | - | - |
| med:low-back-pain | musculoskeletal | HIGH | yes: keywords: 111, cancer, contraindicat, drug, medicine, pregnan | rheumatologist or orthopaedic clinician | conflicting 1 | 2 | - |
| med:osteoarthritis | musculoskeletal | HIGH | yes: keywords: contraindicat, pregnan | rheumatologist or orthopaedic clinician | none | 1 | - |
| med:osteoporosis | musculoskeletal | LOW | no | rheumatologist or orthopaedic clinician | none | - | - |
| med:rheumatoid-arthritis | musculoskeletal | HIGH | yes: keywords: breastfe, contraindicat, medicine, pregnan | rheumatologist or orthopaedic clinician | none | 1 | - |
| med:alzheimers-disease | neurological | LOW | no | neurologist | none | - | - |
| med:epilepsy | neurological | HIGH | yes: keywords: 999, child, contraindicat, medication, medicine, pregnan, tumour | neurologist | none | 1 | - |
| med:headache-disorders | neurological | HIGH | yes: keywords: 999 | neurologist | none | 1 | - |
| med:migraine | neurological | HIGH | yes: keywords: 111, contraindicat, medication, medicine, neonat, pregnan | neurologist | none | 1 | - |
| med:multiple-sclerosis | neurological | LOW | no | neurologist | none | 1 | - |
| med:parkinsons-disease | neurological | HIGH | yes: keywords: contraindicat, interaction, medicine, pregnan | neurologist | none | 1 | - |
| med:seizures | neurological | HIGH | yes: keywords: emergency, medicine | neurologist | none | - | B-GAP 1-20 |
| med:subarachnoid-haemorrhage | neurological | HIGH | yes: keywords: emergency | neurologist | none | - | B-GAP 1-20 |
| med:child-nutrition | nutrition | HIGH | yes: keywords: child | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:dehydration | nutrition | HIGH | yes: keywords: babies | dietitian or public health nutritionist | none | - | - |
| med:infant-and-newborn-nutrition | nutrition | HIGH | yes: keywords: babies, breastfe, infant | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:infant-young-child-feeding | nutrition | HIGH | yes: keywords: child, infant | dietitian or public health nutritionist | none | 1 | - |
| med:malnutrition | nutrition | HIGH | yes: keywords: child | dietitian or public health nutritionist | none | 1 | - |
| med:nutrition-support-adults | nutrition | LOW | no | dietitian or public health nutritionist | none | - | - |
| med:obesity-children-young-people | nutrition | HIGH | yes: keywords: child, medicine | dietitian or public health nutritionist | none | - | - |
| med:obesity-in-children | nutrition | HIGH | yes: keywords: child, medicine | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:pregnancy-and-nutrition | nutrition | HIGH | yes: keywords: baby, pregnan, supplement | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:toddler-nutrition | nutrition | LOW | no | dietitian or public health nutritionist | none | - | B-GAP 1-20 |
| med:acute-lymphocytic-leukaemia-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:acute-myeloid-leukaemia-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:adrenal-gland-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:anal-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:benign-tumours-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:bile-duct-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:bladder-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:bone-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:bowel-cancer | oncology | HIGH | yes: folder | oncologist | none | - | - |
| med:brain-tumors-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:brain-tumours-nhs | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:breast-cancer-who-factsheet | oncology | HIGH | yes: folder | oncologist | none | 1 | B-GAP 21-37 |
| med:breast-cancer | oncology | HIGH | yes: folder | oncologist | none | - | - |
| med:cancer-alternative-therapies-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:cancer-chemotherapy-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:cancer-immunotherapy-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:cancer-medlineplus-who-topic | oncology | HIGH | yes: folder | oncologist | none | 1 | B-GAP 21-37 |
| med:cancer-overview | oncology | HIGH | yes: folder | oncologist | none | 1 | - |
| med:carcinoid-tumours-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:cervical-cancer | oncology | HIGH | yes: folder | oncologist | none | 2 | - |
| med:childhood-brain-tumours | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 1-20 |
| med:childhood-cancer | oncology | HIGH | yes: folder | oncologist | none | 2 | B-GAP 1-20 |
| med:childhood-leukaemia | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 1-20 |
| med:colorectal-cancer-who-factsheet | oncology | HIGH | yes: folder | oncologist | none | 1 | B-GAP 21-37 |
| med:esophageal-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:eye-cancer-medlineplus-nhs | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:gallbladder-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:head-and-neck-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:hodgkin-lymphoma-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:intestinal-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:kaposi-sarcoma-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:kidney-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:leukaemia-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:liver-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:living-with-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:lung-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:lung-cancer | oncology | HIGH | yes: folder | oncologist | none | 1 | - |
| med:lymphoma-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:male-breast-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:melanoma-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:melanoma-skin-cancer | oncology | HIGH | yes: folder | oncologist | none | 1 | - |
| med:mesothelioma-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:nasal-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:nasopharyngeal-cancer-nhs | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:non-cancerous-brain-tumours-nhs | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:oral-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:ovarian-cancer | oncology | HIGH | yes: folder | oncologist | none | - | - |
| med:pancreatic-cancer | oncology | HIGH | yes: folder | oncologist | none | - | - |
| med:pituitary-tumours-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:prostate-cancer | oncology | HIGH | yes: folder | oncologist | none | - | - |
| med:retinoblastoma | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 1-20 |
| med:salivary-gland-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:skin-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:soft-tissue-sarcoma-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:stomach-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:testicular-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:throat-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:thymus-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:thyroid-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:tumours-and-pregnancy | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 1-20 |
| med:uterine-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:vaginal-cancer-medlineplus-nhs | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:vulvar-cancer-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:wilms-tumour-medlineplus | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:womb-cancer-nhs | oncology | HIGH | yes: folder | oncologist | none | - | B-GAP 21-37 |
| med:cataract | ophthalmology-ent | HIGH | yes: keywords: drug, medicine, pregnan | ophthalmologist or ENT surgeon | none | - | - |
| med:childhood-cataracts | ophthalmology-ent | HIGH | yes: keywords: child | ophthalmologist or ENT surgeon | none | - | B-GAP 1-20 |
| med:glaucoma | ophthalmology-ent | HIGH | yes: keywords: 999, child, contraindicat, drug, medicine, pregnan | ophthalmologist or ENT surgeon | none | - | - |
| med:hearing-loss | ophthalmology-ent | HIGH | yes: keywords: 111, antibiotic, child, contraindicat, medicine, pregnan | ophthalmologist or ENT surgeon | none | 1 | - |
| med:hearing-problems-children | ophthalmology-ent | HIGH | yes: keywords: babies, child | ophthalmologist or ENT surgeon | none | - | B-GAP 1-20 |
| med:otitis-media-acute | ophthalmology-ent | HIGH | yes: keywords: antibiotic | ophthalmologist or ENT surgeon | none | - | - |
| med:sinusitis-acute | ophthalmology-ent | HIGH | yes: keywords: antibiotic, dose | ophthalmologist or ENT surgeon | none | - | - |
| med:sore-throat-acute | ophthalmology-ent | HIGH | yes: keywords: antibiotic | ophthalmologist or ENT surgeon | none | - | - |
| med:advance-directives | palliative-care | HIGH | yes: folder | palliative care physician | none | - | - |
| med:end-of-life-care-adults | palliative-care | HIGH | yes: folder | palliative care physician | none | - | - |
| med:hospice-care | palliative-care | HIGH | yes: folder | palliative care physician | none | - | - |
| med:palliative-care-overview | palliative-care | HIGH | yes: folder | palliative care physician | none | 1 | - |
| med:safe-opioid-use | palliative-care | HIGH | yes: folder | palliative care physician | none | - | B-GAP 1-20 |
| med:strong-opioids-palliative | palliative-care | HIGH | yes: folder | palliative care physician | none | - | - |
| med:drug-reactions | pharmacology-toxicology | HIGH | yes: keywords: drug, medicine | GP | none | - | B-GAP 1-20 |
| med:drug-safety | pharmacology-toxicology | HIGH | yes: keywords: drug | GP | none | - | B-GAP 1-20 |
| med:essential-medicines | pharmacology-toxicology | HIGH | yes: keywords: medicine | GP | none | 2 | B-GAP 1-20 |
| med:medication-errors | pharmacology-toxicology | HIGH | yes: keywords: medication, medicine | GP | none | - | B-GAP 1-20 |
| med:medicines-safety-and-use | pharmacology-toxicology | HIGH | yes: keywords: drug, medicine | GP | none | - | B-GAP 1-20 |
| med:over-the-counter-medicines | pharmacology-toxicology | HIGH | yes: keywords: drug, medicine | GP | none | - | B-GAP 1-20 |
| med:abdominal-aortic-aneurysm | preventive-screening | HIGH | yes: keywords: emergency | public health clinician | none | - | - |
| med:bowel-cancer-screening | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | - |
| med:cervical-cancer-screening-medlineplus | preventive-screening | HIGH | yes: keywords: cancer, vaccin | public health clinician | none | - | B-GAP 21-37 |
| med:cervical-screening | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | - |
| med:nhs-health-check | preventive-screening | LOW | no | public health clinician | none | - | - |
| med:prostate-cancer-screening-medlineplus | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | B-GAP 21-37 |
| med:prostate-cancer-screening | preventive-screening | HIGH | yes: keywords: cancer | public health clinician | none | - | - |
| med:assistive-technology-who | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | 2 | B-GAP 21-37 |
| med:broken-hip | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | - |
| med:cardiac-rehabilitation-heart-failure | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | - |
| med:chronic-pain | rehabilitation | HIGH | yes: keywords: drug | rehabilitation physician or physiotherapist | none | - | - |
| med:spinal-cord-injury | rehabilitation | HIGH | yes: keywords: medicine | rehabilitation physician or physiotherapist | none | - | - |
| med:stroke-rehabilitation | rehabilitation | LOW | no | rehabilitation physician or physiotherapist | none | - | - |
| med:acute-kidney-injury | renal-urological | HIGH | yes: keywords: child, tumour | nephrologist or urologist | none | - | - |
| med:chronic-kidney-disease | renal-urological | HIGH | yes: keywords: contraindicat, medicine, pregnan | nephrologist or urologist | none | - | - |
| med:glomerulonephritis | renal-urological | LOW | no | nephrologist or urologist | none | - | - |
| med:kidney-stones | renal-urological | HIGH | yes: keywords: 111, child, dose, drug, medicine, pregnan | nephrologist or urologist | none | - | - |
| med:nephrotic-syndrome | renal-urological | HIGH | yes: keywords: child, medication, paediatric | nephrologist or urologist | none | - | - |
| med:urinary-tract-infection | renal-urological | HIGH | yes: keywords: 111, antibiotic, child, contraindicat, pregnan | nephrologist or urologist | none | - | - |
| med:abortion | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 21-37 |
| med:adolescent-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 1-20 |
| med:antenatal-care | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:birth-weight | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:breastfeeding | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:caesarean-delivery | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:childbirth-problems | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:childbirth | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:contraception-overview | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:ectopic-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:gestational-diabetes | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:haemolytic-disease-fetus-newborn | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:high-blood-pressure-in-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:jaundice-babies | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:maternal-mortality | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 1-20 |
| med:miscarriage | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | conflicting 2, NOT RETRIEVED 2 | - | - |
| med:molar-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:newborn-respiratory-distress-syndrome | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:postnatal-care | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:postpartum-depression-medlineplus | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 21-37 |
| med:pre-eclampsia-who-fact-sheet | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | 1 | B-GAP 1-20 |
| med:pre-eclampsia | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | conflicting 2 | - | - |
| med:pregnancy-and-medicines | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:pregnancy-and-opioids | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:pregnancy-and-substance-use | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:pregnancy-care-overview | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | - |
| med:pregnancy-overview | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:premature-babies | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:preterm-birth | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | 1 | - |
| med:preterm-labour | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:teenage-pregnancy | reproductive-maternal-neonatal | HIGH | yes: folder | obstetrician or midwife (neonatal: neonatologist) | none | - | B-GAP 1-20 |
| med:asthma | respiratory | HIGH | yes: keywords: 999, child, contraindicat, dose, medicine, pregnan | respiratory physician or GP | none | 1 | - |
| med:bronchiectasis | respiratory | HIGH | yes: keywords: antibiotic | respiratory physician or GP | none | - | - |
| med:cold-and-cough-medicines | respiratory | HIGH | yes: keywords: antibiotic, medicine | respiratory physician or GP | none | - | B-GAP 1-20 |
| med:copd | respiratory | HIGH | yes: keywords: 999, cancer, child, contraindicat, pregnan, vaccin | respiratory physician or GP | none | 1 | - |
| med:croup | respiratory | HIGH | yes: keywords: 111, child, medicine | respiratory physician or GP | none | - | B-GAP 1-20 |
| med:pneumonia | respiratory | HIGH | yes: keywords: 999, antibiotic, babies, child, contraindicat, medicine, pregnan | respiratory physician or GP | none | 1 | - |
| med:pulmonary-embolism | respiratory | LOW | no | respiratory physician or GP | none | - | - |
| med:abdominal-pain-adults | symptoms | LOW | no | GP | none | - | - |
| med:bleeding | symptoms | HIGH | yes: keywords: emergency | GP | none | - | B-GAP 1-20 |
| med:cough | symptoms | LOW | no | GP | none | - | - |
| med:fainting | symptoms | LOW | no | GP | none | - | - |
| med:fever-adults | symptoms | LOW | no | GP | none | - | - |
| med:non-drug-pain-management | symptoms | HIGH | yes: keywords: drug, overdos | GP | none | - | B-GAP 1-20 |
| med:tension-headaches | symptoms | LOW | no | GP | none | - | - |
| med:acupuncture-chronic-pain | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | UNVERIFIED 3 | - | - |
| med:complementary-and-alternative-medicine | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | - |
| med:complementary-and-integrative-medicine | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | B-GAP 1-20 |
| med:curcumin-turmeric | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | - |
| med:ginger | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | UNVERIFIED 1 | - | - |
| med:ginkgo-biloba | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | UNVERIFIED 1 | - | - |
| med:herbal-medicine | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | B-GAP 1-20 |
| med:herbal-medicines-safety | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | - |
| med:kava | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | - | - |
| med:st-johns-wort | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | conflicting 1 | - | - |
| med:traditional-medicine-who-overview | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | 1 | - |
| med:who-global-traditional-medicine-centre | traditional | HIGH | yes: folder | clinical pharmacist or pharmacologist (herbal/supplement safety) | none | 1 | - |
| med:age-related-macular-degeneration | vision | LOW | no | optometrist or ophthalmologist | none | - | - |
| med:amblyopia-optical-treatment | vision | LOW | no | optometrist or ophthalmologist | none | - | - |
| med:blindness-and-vision-impairment-who | vision | LOW | no | optometrist or ophthalmologist | none | 1 | B-GAP 21-37 |
| med:childhood-myopia-control | vision | HIGH | yes: keywords: child | optometrist or ophthalmologist | none | - | - |
| med:detached-retina | vision | LOW | no | optometrist or ophthalmologist | none | - | - |
| med:myopia-outdoor-time | vision | HIGH | yes: keywords: child | optometrist or ophthalmologist | none | - | - |
| med:bacterial-vaginosis-nhs-who | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | 1 | B-GAP 21-37 |
| med:emergency-contraception | womens-health | HIGH | yes: keywords: contraindicat, emergency | gynaecologist or GP | none | 1 | B-GAP 1-20 |
| med:endometriosis | womens-health | HIGH | yes: keywords: medicine, pregnan | gynaecologist or GP | none | - | - |
| med:heavy-menstrual-bleeding | womens-health | LOW | no | gynaecologist or GP | none | - | - |
| med:infertility | womens-health | HIGH | yes: keywords: pregnan | gynaecologist or GP | none | - | - |
| med:menopause | womens-health | HIGH | yes: keywords: contraindicat, dose | gynaecologist or GP | none | - | - |
| med:polycystic-ovary-syndrome | womens-health | LOW | no | gynaecologist or GP | none | 1 | - |
| med:vaginal-bleeding | womens-health | HIGH | yes: keywords: medicine, pregnan | gynaecologist or GP | none | - | B-GAP 1-20 |

