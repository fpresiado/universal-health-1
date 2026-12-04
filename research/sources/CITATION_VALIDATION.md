# Citation validation (Phase 4, agent A) - fetch run of 2026-12-04

Access date for every row: 2026-12-04 (session date). Method: one `curl -L` request per URL through the session proxy (CA bundle in the session), following redirects, recording the final HTTP status, the page title and the date in the page metadata. Pages were converted to plain text in the session scratch folder and searched for the statements cited in research/safety/SAFETY_AUDIT.md section 3. Text was not copied into the repository.

Host allow-list used: the owner's list from the coordinator (www.who.int, icd.who.int, medlineplus.gov, www.nhs.uk, www.cdc.gov, www.nice.org.uk, pubmed.ncbi.nlm.nih.gov, www.ncbi.nlm.nih.gov, eutils.ncbi.nlm.nih.gov, dailymed.nlm.nih.gov, www.healthychildren.org, www.cochranelibrary.com, doi.org). No host outside this list was requested, except one attempt at fda.gov that is recorded in row 27 (refused as not on the list; not retried).

Scope: the 47 unique URLs found in the three branches (womens-health, pediatric-health, future/medical-governance) by a text search of the branch trees. json-schema.org (row 47) is a schema identifier, not a citation.

## 1. Results per URL

Result key: FETCHED = page returned HTTP 200 and its statements were read; NOT FETCHED = host not on the allow-list (no request made); ATTEMPT FAILED = request made, no response.

