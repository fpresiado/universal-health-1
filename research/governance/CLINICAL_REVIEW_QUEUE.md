# Clinical review queue (agent A)

Reviewer status for every entry: NONE ASSIGNED. Nothing in this queue is clinically approved, reviewed or corrected. An entry is a request for a qualified person to check a specific claim. The worker does not decide clinical status.

Each entry states the claim as it appears, the internal conflict (if any), the source status, and the question for the reviewer.

| CRQ | Claim (file, branch) | Safety finding | Question for reviewer | Source status | Reviewer | Status |
|---|---|---|---|---|---|---|
| CRQ-001 | Juice (apple, pear, prune) for babies over about 1 month (pediatric-health constipation.md) | S-1 CRITICAL | Is any juice recommended under 12 months in the target jurisdiction? | UNVERIFIED | none | queued |
| CRQ-002 | Eucalyptus oil "outside the clothing" (natural-remedies, fil) | S-2 CRITICAL | Is any essential oil acceptable near infants? | UNVERIFIED | none | queued |
| CRQ-003 | Ibuprofen from 3 months (fever, de) vs 6 months (en fever and teething) | S-3 CRITICAL | Which age limit applies by jurisdiction and date? | UNVERIFIED | none | queued |
| CRQ-004 | Routine immunisation schedule omitting HPV, MenACWY, Tdap, infant RSV; COVID-19 rules; stamp VERIFIED 2026-05-11 against 2024-2025 schedule | S-4 CRITICAL | Which current national schedule applies, by jurisdiction and date? | UNVERIFIED | none | queued |
| CRQ-005 | Safe-sleep room temperature table 70-72 F "AAP recommended" vs 68-72 F note; TOG rows TODO | S-5 HIGH | Which temperature range and TOG rule apply? | UNVERIFIED | none | queued |
| CRQ-006 | "Fevers do NOT cause brain damage (only above 108 F)" | S-6 HIGH | Is the claim supported at all? | UNVERIFIED | none | queued |
| CRQ-007 | "Any fever under 3 months = call 911" | S-7 HIGH | Which action applies for fever under 3 months? | UNVERIFIED | none | queued |
| CRQ-008 | OTC cough and cold age limit: 4 years (en) vs 6 years (de, fil, ko) | S-8 HIGH | Which age limit applies by jurisdiction and date? | UNVERIFIED | none | queued |
| CRQ-009 | Wet diapers threshold: 6 a day (en) vs fewer than 4 (fil) | S-9 HIGH | Which threshold applies? | UNVERIFIED | none | queued |
| CRQ-010 | Honey 2-5 mL from age 1 | S-10 HIGH | Is a dose appropriate, and by what authority? | UNVERIFIED | none | queued |
| CRQ-011 | Obstetric drug doses (MgSO4, labetalol, dexamethasone, aspirin, calcium gluconate antidote in two forms) | S-11 HIGH | Doses by jurisdiction and date; resolve the antidote wording | UNVERIFIED | none | queued |
| CRQ-012 | Gynaecology and menopause drug doses (TXA, NSAIDs, norethisterone, MPA, letrozole, clomiphene, spironolactone, HRT, SSRIs/SNRIs, botulinum toxin) | S-12 HIGH | Doses by jurisdiction and date | UNVERIFIED | none | queued |
| CRQ-013 | Lithium prophylaxis from 34 weeks; citalopram and PPHN | S-13 HIGH | Clinical accuracy of timing and risk statements | UNVERIFIED | none | queued |
| CRQ-014 | Dyslipidaemia screening at 4 years; M-CHAT at 18 months required | S-14 MEDIUM | Which screening rule applies? | UNVERIFIED | none | queued |
| CRQ-015 | Sunscreen rule: none on newborns, SPF over 6 months | S-15 MEDIUM | Which rule applies? | UNVERIFIED | none | queued |
| CRQ-016 | Feeding-volume tables (de, ko); no plain water under 6 months (ko) | S-16 MEDIUM | Volumes and water rule by jurisdiction | UNVERIFIED | none | queued |
| CRQ-017 | Japanese two-month vaccine list (PCV13 or PCV15, Hib, HB, rotavirus) | S-17 MEDIUM | Current national schedule | UNVERIFIED | none | queued |
| CRQ-018 | EPDS "reverse-scored" label for items 1 and 2 vs option mapping (womens-health perinatal-screening-epds) | C-13 | Scoring rule against the instrument source | UNVERIFIED | none | queued |
| CRQ-019 | Stool-colour Kasai window and "liver failure by age 2" (pediatric stool files) | C-12 | Claim accuracy | UNVERIFIED | none | queued |
| CRQ-020 | Endometriosis classification attribution ("FIGO/ASRM" header vs r-ASRM) | C-10 | Attribution accuracy | UNVERIFIED | none | queued |
| CRQ-021 | Cervical screening guideline citation (NICE NG12) | C-11 | Correct guideline | UNVERIFIED | none | queued |

## Queue rules

- An entry closes only when a named qualified reviewer records a decision with a date, and the decision cites a retrieved source. No such entry exists yet.
- Agent-drafted content must never be marked as clinically reviewed or physician-approved.
