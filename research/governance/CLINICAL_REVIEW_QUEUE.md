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
