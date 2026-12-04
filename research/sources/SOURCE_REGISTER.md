# Source register and citation validation (Phase 4, agent A)

Status of this register: no source has been retrieved in this session. Every entry is NOT RETRIEVED. No text, dose or threshold is recorded as sourced. Retrieval attempts are in section 2.

## 1. Sources named in the branches

Each source is named in the existing files. "Named in" uses the inventory row numbers in research/audit/PHASE1_INVENTORY.md.

| SR-ID | Source (as named in the files) | Issuer / type | Named in (files) | Status | Access attempt (section 2) |
|---|---|---|---|---|---|
| SR-01 | AAP HealthyChildren.org pages (safe sleep, feeding, constipation, teething) | AAP, patient education | pediatric-health (several rows) | NOT RETRIEVED | A-02 |
| SR-02 | AAP Bright Futures, 4th edition (2017) | AAP, well-child guidance | pediatric-health well-child | NOT RETRIEVED | A-02 |
| SR-03 | AAP Periodicity Schedule (2024) | AAP | pediatric-health well-child | NOT RETRIEVED | A-02 |
| SR-04 | AAP Red Book (2021 cited) | AAP, immunisation | pediatric-health immunization | NOT RETRIEVED; superseded per Phase 1 O-1 | A-02 |
| SR-05 | CDC immunisation schedule (2024-2025 cited) | CDC | pediatric-health immunization | NOT RETRIEVED | A-03 (cdc.gov, policy 403) |
| SR-06 | AAP safe sleep policy (2022 cited) | AAP | pediatric-health safe-sleep; womens-health intl-postpartum | NOT RETRIEVED | A-02 |
| SR-07 | NIAID 2010 food allergy guidance; LEAP 2015 with 2017 addendum; AAP 2019 allergen statement | NIAID / AAP | pediatric-health food allergy | NOT RETRIEVED | A-02 |
| SR-08 | NHS pages (cervical screening, pregnancy, infant care) | NHS England | womens-health cervical; pediatric-health | NOT RETRIEVED | A-04 |
| SR-09 | NICE NG12 (suspected cancer; cited for cervical screening, possible mis-citation N-008) | NICE | womens-health cervical | NOT RETRIEVED | A-04 |
| SR-10 | NICE NG73 (endometriosis; 2017, updated 2024) | NICE | womens-health endometriosis | NOT RETRIEVED | A-04 |
| SR-11 | NICE NG123 (urinary incontinence) | NICE | womens-health urogynecology | NOT RETRIEVED | A-04 |
| SR-12 | NICE CG192 (antenatal and postnatal mental health) | NICE | womens-health mental health | NOT RETRIEVED | A-04 |
| SR-13 | ACOG Practice Bulletin 114 (2010, reaffirmed 2022) | ACOG | womens-health endometriosis | NOT RETRIEVED | A-05 |
| SR-14 | ACOG Practice Bulletin 168 (2016, reaffirmed 2022) | ACOG | womens-health obstetrics | NOT RETRIEVED | A-05 |
| SR-15 | ESHRE endometriosis guidance (2022); ESHRE PCOS guidance (2023) | ESHRE | womens-health endometriosis; ovarian | NOT RETRIEVED | none (not in host list; see section 3) |
| SR-16 | ASCCP screening guidance | ASCCP | womens-health cervical | NOT RETRIEVED | none (see section 3) |
| SR-17 | FIGO staging (2014, 2018, 2021, 2023; PALM-COEIN) | FIGO | womens-health gyn-onc, uterine, menstrual | NOT RETRIEVED | none (see section 3) |
| SR-18 | ICD-11 (icd.who.int, release 2024-01 cited) | WHO | research/COVERAGE_CHECKLIST.md section B | NOT RETRIEVED | A-01 |
| SR-19 | FDA drug labels (ibuprofen, benzocaine, cough and cold OTC) | FDA | pediatric-health; womens-health | NOT RETRIEVED | A-06 |
| SR-20 | DailyMed drug labels | NLM | womens-health drug doses | NOT RETRIEVED | A-06 |
| SR-21 | MedlinePlus pages | NLM | multiple | NOT RETRIEVED | A-06 |
| SR-22 | Lullaby Trust (UK safe sleep) | charity | pediatric-health safe sleep | NOT RETRIEVED | A-02 |
| SR-23 | PMC, JOGNN, LLLI, CHOP, AAD, NEA, Mayo, Cleveland Clinic, Seattle Children's, KidsHealth (file-level URLs) | mixed | womens-health and pediatric-health | NOT RETRIEVED; not classed as authoritative | none |
| SR-24 | Red Book and Japanese immunisation schedule | JSP / MHLW | pediatric-health translations (ja) | NOT RETRIEVED | none (not named as host) |
| SR-25 | US crisis and poison-control lines (988, 1-833-852-6262, PSI 1-800-944-4773, Poison Control 1-800-222-1222, 741741) | US government and NGOs | womens-health postpartum, EPDS; pediatric | NOT VERIFIED (phone numbers not checked) | none |

## 2. Access attempts (this session, exact results)

A-01 icd.who.int (ICD-11). curl: HTTP 000. WebFetch earlier in the session: `getaddrinfo ENOTFOUND icd.who.int`.
A-02 AAP, Lullaby Trust, NIAID and similar (www.healthychildren.org; publications.aap.org; lullabytrust.org.uk). curl: HTTP 000. WebFetch healthychildren.org: `getaddrinfo ENOTFOUND www.healthychildren.org` (this session). The fetch tool's instruction is to stop trying more sites and to report the host as needing allow-listing.
A-03 cdc.gov. curl: `CONNECT tunnel failed, response 403` through the session proxy (policy denial; not retried).
A-04 nhs.uk and nice.org.uk. curl: HTTP 000.
A-05 acog.org. curl: HTTP 000.
A-06 fda.gov, dailymed, medlineplus. curl: HTTP 000.
A-07 who.int. curl: HTTP 000.

Blocking cause: the session's network does not resolve or reach these hosts, and one host is refused by the proxy policy. Workaround tried: each host once with curl and one WebFetch. No workaround for the policy denial is attempted, per the proxy guidance.

## 3. Hosts not tested

ESHRE, ASCCP and FIGO were not in the host list tried. They are recorded as not tested. Add to OWNER_QUESTIONS item 9 if the owner wants them.

## 4. Citation validation

- Claim-level source identifiers: none exist in womens-health or pediatric-health (PHASE1_FINDINGS U-6).
- File-level source lists: 23 source groups named (section 1). None has been retrieved, so none is validated.
- Result: 0 of 25 sources validated. 0 claim-level citations validated. Counts are for this register only.