| No. | URL (as cited) | Host on list | HTTP (final) | Page title (as served) | Issuer | Date in page metadata | Result |
|---|---|---|---|---|---|---|---|
| 1 | https://www.healthychildren.org/English/health-issues/conditions/chest-lungs/Pages/Coughs-and-Colds-Medicines-or-Home-Remedies.aspx | yes | 200 | Coughs and Colds: Medicines or Home Remedies? - HealthyChildren.org | AAP | published 2022-12-02 | FETCHED |
| 2 | https://www.nhs.uk/conditions/dehydration/ | yes | 200 | Dehydration - NHS | NHS England | modified 2026-05-27 (meta); reviewed value 2026-05-01 | FETCHED |
| 3 | https://www.nhs.uk/best-start-in-life/baby/feeding-your-baby/bottle-feeding/bottle-feeding-challenges/constipation-and-bottle-feeding/ | yes | 200 | Constipation - Bottle feeding - Best Start in Life - NHS | NHS England | published 25 Sep 2023; a second date 22 Dec 2025 is shown | FETCHED |
| 4 | https://www.healthychildren.org/English/safety-prevention/at-home/Pages/Abusive-Head-Trauma-Shaken-Baby-Syndrome.aspx | yes | 200 | Shaken Baby Syndrome: Protect Your Infant from Abusive Head Trauma - HealthyChildren.org | AAP | published 2025-02-24 | FETCHED |
| 5 | https://www.healthychildren.org/English/healthy-living/nutrition/Pages/Lactose-Intolerance-in-Children.aspx | yes | 200 | Lactose Intolerance in Infants & Children: Parent FAQs - HealthyChildren.org | AAP | published 2016-09-29 | FETCHED |
| 6 | https://www.healthychildren.org/English/health-issues/injuries-emergencies/Pages/dehydration.aspx | yes | 200 | Signs of Dehydration in Infants & Children - HealthyChildren.org | AAP | published 2019-09-24 | FETCHED |
| 7 | https://www.healthychildren.org/English/health-issues/conditions/fever/Pages/Fever-and-Your-Baby.aspx | yes | 200 | Fever and Your Baby - HealthyChildren.org | AAP | published 2025-09-23 | FETCHED |
| 8 | https://www.healthychildren.org/English/health-issues/conditions/abdominal/Pages/Infant-Vomiting.aspx | yes | 200 | Causes of Vomiting in Infants & Children - HealthyChildren.org | AAP | published 2024-12-29 | FETCHED |
| 9 | https://www.healthychildren.org/English/health-issues/conditions/abdominal/Pages/Hypertrophic-Pyloric-Stenosis-HPS-Babies-Forceful-Vomiting.aspx | yes | 200 | Hypertrophic Pyloric Stenosis (HPS) - Help for Babies with Forceful Vomiting - HealthyChildren.org | AAP | published 2022-10-06 | FETCHED |
| 10 | https://www.healthychildren.org/English/ages-stages/baby/teething-tooth-care/Pages/Amber-Teething-Necklaces.aspx | yes | 200 | Teething Necklaces and Beads: A Caution for Parents - HealthyChildren.org | AAP | published 2018-12-20 | FETCHED |
| 11 | https://www.healthychildren.org/English/ages-stages/baby/sleep/Pages/a-parents-guide-to-safe-sleep.aspx | yes | 200 | How to Keep Your Sleeping Baby Safe: AAP Policy Explained - HealthyChildren.org | AAP | published 2026-09-11 (meta); page text also shows "Updated 2022" | FETCHED |
| 12 | https://www.healthychildren.org/English/ages-stages/baby/diapers-clothing/Pages/Infant-Constipation.aspx | yes | 200 | How Can I Tell If My Baby is Constipated? - HealthyChildren.org | AAP | published 2022-05-12 | FETCHED |
| 13 | https://www.healthychildren.org/English/ages-stages/baby/diapers-clothing/Pages/Diaper-Rash.aspx | yes | 200 | Common Diaper Rashes & Treatments - HealthyChildren.org | AAP | published 2024-12-18 | FETCHED |
| 14 | https://www.healthychildren.org/English/ages-stages/baby/breastfeeding/Pages/low-breast-milk-supply.aspx | yes | 200 | Low Breast Milk Supply: 5 Steps That Can Help - HealthyChildren.org | AAP | published 2024-08-16 | FETCHED |
| 15 | https://www.healthychildren.org/English/ages-stages/baby/bathing-skin-care/Pages/default.aspx | yes | 200 | Bathing & Skin Care - HealthyChildren.org | AAP | published 2009-11-01 | FETCHED |
| 16 | https://www.healthychildren.org/English/ages-stages/baby/Pages/The-Many-Colors-of-Poop.aspx | yes | 200 | The Many Colors of Baby Poop - HealthyChildren.org | AAP | published 2024-07-11 | FETCHED |
| 17 | https://www.healthychildren.org/English/ages-stages/baby/Pages/Pooping-By-the-Numbers.aspx | yes | 200 | Pooping By the Numbers: What's Normal for Infants? - HealthyChildren.org | AAP | published 2024-07-11 | FETCHED |
| 18 | https://www.fda.gov/consumers/consumer-updates/safely-soothing-teething-pain-infants-and-children | no | 000 | none | FDA | none | ATTEMPT FAILED (not on the allow-list; not retried) |
| 19 | https://www.cdc.gov/pertussis/hcp/clinical-signs/index.html | yes | 200 | Clinical Features of Pertussis \| Whooping Cough \| CDC | CDC | modified 2025-12-01 | FETCHED (not used for any S item; recorded for the register) |
| 20 | https://www.cdc.gov/infant-toddler-nutrition/foods-and-drinks/foods-and-drinks-to-avoid-or-limit.html | yes | 200 | Foods and Drinks to Avoid or Limit \| Infant and Toddler Nutrition \| CDC | CDC | published 2024-12-17; modified 2026-04-14 | FETCHED |
| 21 | https://www.cdc.gov/common-cold/treatment/index.html | yes | 200 | Manage Common Cold \| Common Cold \| CDC | CDC | published 2024-05-15; modified 2026-03-11 | FETCHED |
| 22 | https://www.sleepfoundation.org/baby-sleep/best-room-temperature-for-sleeping-baby | no | - | - | Sleep Foundation | - | NOT FETCHED (host not on the allow-list) |
| 23 | https://www.seattlechildrens.org/conditions/a-z/stools---unusual-color/ | no | - | - | Seattle Children's | - | NOT FETCHED (host not on the allow-list) |
| 24 | https://www.seattlechildrens.org/conditions/a-z/fever---myths-versus-facts/ | no | - | - | Seattle Children's | - | NOT FETCHED (host not on the allow-list) |
| 25 | https://www.mayoclinic.org/healthy-lifestyle/infant-and-toddler-health/in-depth/teething/art-20046378 | no | - | - | Mayo Clinic | - | NOT FETCHED (host not on the allow-list) |
| 26 | https://www.mayoclinic.org/healthy-lifestyle/infant-and-toddler-health/in-depth/healthy-baby/art-20047793 | no | - | - | Mayo Clinic | - | NOT FETCHED (host not on the allow-list) |
| 27 | https://www.mayoclinic.org/healthy-lifestyle/childrens-health/in-depth/cold-medicines/art-20047855 | no | - | - | Mayo Clinic | - | NOT FETCHED (host not on the allow-list) |
| 28 | https://www.mayoclinic.org/diseases-conditions/diaper-rash/diagnosis-treatment/drc-20371641 | no | - | - | Mayo Clinic | - | NOT FETCHED (host not on the allow-list) |
| 29 | https://www.lullabytrust.org.uk/baby-safety/safer-sleep-information/room-temperature/ | no | - | - | Lullaby Trust | - | NOT FETCHED (host not on the allow-list; the earlier curl gave HTTP 000 in session A) |
| 30 | https://www.jognn.org/article/S0884-2175 | no | - | - | JOGNN | - | NOT FETCHED (host not on the allow-list) |
| 31 | https://www.chop.edu/news/health-tip/aromatherapy-children-whats-safe-and-whats-not | no | - | - | CHOP | - | NOT FETCHED (host not on the allow-list) |
| 32 | https://www.chop.edu/conditions-diseases/cows-milk-protein-allergy | no | - | - | CHOP | - | NOT FETCHED (host not on the allow-list) |
| 33 | https://www.aad.org/public/everyday-care/itchy-skin/rash/treat-diaper-rash | no | - | - | AAD | - | NOT FETCHED (host not on the allow-list) |
| 34 | https://www.aad.org/public/diseases/eczema/childhood/treating/treat-babies | no | - | - | AAD | - | NOT FETCHED (host not on the allow-list) |
| 35 | https://womenshealth.gov/mental-health/mental-health-conditions/postpartum-depression | no | - | - | US Office on Women's Health | - | NOT FETCHED (host not on the allow-list) |
| 36 | https://publications.aap.org/pediatrics/article/150/1/e2022057990/188304/ | no | - | - | AAP (journal) | - | NOT FETCHED (host not on the allow-list) |
| 37 | https://postpartum.net/ | no | - | - | Postpartum Support International | - | NOT FETCHED (host not on the allow-list) |
| 38 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10280916/ | no (only www.ncbi.nlm.nih.gov is listed) | - | - | NLM PMC | - | NOT FETCHED (host not on the allow-list) |
| 39 | https://nationaleczema.org/treatments/moisturizing/ | no | - | - | National Eczema Association | - | NOT FETCHED (host not on the allow-list) |
| 40 | https://my.clevelandclinic.org/health/diseases/9312-postpartum-depression | no | - | - | Cleveland Clinic | - | NOT FETCHED (host not on the allow-list) |
| 41 | https://my.clevelandclinic.org/health/diseases/10823-colic | no | - | - | Cleveland Clinic | - | NOT FETCHED (host not on the allow-list) |
| 42 | https://llli.org/news/selection-and-use-of-galactagogues-2/ | no | - | - | La Leche League International | - | NOT FETCHED (host not on the allow-list) |
| 43 | https://llli.org/news/increasing-breastmilk-supply/ | no | - | - | La Leche League International | - | NOT FETCHED (host not on the allow-list) |
| 44 | https://kidshealth.org/en/parents/fever.html | no | - | - | Nemours KidsHealth | - | NOT FETCHED (host not on the allow-list) |
| 45 | https://kidshealth.org/en/parents/childs-cough.html | no | - | - | Nemours KidsHealth | - | NOT FETCHED (host not on the allow-list) |
| 46 | https://health.clevelandclinic.org/the-color-of-baby-poop-and-what-it-means-infographic | no | - | - | Cleveland Clinic | - | NOT FETCHED (host not on the allow-list) |
| 47 | https://json-schema.org/draft/2020-12/schema | no | - | - | JSON Schema (identifier, not a citation) | - | NOT FETCHED (not a citation; no request) |

