# Edinburgh Postnatal Depression Scale (EPDS)

> **Classification Authority:** Cox, Holden, Sagovsky 1987 (Br J Psychiatry); AAP guidance
> **Specialty:** Perinatal Psychiatry — screening instrument (public domain with attribution)

> **Provenance:** Exported from the GuardianNest app data files (`src/constants`) on 2026-10-16. Sources are those declared in the app file; they have **not** been independently re-verified against the primary source by a clinician. This is a screening tool, not a diagnosis. Treat as patient-education grade until clinician-reviewed. Not medical advice.

## Instructions shown to the patient

The following questions are about how you have been feeling recently. This is a standard postpartum wellness check — not a diagnosis. Please answer based on how you have felt in the past 7 days, not just today. There are no right or wrong answers. Your responses are private and confidential. 

If you are in crisis right now, please call or text 988 (Suicide & Crisis Lifeline) or text HOME to 741741 (Crisis Text Line). Emergency: call 911.

DISCLAIMER: This screening tool does not diagnose depression. A healthcare provider should review any concerns.

## Items

**1. I have been able to laugh and see the funny side of things.** (In the past 7 days:, reverse-scored)

- As much as I always could — 0
- Not quite so much now — 1
- Definitely not so much now — 2
- Not at all — 3

**2. I have looked forward with enjoyment to things.** (In the past 7 days:, reverse-scored)

- As much as I ever did — 0
- Rather less than I used to — 1
- Definitely less than I used to — 2
- Hardly at all — 3

**3. I have blamed myself unnecessarily when things went wrong.** (In the past 7 days:)

- No, never — 0
- Not very often — 1
- Yes, some of the time — 2
- Yes, most of the time — 3

**4. I have been anxious or worried for no good reason.** (In the past 7 days:)

- No, not at all — 0
- Hardly ever — 1
- Yes, sometimes — 2
- Yes, very often — 3

**5. I have felt scared or panicky for no very good reason.** (In the past 7 days:)

- No, not at all — 0
- No, not much — 1
- Yes, sometimes — 2
- Yes, quite a lot — 3

**6. Things have been getting on top of me.** (In the past 7 days:)

- No, I have been coping as well as ever — 0
- No, most of the time I have coped quite well — 1
- Yes, sometimes I have not been coping as well as usual — 2
- Yes, most of the time I have not been able to cope at all — 3

**7. I have been so unhappy that I have had difficulty sleeping.** (In the past 7 days:)

- No, not at all — 0
- Not very often — 1
- Yes, sometimes — 2
- Yes, most of the time — 3

**8. I have felt sad or miserable.** (In the past 7 days:)

- No, not at all — 0
- Not very often — 1
- Yes, quite often — 2
- Yes, most of the time — 3

**9. I have been so unhappy that I have been crying.** (In the past 7 days:)

- No, never — 0
- Only occasionally — 1
- Yes, quite often — 2
- Yes, most of the time — 3

**10. The thought of harming myself has occurred to me.** (In the past 7 days:, safety item)

- Never — 0
- Hardly ever — 1
- Sometimes — 2
- Yes, quite often — 3

## Scoring

Maximum score 30.

| Score range | Category | Suggested action |
|---|---|---|
| 0–9 | Low Risk | Standard check-in. Rescreen at 6 weeks postpartum. |
| 10–12 | Possible Depression | Recommend speaking with healthcare provider. |
| 13–30 | Probable Depression | Recommend urgent referral to a mental health provider. |

## Source attribution (verbatim from the data file's header comment)

```text
GuardianNest — Edinburgh Postnatal Depression Scale (EPDS)

Sources:
  - Cox JL, Holden JM, Sagovsky R. "Detection of postnatal depression. Development
    of the 10-item Edinburgh Postnatal Depression Scale." Br J Psychiatry.
    1987;150:782-786. doi:10.1192/bjp.150.6.782
  - The EPDS is in the public domain and freely reproducible for clinical/research use
    with attribution to Cox et al. 1987 and the Edinburgh Postnatal Depression Scale.
  - Screening thresholds: Gaynes BN, et al. "Perinatal depression: prevalence,
    screening accuracy, and screening outcomes." Evid Rep Technol Assess. 2005;(119):1-8.
  - AAP guidance: Earls MF; Committee on Psychosocial Aspects of Child and Family Health.
    "Incorporating recognition and management of perinatal and postpartum depression into
    pediatric practice." Pediatrics. 2010;126(5):1032-1039.

CRITICAL LEGAL & CLINICAL NOTICE:
  - The EPDS is a SCREENING TOOL only — it does NOT diagnose depression.
  - A score >= 10 suggests possible depression; >= 13 is a positive screen.
  - Question 10 (self-harm thoughts) ALWAYS requires immediate clinical follow-up
    regardless of total score.
  - GuardianNest MUST display: "If you are in crisis, call or text 988 (Suicide &
    Crisis Lifeline) or text HOME to 741741 (Crisis Text Line)."
  - NEVER store EPDS responses without explicit informed consent.
  - Response scoring: options 0–3 (some questions are reverse-scored — items 1 & 2).
    This implementation uses STANDARD scoring direction per Cox 1987.

Four Laws gate REQUIRED on all output derived from EPDS scores.
```
