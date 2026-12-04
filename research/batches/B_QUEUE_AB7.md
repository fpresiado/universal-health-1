# B_QUEUE_AB7 - directive item (3): A-B.7, second authority for single-source claims in safety-priority records

Scope: the safety-priority folders in the directive (adolescent-paediatric, reproductive-maternal-neonatal, emergency-poisoning, emergency-injury, oncology, mental-health, immunology-allergy, palliative-care). At the start of this pass these folders held 300 single-source claims across 52 records.

## Method (strict)
1. Cross-check (cross2): each single-source claim was compared with the other sources already cited in the same record, using cached text. Threshold: word overlap of 0.6 or more. Each candidate was then read against the full claim text. A second authority counts only where the second page states the whole claim.
2. Wider search: each priority record's condition term was searched across cached pages read this session that the record does not cite (about 690 cached pages). Candidates at overlap 0.6 or more were again checked against the full claim text.
3. Where a candidate matched in full, the second source was added (source_ids updated, the "Single source" sentence replaced by a second-authority note). Otherwise the honest search statement stays.

## Second authorities added (3 claims, 2 records)
- med-cervical-cancer: cc-c1-preventable and cc-c2-burden now also cite src-who-hpv-cervical (WHO fact sheet "Human papillomavirus (HPV) and cervical cancer", https://www.who.int/news-room/fact-sheets/detail/human-papillomavirus-(hpv)-and-cervical-cancer, cache 469, read 2026-12-04). The fact sheet states that cervical cancer is largely preventable through HPV vaccination and regular screening, can be cured if detected early and treated promptly, and gives about 604 000 new cases and about 280 000 deaths in 2024.
- med-food-allergy: fa-c1-nhs-definition now also cites the MedlinePlus food allergy page already in the record (cache 581, read 2026-12-04), which states that the immune system mistakenly reacts to certain foods as if they were harmful.

## Candidates rejected (overlap met, full claim not stated)
- med-pancreatic-cancer pan-pm-esmo-2023-scope: the candidate is the 2025 Express Update title, which does not state the ESMO 2023 scope.
- med-bipolar-disorder bp-c2-mood: the WHO sentence states the mental health condition and mood swings, but not that the main symptom is mood change.
- med-eating-disorders ed-c3-recovery: the NICE sentence is about people being affected at any weight; the claim is about recovery.
- med-gestational-diabetes gdm-c6-risk-assessment: the NICE NG201 sentence refers to NG3 risk assessment; the claim is about NG3 itself.
- med-schizophrenia scz-c3-lifestyle and scz-c5-metabolic: the candidates are NICE CG185 sentences about bipolar disorder; the claims cite CG178.
- med-tobacco-use tob-c2-scope: the NICE PH55 sentence is about oral disease; the claim is about the NG209 scope.
- med-food-allergy fa-c3 and fa-c4: the MedlinePlus sentences concern symptom timing and multiple allergies, not intolerance or severity.

## Status and what remains
- 297 single-source claims remain in the priority folders. Each keeps its honest second-authority search statement (search for the record's topic: NICE, WHO, CDC probe, MedlinePlus search blocked with curl 56 and CONNECT 403, as already recorded in each record).
- Clearing the rest needs a new allowed-host page per condition (for example NHS, MedlinePlus or NICE chapters for each topic) that states each claim in full. Most conditions have no such page cached, and the wider search found none for about half the records (the "candidate pages=0" records in the search output). This is recorded as an external-access limit, not a claim of completion.

## Checks
- Validator (copy of research/records, tools/validate_records.py): Records inspected: 201 (no errors).
- Claim checker (check_claims.py): SUMMARY claims checked=1237 claims with hits=0.