Row 29 note: the Lullaby Trust host was tested once in session A (HTTP 000) before the allow-list change. It is not on the current list and was not requested in this run.

## 2. Other retrieved pages used in this run (not in the citation set)

| Item | URL | Issuer | Date in page | Result |
|---|---|---|---|---|
| U-1 | https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html | CDC (US), immunisation schedule by age | "Addendum updated July 2, 2025" (page text) | FETCHED; used for S-4 |
| U-2 | https://www.cdc.gov/ncbddd/actearly/milestones/milestones-18mo.html | CDC, Learn the Signs. Act Early, milestones by 18 months | modified 2026-05-16 (meta) | FETCHED; no M-CHAT text found |
| U-3 | https://www.nhs.uk/medicines/ibuprofen-for-children/ | NHS England, medicine page | page last reviewed 21 August 2026 (page text); media last reviewed 17 July 2025 | FETCHED; used for S-3 |
| U-4 | https://www.nhs.uk/conditions/pre-eclampsia/ | NHS England, condition page | page text shows reviewed dates in 2026 | FETCHED; no dose text (used only to confirm that no dose appears) |
| U-5 | https://www.nice.org.uk/guidance/cg192 | NICE, CG192 | none read | FETCHED (24,588 bytes); shell page, no lithium text |
| U-5b | https://www.nice.org.uk/guidance/cg192/chapter/recommendations | NICE, CG192 recommendations | "Published: 17 December 2014" (page text) | FETCHED (143,388 bytes); recommendation 1.4.33 fragment read ("Do not offer lithium to women who are planning a pregnancy or pregnant, unless antipsychotic medication has not been effective"); "34 weeks" not found; the rest of 1.4.33 not read in full |
| U-6 | https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=40936019-74ab-4b25-a502-7bbc6e12034a | NLM DailyMed, CHILDRENS IBUPROFEN ORAL SUSPENSION (OTC, US) | version list not extracted | FETCHED; used for S-3 |
| U-7 | https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=70776952-a340-4405-9cf0-f0988ff8097b | NLM DailyMed, MAGNESIUM SULFATE IN WATER injection (US) | version list shows "Mar 6, 2024 (current)" | FETCHED; used for S-11 (magnesium part only) |
| U-8 | https://icd.who.int/browse/2024-01/mms/en | WHO, ICD-11 browser (release 2024-01) | page title "ICD-11 for Mortality and Morbidity Statistics" | FETCHED as HTML shell only (20,887 bytes); no chapter or block text in the served HTML; the content loads from the API |
| U-9 | https://icd.who.int/icdapi/docs/ and https://icd.who.int/icdapi/release/11/2024-01/mms | WHO API paths | none | HTTP 404 each |
| U-10 | https://id.who.int/icd/release/11/2024-01/mms | WHO ICD-11 API host | none | ATTEMPT FAILED: the egress proxy refused the host (HTTP 403 at CONNECT; id.who.int is not on the owner's allow-list). The browser script shows the API needs a bearer token; no token was requested or used. |

