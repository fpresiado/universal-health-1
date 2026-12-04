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
- Source status: 17 UNVERIFIED; 0 verified; 0 corrected with a source
- Clinical correction approved: 0 (no reviewer assigned)
