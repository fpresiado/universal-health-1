# Safety audit register (Phase 6, agent A)

Scope: every safety-relevant finding from research/audit/PHASE1_FINDINGS.md (S-1 to S-17), with its source status. Nothing here is a medical conclusion. No source was retrieved in this session (see research/sources/SOURCE_REGISTER.md), so every "Source status" is UNVERIFIED. The "Internal evidence" column quotes only the repository's own text, which can show a contradiction without any external source. No clinical correction is made here. Each item is queued for qualified review in research/governance/CLINICAL_REVIEW_QUEUE.md.

Existing files are not edited (brief: preserve existing research). Holds are recommendations only; see [!] items in .futureai/DECISIONS_AND_BLOCKED.md.

| ID | Severity (Phase 1) | Branch and file | What the text says (summary) | Internal evidence (repository text only) | Source status | Recommendation to owner | Review queue |
|---|---|---|---|---|---|---|---|
| S-1 | CRITICAL | pediatric-health: general-pediatrics/common-illness/constipation.md | Juice (100% apple, pear or prune) recommended for babies over about one month | Same file: "check before treating a baby under 1"; advice against juice before 12 months | UNVERIFIED (AAP/HealthyChildren not reachable) | [!] safety hold, do not use pending clinical review | CRQ-001 |
| S-2 | CRITICAL | pediatric-health: home-remedies/natural-remedies.md (fil translation) | Eucalyptus oil "outside the clothing" | English file: avoid essential oils near infants | UNVERIFIED | [!] safety hold on the fil text | CRQ-002 |
| S-3 | CRITICAL | pediatric-health: fever/fever-basics.md (de translation) and teething entry | Ibuprofen from 3 months (de fever) vs 6 months (English fever and teething, de teething) | Internal conflict across files: 3 months vs 6 months | UNVERIFIED | [!] safety hold on the 3-month text; dose not given in English file ("dose by weight") | CRQ-003 |
| S-4 | CRITICAL | pediatric-health: immunization/README.md | Routine schedule omits HPV, MenACWY, Tdap at 11-12, infant RSV; COVID-19 rules flagged as needing check; "VERIFIED 2026-05-11" against 2024-2025 schedule | File's own stamp cites superseded editions | UNVERIFIED; the stamp is not evidence (PHASE1_FINDINGS U-5, C-9) | [!] safety hold on the schedule; owner to confirm current national schedule | CRQ-004 |
| S-5 | HIGH | pediatric-health: safe-sleep/README.md | Room temperature table labels 70-72 F as "AAP recommended"; TOG rows marked TODO; swaddle row conflicts once rolling | Own AAP note says 68-72 F (C-1) | UNVERIFIED | Owner to route to clinical review; hold table | CRQ-005 |
| S-6 | HIGH | pediatric-health: general-pediatrics/fever/fever-basics.md | "Fevers do NOT cause brain damage from infection (only above about 108 F)" | No source given | UNVERIFIED; questionable | Owner to route; remove claim pending source | CRQ-006 |
| S-7 | HIGH | pediatric-health: general-pediatrics/cry-and-cough/cry-cough.md | "Any fever under 3 months = call 911" | File's own threshold is "call the pediatrician" | UNVERIFIED | Owner to route; wording conflict | CRQ-007 |
| S-8 | HIGH | pediatric-health: common-illness/cold-congestion.md and de, fil, ko translations | OTC cough and cold medicines not under 4 years (English) vs under 6 years (de, fil, ko) | Cross-language conflict (C-4) | UNVERIFIED | [!] safety hold on the age limit until one authority is confirmed | CRQ-008 |
| S-9 | HIGH | pediatric-health: common-illness/dehydration-signs.md and fil translation | "At least 6 wet diapers a day" (English) vs fewer than 4 as the threshold (fil) | Cross-language conflict (C-5) | UNVERIFIED | Owner to route | CRQ-009 |
| S-10 | HIGH | pediatric-health: home-remedies/natural-remedies.md | Honey 2-5 mL from age 1 for cough | Honey before 12 months is correctly warned against (same file) | Dose UNVERIFIED | [!] dose hold | CRQ-010 |
| S-11 | HIGH | womens-health: obstetrics/README.md | MgSO4 4 g load and 1-2 g/h maintenance; labetalol at BP 150/100; dexamethasone 10 mg 12-hourly (file says contested); aspirin 150 mg; calcium gluconate antidote given as "10 mL of 10%" and "1 g IV" | Same file gives the same antidote quantity in two forms (N-009) | All doses UNVERIFIED | [!] dose hold; obstetric clinical review required | CRQ-011 |
| S-12 | HIGH | womens-health: reproductive-endocrinology/menstrual-disorders, gynecology/ovarian-conditions, menopause-medicine, urogynecology | TXA, NSAIDs, norethisterone, MPA, letrozole, clomiphene, spironolactone, HRT, SSRIs/SNRIs, botulinum toxin doses | No source per dose (U-6) | All UNVERIFIED | [!] dose hold; route per file | CRQ-012 |
| S-13 | HIGH | womens-health: womens-mental-health/README.md | Lithium prophylaxis from 34 weeks; citalopram and PPHN with risk figures | "Austin 2016" cited without source | UNVERIFIED | [!] route to perinatal psychiatry review | CRQ-013 |
| S-14 | MEDIUM | pediatric-health: well-child-visits | Universal dyslipidaemia screening at 4 years; M-CHAT required at 18 months | Marked "verify" by Phase 1 | UNVERIFIED | Route | CRQ-014 |
| S-15 | MEDIUM | pediatric-health: child-safety-reference | Sunscreen: none on newborns; SPF over 6 months | Marked "verify" | UNVERIFIED | Route | CRQ-015 |
| S-16 | MEDIUM | pediatric-health: translations de and ko feeding-volume tables | ml per feed by age; ko "no plain water under 6 months" | Marked "verify"; ko hyponatraemia warning is consistent with common guidance per Phase 1 | UNVERIFIED | Route | CRQ-016 |
| S-17 | MEDIUM | pediatric-health: translations (ja) two-month vaccine list | PCV13 or PCV15, Hib, HB, rotavirus | Not checked against current Japanese schedule | UNVERIFIED | [!] owner to confirm the national schedule | CRQ-017 |