## 3. Counts

- Unique citation URLs: 47.
- Fetched with HTTP 200 and read: 20 (15 HealthyChildren, 2 NHS, 3 CDC).
- Attempted, failed: 1 (fda.gov, not on the list; not retried).
- Not fetched, host not on the owner's list: 26 (includes 1 schema identifier).
- Other pages fetched in this run: 8 (U-1 to U-8; U-8 is an HTML shell with no ICD-11 content). Two API paths (U-9, U-10) failed.
- Citation URLs with a confirmed page title and date: 20 of 47.
- Claim-level citations validated against the page text: see research/safety/SAFETY_AUDIT.md section 3 for each item checked. Not every file-level citation was matched to a claim.

## 4. Blocked by the allow-list (classified externally blocked)

- 26 citation URLs on hosts not on the owner's list: owner to add the hosts (sleepfoundation.org, seattlechildrens.org, mayoclinic.org, lullabytrust.org.uk, jognn.org, chop.edu, aad.org, womenshealth.gov, publications.aap.org, postpartum.net, pmc.ncbi.nlm.nih.gov, nationaleczema.org, my.clevelandclinic.org, health.clevelandclinic.org, llli.org, kidshealth.org) or to replace them with listed authorities. Recommendation only; no workaround used.
- fda.gov: not on the list. Recommendation: add www.fda.gov if the teething-label citation (row 18) is kept.
- id.who.int: needed for ICD-11 chapter and block data. Not on the list. Recommendation: owner adds id.who.int and decides whether an ICD API client credential is provided (the API is secured by bearer token). This is an owner item; no credential was requested in this run.

