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
| SR-18 | ICD-11 (www.who.int pages: classification page, fact sheet 10 Feb 2022, 2026 release item; full list not retrieved) | WHO | research/COVERAGE_CHECKLIST.md section B and G; research/sources/CITATION_VALIDATION.md section 8 | PARTIAL: four chapter names; full list EXTERNALLY BLOCKED | A-01 |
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

## 5. Retrieval update, 2026-12-04 (supersedes the NOT RETRIEVED status in section 1 where stated)

The owner added the host allow-list on 2026-12-04 (coordinator message). The register was re-run against it. Full per-URL results: research/sources/CITATION_VALIDATION.md.

| SR-ID | Status after this run | Evidence (CITATION_VALIDATION row or U-number) |
|---|---|---|
| SR-01 | RETRIEVED for 15 HealthyChildren pages (file-level citations). Claim-level use limited to what the page states. | rows 1, 4 to 17 |
| SR-02 | NOT RETRIEVED (Bright Futures not on the list or not located) | none |
| SR-03 | NOT RETRIEVED | none |
| SR-04 | NOT RETRIEVED (publications.aap.org not on the list) | row 36 not fetched |
| SR-05 | RETRIEVED: CDC child and adolescent schedule by age, addendum July 2, 2025 | U-1 |
| SR-06 | RETRIEVED as a secondary AAP page (policy explained, page modified 2026-09-11 in metadata). The AAP policy text itself not retrieved. | row 11 |
| SR-07 | NOT RETRIEVED | none |
| SR-08 | RETRIEVED in part: NHS dehydration, NHS constipation and bottle feeding, NHS ibuprofen for children, NHS pre-eclampsia (no dose text) | rows 2, 3; U-3; U-4 |
| SR-09 | NOT RETRIEVED (NICE NG12 not fetched) | none |
| SR-10 | NOT RETRIEVED | none |
| SR-11 | NOT RETRIEVED | none |
| SR-12 | ATTEMPTED: NICE CG192 page fetched; no lithium or antenatal drug text found in the fetched page | U-5 |
| SR-13 | NOT RETRIEVED (acog.org not on the list) | none |
| SR-14 | NOT RETRIEVED (acog.org not on the list) | none |
| SR-15 | NOT RETRIEVED (ESHRE host not on the list) | none |
| SR-16 | NOT RETRIEVED (ASCCP host not on the list) | none |
| SR-17 | NOT RETRIEVED (FIGO host not on the list) | none |
| SR-18 | ATTEMPTED: browser shell fetched (20,887 bytes, no chapter text); API host id.who.int refused by the proxy (not on the list); API needs a bearer token | U-8, U-9, U-10 |
| SR-19 | ATTEMPTED once: fda.gov not on the list (no response) | row 18 |
| SR-20 | RETRIEVED for two DailyMed labels (children's ibuprofen OTC; magnesium sulfate in water). Other drug labels not retrieved. | U-6; U-7 |
| SR-21 | NOT ANALYSED (medlineplus.gov preeclampsia page fetched with HTTP 200 but its content was not used) | none |
| SR-22 | NOT RETRIEVED (lullabytrust.org.uk not on the list) | row 29 not fetched |
| SR-23 | NOT RETRIEVED (hosts not on the list; not classed as authoritative) | rows 22 to 46 |
| SR-24 | BLOCKED: MHLW host not on the list; not requested | S-17 |
| SR-25 | NOT VERIFIED: US crisis and poison-control numbers not checked against a listed source | none |

Counts after this run: 25 entries. RETRIEVED (at least one page read and used): 5 (SR-01, SR-05, SR-06, SR-08, SR-20). ATTEMPTED without a usable source: 3 (SR-12, SR-18, SR-19). BLOCKED or NOT RETRIEVED: the remaining 17 (including SR-21, read but not analysed, and SR-24). Validated claim-level citations: 0 formal citations, because the source files give no claim-level identifiers (PHASE1_FINDINGS U-6). Statements checked against retrieved pages are listed in research/safety/SAFETY_AUDIT.md section 3.

## 6. Sources cited by agent B records (added 2026-12-04)

Agent B's source entries are integrated here by reference; the per-URL results are in research/sources/CITATION_VALIDATION.md section 5.

| Group | Sources | Status | Page date matches B value |
|---|---|---|---|
| B-SR-1 | MedlinePlus (atrial fibrillation, heart failure, high blood pressure, asthma, COPD, diabetes): 6 URLs | RETRIEVED, HTTP 200 | 5 of 6 (diabetes date not extracted) |
| B-SR-2 | NHS (atrial fibrillation, heart failure, high blood pressure, asthma, COPD, pneumonia, type 1 and type 2 diabetes, flu, tuberculosis): 10 URLs | RETRIEVED, HTTP 200 | 8 of 10 (type 1 and type 2 dates not extracted) |
| B-SR-3 | WHO fact sheets (cardiovascular diseases, asthma, COPD, pneumonia, diabetes, influenza, measles, tuberculosis): 8 URLs | RETRIEVED, HTTP 200 | 0 of 8 (no page date extracted) |

Batch 4 (infectious disease: influenza, measles, tuberculosis) adds 5 URLs (WHO and NHS), all HTTP 200; 2 page dates match (NHS flu, NHS tuberculosis).

Totals for section 6 (batches 1 to 4): 24 unique URLs, all HTTP 200; 13 page dates match B values; 11 not confirmed. Claim-level validation of agent B claims is not done here.

## 7. Second pass and agent B records through batch 15 (2026-12-04)

- Agent A citation URLs: 47. Read with HTTP 200 after the second pass: 26 (first pass 20; second pass 6). Replaced by allowed-host primary or topic-level pages: 17 of the remaining 21 (secondary hosts). UNVERIFIED with secondary citation kept: 3 (rows 30, 31, 42). Not read because of bot challenges: publications.aap.org and pmc.ncbi.nlm.nih.gov. womenshealth.gov refused by the proxy. See CITATION_VALIDATION section 6.
- Agent B records: 50 records, 323 claims, 104 unique URLs; all 104 requested; 90 HTTP 200 with the recorded date visible; 14 PubMed pages through E-utilities (titles match agent B's records; pubdates to be added by agent B, request A-B.1).
- Status change for SAFETY sources: SR-05 (CDC) and SR-08 (NHS), SR-20 (DailyMed) and the MHLW (SR-24) entry is now RETRIEVED (S-17 page read). ICD-11 (SR-18) remains NOT RETRIEVED (authentication required).

## 4. Full URL run, 2026-12-04 (all records at 9c8d908)

- The 328 unique URLs cited by the 170 records on the branch (Batch Q14 included) were each fetched on 2026-12-04. All 328 returned HTTP 200. None was a bot-challenge page.
- Page dates were visible on 326 of 328 pages. The two without a visible date are https://www.who.int/initiatives/who-global-centre-for-traditional-medicine and https://www.cdc.gov/ovarian-cancer/about/index.html; both are recorded as "not visible".
- Per-URL status, page date, body length and content hash are in research/sources/CITATION_VALIDATION.md, section 9.
- A source being retrievable does not mean every claim was checked against its text. Claim-level checks are in research/sources/ACCURACY_SAMPLES.md.