## Source check attempts for this audit (this session)

Each attempt is recorded with its exact result. No attempt is retried more than once. The full list is in research/sources/SOURCE_REGISTER.md section 2.

- healthychildren.org (AAP): WebFetch returned `getaddrinfo ENOTFOUND www.healthychildren.org`. Not retried. Owner must allow the host.
- icd.who.int and other WHO and official hosts: curl returned HTTP 000 (no response). cdc.gov: curl returned `CONNECT tunnel failed, response 403` from the session proxy; this is a policy denial and was not retried.

## Summary counts

- Items: 17 (CRITICAL 4, HIGH 9, MEDIUM 4)
- Additional proposed candidates from the Phase 1 line read: 15 (S-18 to S-29, S-31 to S-33; CRITICAL 1 proposed, HIGH 11, MEDIUM 3). Not yet numbered by the owner.
- Source status: 17 UNVERIFIED; 0 verified; 0 corrected with a source
- Clinical correction approved: 0 (no reviewer assigned)

## 2. Additions from the Phase 1 line-by-line read (proposed; owner to confirm numbering)

Source: research/audit/PHASE1_STRUCTURE_SCAN_READ.md sections 10-18. Every row is UNVERIFIED (no source retrieved). Rows are candidates for the register; the numbering S-18 onward is a proposal, not a decision. CRQ links point to research/governance/CLINICAL_REVIEW_QUEUE.md.