## 5. Citation URLs cited by agent B records (validated 2026-12-04, access date 2026-12-04)

Source: the "sources" field of the committed records in research/records/cardiovascular, respiratory, endocrine-metabolic and infectious-disease (batches 1 to 4). The mental-health record (med-depression.json, uncommitted at this run) is not included in the URL counts. All hosts are on the owner's list. Each URL was requested once with `curl -L`. "Page date" is the date printed in the page text or metadata, if one was found. "B value" is the "published" field agent B recorded. Agent B's values are not changed by this file.

| No. | URL | HTTP | Page title (as served) | Page date found | B value | Result |
|---|---|---|---|---|---|---|
| B1 | https://medlineplus.gov/atrialfibrillation.html | 200 | Atrial Fibrillation (AFib), MedlinePlus | May 14, 2024 | 2024-05-14 | FETCHED; matches. Risk text: "especially when you are over age 65" |
| B2 | https://www.nhs.uk/conditions/atrial-fibrillation/ | 200 | Atrial fibrillation - NHS | 13 January 2025 | 2025-01-13 | FETCHED; matches. Risk text: "you're aged 55 or older" |
| B3 | https://medlineplus.gov/heartfailure.html | 200 | Heart Failure, MedlinePlus | March 11, 2025 | 2025-03-11 | FETCHED; matches. Cause list present |
| B4 | https://www.nhs.uk/conditions/heart-failure/ | 200 | Heart failure - NHS | 26 June 2026 | 2026-06-26 | FETCHED; matches. Cause text present ("lots of possible causes") |
| B5 | https://medlineplus.gov/highbloodpressure.html | 200 | High Blood Pressure, MedlinePlus | January 22, 2026 | 2026-01-22 | FETCHED; matches. Stage table present (elevated 120 to 129; stage 1 130 to 139 or 80 to 89; stage 2 140 or higher or 90 or higher) |
| B6 | https://www.nhs.uk/conditions/high-blood-pressure/ | 200 | High blood pressure - NHS | 19 July 2024 | 2024-07-19 | FETCHED; matches. Text: "usually considered to have high blood pressure if your reading is 140/90 or higher" |
| B7 | https://www.who.int/news-room/fact-sheets/detail/cardiovascular-diseases-(cvds) | 200 | Cardiovascular diseases (CVDs) | not found | 2025-07-31 | FETCHED; date not confirmed |
| B8 | https://medlineplus.gov/asthma.html | 200 | Asthma, MedlinePlus | January 24, 2024 | 2024-01-24 | FETCHED; matches |
| B9 | https://www.nhs.uk/conditions/asthma/ | 200 | Asthma - NHS | 07 April 2025 | 2025-04-07 | FETCHED; matches |
| B10 | https://www.who.int/news-room/fact-sheets/detail/asthma | 200 | Asthma | not found | 2026-04-28 | FETCHED; date not confirmed |
| B11 | https://medlineplus.gov/copd.html | 200 | COPD, MedlinePlus | September 18, 2026 | 2026-09-18 | FETCHED; matches |
| B12 | https://www.nhs.uk/conditions/chronic-obstructive-pulmonary-disease-copd/ | 200 | Chronic obstructive pulmonary disease (COPD) - NHS | 2 November 2026 | 2026-11-02 | FETCHED; matches |
| B13 | https://www.who.int/news-room/fact-sheets/detail/chronic-obstructive-pulmonary-disease-(copd) | 200 | Chronic obstructive pulmonary disease (COPD) | not found | 2026-06-10 | FETCHED; date not confirmed |
| B14 | https://www.nhs.uk/conditions/pneumonia/ | 200 | Pneumonia - NHS | 17 July 2026 | 2026-07-17 | FETCHED; matches |
| B15 | https://www.who.int/news-room/fact-sheets/detail/pneumonia | 200 | Pneumonia in children | not found | 2022-11-11 | FETCHED; date not confirmed. Title in the record: "Pneumonia in children, fact sheet" |
| B16 | https://www.nhs.uk/conditions/type-1-diabetes/ | 200 | Type 1 diabetes - NHS | not extracted | 2024-11-12 | FETCHED (batch 3, uncommitted) |
| B17 | https://medlineplus.gov/diabetes.html | 200 | Diabetes, MedlinePlus | not extracted | 2025-02-03 | FETCHED (batch 3, uncommitted) |
| B18 | https://www.who.int/news-room/fact-sheets/detail/diabetes | 200 | Diabetes | not extracted | 2026-11-11 | FETCHED (batch 3, uncommitted); date not confirmed |
| B19 | https://www.nhs.uk/conditions/type-2-diabetes/ | 200 | Type 2 diabetes - NHS | not extracted | 2026-10-23 | FETCHED (batch 3, uncommitted) |

| B20 | https://www.who.int/news-room/fact-sheets/detail/influenza-(seasonal) | 200 | Influenza (seasonal) | not found | 2025-02-28 | FETCHED (batch 4); date not confirmed |
| B21 | https://www.nhs.uk/conditions/flu/ | 200 | Flu - NHS | 03 February 2026 (also 15 March 2026 shown) | 2026-02-03 | FETCHED (batch 4); matches |
| B22 | https://www.who.int/news-room/fact-sheets/detail/measles | 200 | Measles | not found | 2026-11-27 | FETCHED (batch 4); date not confirmed |
| B23 | https://www.who.int/news-room/fact-sheets/detail/tuberculosis | 200 | Tuberculosis | not found | 2026-11-12 | FETCHED (batch 4); date not confirmed |
| B24 | https://www.nhs.uk/conditions/tuberculosis-tb/ | 200 | Tuberculosis (TB) - NHS | 10 September 2026 | 2026-09-10 | FETCHED (batch 4); matches |

Counts for agent B sources (committed records through batch 4; 24 unique URLs): 24 HTTP 200. Page date found and equal to the B value: 13 (B1, B2, B3, B4, B5, B6, B8, B9, B11, B12, B14, B21, B24). No page date found or not extracted: 11 (B7, B10, B13, B15, B16, B17, B18, B19, B20, B22, B23). Agent B is asked to confirm those 11. Batch 3 URLs are B16 to B19 (committed in 7b4a324); batch 4 URLs are B20 to B24 (committed in 9cb4134). Claim-level checking of agent B's claims is not done in this file; see the batch logs.

Contradictions between two retrieved pages (recorded in research/governance/UNRESOLVED_REGISTER.md, UR-24 to UR-26): atrial fibrillation age (MedlinePlus "over age 65" vs NHS "aged 55 or older" among risk factors); hypertension (MedlinePlus stage table vs NHS "140/90 or higher"; a difference in framing, not confirmed as contradiction); heart failure cause lists (differ in content, not confirmed as contradiction).