| ID | Severity | File (section of read) | What the text says | Internal or cross-file evidence | Source status | Recommendation | CRQ |
|---|---|---|---|---|---|---|---|
| S-18 | HIGH | pediatric-health translations de L546, ko L524 (reflux) | Raise the head of the cot and put a support under the bed legs for infant reflux | en L217 flat, level surface; ja L57 and L299 flat for sleep | UNVERIFIED | Route; remove incline wording pending source | CRQ-023 |
| S-19 | HIGH | translations fil L398, ja L574 (constipation) | Oiled cotton-bud rectal stimulation for infant constipation (ja: 1-2 cm insertion) | not in en or de | UNVERIFIED | Remove or route to clinical review | CRQ-025 |
| S-20 | CRITICAL (proposed) | translations ko L168, ja L270, de L94 vs L165 | Sports drink (Pocari Sweat) named as ORS for infants; ja says sports drinks unsuitable in the same paragraph; ORS age absent in de L94 and ja L270, 6 months in de L165, fil L195, ko L168 | within-file conflict in ja and de | UNVERIFIED | Hold the ORS text until the product and age are sourced | CRQ-022 |
| S-21 | HIGH | translations de L576, ko L554 (choking) | "Heimlich" or "abdominal push" wording applied to infants | en L36-41 back blows and chest thrusts for infants | UNVERIFIED | Correct wording against source | CRQ-028 |
| S-22 | HIGH | translations de L192, fil L222, ko L193 (sleep, unresponsive infant) | CPR "if trained" only; no lay instruction | en CPR entries (child-safety L303-L311) not translated | UNVERIFIED | Owner decision on coverage; route | CRQ-029 |
| S-23 | MEDIUM | translations fil L279, ko L250 (two-month vaccines) | Hepatitis B listed twice (fil); DTaP listed twice (ko) at the same visit | ja L389-L393 has neither duplicate; S-4 and S-17 are the same class | UNVERIFIED | Route to immunisation review | CRQ-030 |
| S-24 | MEDIUM | translations ja L469 vs de L296, fil L328, ko L299 (EPDS) | EPDS cut-off 9 in ja, 10 elsewhere | en mental-health L54: 10 possible, 13 likely | UNVERIFIED | Confirm one cut-off from the instrument | CRQ-031 |
| S-25 | HIGH | translations fil L175 vs L180 (croup) | Stridor at rest: pediatrician or urgent care (L175) and ER (L180) | same entry | UNVERIFIED | One triage destination | CRQ-032 |
| S-26 | HIGH | translations fil L193 vs L201; ko L166 vs L174 (dehydration) | No urine for 8 hours: emergency and "see doctor" in the same entry | ja L276 emergency at 8 hours | UNVERIFIED | One urgency rule | CRQ-033 |
| S-27 | HIGH | pediatric-health child-safety-reference L30, L40, L130-L132, L180, L240, L291, L305, L315, L320 | Thresholds and sequences listed in section 14 of the read | L305 vs L315 vs L40 CPR sequence; L239 vs L240 carrier sleep; L130 fall height | UNVERIFIED | Each threshold to a source; route | CRQ-034 |
| S-28 | HIGH | translations de L9, L586; ko header 1588-1500; en limited to US number; fil and ja none | Poison-centre numbers with a Berlin number labelled nationwide; coverage differs by language | AT and CH not covered | UNVERIFIED | Owner decision on scope; verify numbers | CRQ-035 |
| S-29 | HIGH | womens-health womens-mental-health L49, L67, L135, L145, L212, L214 | No crisis pathway for suicidal ideation in perinatal depression; BMI 13-14 admission threshold; paroxetine first trimester; PMDD luteal dosing; fluoxetine 60 mg | urogynecology and menopause files for related claims | UNVERIFIED | Route to perinatal psychiatry review; owner decision on crisis wording | CRQ-036 |
| S-31 | MEDIUM | pediatric-health translations de L548 (reflux) | Ranitidine listed as an infant reflux option | market status not checked | UNVERIFIED | Check the drug record before any reuse | CRQ-045 |
| S-32 | HIGH | womens-health urogynecology L100, L163, L307-L318 (drug claims) | Duloxetine licensing and regulatory claims; botulinum doses; antibiotic prophylaxis doses and 6-12 month nitrofurantoin duration | S-12 class | UNVERIFIED | Dose hold; verify against labels | CRQ-026, CRQ-027 |
| S-33 | HIGH | pediatric-health child-safety-reference L291 and L320 (911 and AED age) | Seizure over 5 minutes and first-ever seizure as 911 criteria; AED pads under 8 years | fil and de seizure rule over 5 minutes (consistent) | UNVERIFIED | Route with S-27 | CRQ-034 |

Notes on this section:
- S-30 is not used: its content was merged into S-20 and S-28, and the number is left unused so the register does not renumber.
- No row here is a medical conclusion. "HIGH" and "CRITICAL" describe the consequence if the text is wrong, pending source review; they are proposals for the owner.
- Existing rows S-1 to S-17 are unchanged. S-16 and S-5 extend to four translations (see the audit read, sections 15-18 and CRQ-039 and CRQ-040).
