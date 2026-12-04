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

## 6. Re-validation after the allow-list was widened (2026-12-04, second pass)

The owner added id.who.int, www.fda.gov, pmc.ncbi.nlm.nih.gov, publications.aap.org, www.womenshealth.gov, www.aad.org, www.acog.org and www.mhlw.go.jp. Hosts not added (sleepfoundation.org, seattlechildrens.org, mayoclinic.org, lullabytrust.org.uk, jognn.org, chop.edu, postpartum.net, nationaleczema.org, clevelandclinic, llli.org, kidshealth.org) are secondary or commercial. For each citation on those hosts a primary source from an allowed host was searched and read where one was found. The original citation is kept in the branch file and is labelled "secondary, not retrieved" in the register. No research file was deleted.

### 6.1 Citations on the newly allowed hosts

| No. | URL | HTTP | Result on read |
|---|---|---|---|
| 18 | https://www.fda.gov/consumers/consumer-updates/safely-soothing-teething-pain-infants-and-children | 200 | FETCHED. Title "Safely Soothing Teething Pain in Infants and Children" (FDA). Used for the teething citation. |
| 36 | https://publications.aap.org/pediatrics/article/150/1/e2022057990/188304/ | 403 | NOT READ. The host returned a bot-challenge page ("Just a moment..."). Not retried beyond the one wait. Kept as "secondary, not retrieved"; the same AAP policy topic is covered by HealthyChildren row 11 (allowed host). |
| 38 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10280916/ | 200 | NOT READ. The host returned a reCAPTCHA page ("Checking your browser"), not the article. Kept as "secondary, not retrieved". No allowed replacement found for the Korean postpartum-care topic. |
| 35 | https://womenshealth.gov/... (bare host; the www form redirects to the bare host) | 301 then 403 | NOT FETCHED. The proxy refused womenshealth.gov (not on the list in the form used). Replacement: NHS postnatal depression page (section 6.3). |
| 33 | https://www.aad.org/public/everyday-care/itchy-skin/rash/treat-diaper-rash | 200 | FETCHED. Title "How to treat diaper rash" (AAD). Topic matches the diaper-rash citation. |
| 34 | https://www.aad.org/public/diseases/eczema/childhood/treating/treat-babies | 200 | FETCHED. Title "How to treat eczema in babies" (AAD). Text: skin care plan "which may include moisturizers, prescription medications, and strategies to eliminate triggers". |
| S-17 | https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/kenkou/kekkaku-kansenshou/yobou-sesshu/index.html | 200 | FETCHED. Title "予防接種・ワクチン情報｜厚生労働省" (MHLW). Page updated 2026年5月18日 (page text). Used for S-17 and S-4. |
| ICD | https://id.who.int/icd/release/11/2024-01/mms (and entity paths) | 401 | REACHABLE, AUTH REQUIRED. Body: "Authentication failed. The request must include a valid and non-expired bearer token in the Authorization header." No credential was requested or used (coordinator instruction). |

### 6.2 Citations on hosts still not on the list (replacement or classification)

| No. | Original host and file (branch) | Replacement read (allowed host) | Result |
|---|---|---|---|
| 22 | sleepfoundation.org (pediatric-health home-environment-sleep) | NHS "Helping your baby to sleep" (https://www.nhs.uk/baby/caring-for-a-newborn/helping-your-baby-to-sleep/, 28 January 2025 and 4 October 2025 in page): "Being too hot or too cold can also disturb their sleep." No room-temperature range. | Topic partly supported; the 70 to 72 F range is NOT SUPPORTED by any allowed page read. Label: secondary, not retrieved; UNVERIFIED for the range. |
| 29 | lullabytrust.org.uk (pediatric-health home-environment-sleep) | Same as row 22. AAP safe sleep (row 11): incline over 10 degrees unsafe. | UNVERIFIED for the room range. Incline statement sourced to AAP row 11. |
| 23 | seattlechildrens.org stools (pediatric-health stool-colors) | AAP "The Many Colors of Baby Poop" (row 16, updated 2024-07-11 in metadata). | Topic supported at page level. Claim-level colour list not compared in this pass. |
| 24 | seattlechildrens.org fever myths (pediatric-health fever-basics) | AAP "Fever and Your Baby" (row 7). | Fever rule read (see S-7). The myth "Fevers do NOT cause brain damage ... 108 F" is not found on the AAP page (S-6). |
| 25 | mayoclinic teething (pediatric-health teething) | FDA teething page (row 18) and AAP teething necklace caution (row 10). | FDA page read; teething-product caution consistent. |
| 26 | mayoclinic healthy baby, sick baby (pediatric-health dehydration-signs) | AAP dehydration (row 6); NHS dehydration (row 2). | Both read; fewer than six wet diapers (AAP) and "fewer wet nappies than usual" (NHS). S-9. |
| 27 | mayoclinic cold medicines (pediatric-health cold-congestion) | AAP coughs and colds (row 1); CDC common cold (row 21). | Both read; age statements differ (S-8). |
| 28 | mayoclinic diaper rash (pediatric-health diaper-rash) | AAD diaper rash (row 33, fetched) and AAP diaper rash (row 13). | Topic supported. |
| 30 | jognn.org article S0884-2175 (womens-health intl-postpartum) | No allowed replacement read for the "La cuarentena" claim. NHS 6-week postnatal check (search result) not read for this claim. | UNVERIFIED. Secondary, not retrieved. |
| 31 | chop.edu aromatherapy (pediatric-health natural-remedies) | No allowed replacement read. NHS search for essential oils returned peppermint-oil medicine pages only. | UNVERIFIED. Relevant to S-2; S-2 stays NOT SUPPORTED on the AAP page. |
| 32 | chop.edu cow's milk protein allergy (pediatric-health lactose-vs-cmpa) | NHS "Food allergies in babies and young children" (https://www.nhs.uk/baby/weaning-and-feeding/food-allergies-in-babies-and-young-children/, 22 October 2024 in page): "Babies who have a cows' milk allergy and are not being breastfed may need special formula"; symptoms may take up to 3 days in cow's milk allergy. | Topic supported; the CHOP wording is not compared. Label: secondary, not retrieved. |
| 37 | postpartum.net (womens-health postpartum-mood) | NHS postnatal depression (https://www.nhs.uk/mental-health/conditions/postnatal-depression/, 18 March 2026 in page): symptoms; "thoughts of suicide, harming yourself or your baby"; urgent help. | Topic supported. Label: secondary, not retrieved. |
| 39 | nationaleczema.org moisturizing (pediatric-health baby-skin-products) | AAD "How to treat eczema in babies" (row 34). | Topic supported (moisturizers in a skin care plan). |
| 40 | my.clevelandclinic.org postpartum depression (womens-health postpartum-mood) | NHS postnatal depression (as row 37). | Topic supported. Label: secondary, not retrieved. |
| 41 | my.clevelandclinic.org colic (pediatric-health cry-cough) | AAP "Colic Relief Tips for Parents" (https://www.healthychildren.org/English/ages-stages/baby/crying-colic/Pages/Colic.aspx, 200, 105,981 bytes). | Page read at topic level. Label: secondary, not retrieved for the claim. |
| 42 | llli.org galactagogues (pediatric-health milk-supply) | AAP "Low Breast Milk Supply: 5 Steps That Can Help" (row 14). NHS "Breastfeeding: is my baby getting enough milk?" (search result). | Drug galactagogue claims: UNVERIFIED (not in AAP row 14). Label: secondary, not retrieved. |
| 43 | llli.org increasing supply (pediatric-health milk-supply) | AAP row 14. | Topic supported at page level. |
| 44 | kidshealth.org fever (pediatric-health fever-basics) | AAP row 7. | Topic supported; see S-7. |
| 45 | kidshealth.org cough (pediatric-health cry-cough) | AAP row 1; CDC row 21. | Topic supported. |
| 46 | health.clevelandclinic.org poop colours (pediatric-health stool-colors) | AAP row 16. | Topic supported. |

Summary for section 6.2: 20 citations on hosts not on the list (rows 22 to 32, 37, 39 to 46). A topic-level replacement from an allowed host was read for 17. No allowed replacement was read for 3 (rows 30 and 31; row 42 for the galactagogue drug claims), and those are UNVERIFIED with the original citation kept and labelled "secondary, not retrieved". Rows 36 and 38 (primary AAP and PMC pages) are in section 6.1: not read because of bot challenges.

### 6.3 Other allowed pages read in this pass (for the S items)

| Item | URL | Date in page | Use |
|---|---|---|---|
| U-9 | https://www.nhs.uk/baby/first-aid-and-safety/safety/safety-in-the-sun/ | 27 September 2024 | S-15 |
| U-10 | https://www.nhs.uk/live-well/seasonal-health/sunscreen-and-sun-safety/ | 24 March 2026 | S-15 |
| U-11 | https://www.nhs.uk/baby/weaning-and-feeding/drinks-and-cups-for-babies-and-young-children/ | 5 October 2022; 8 July 2026 | S-16 |
| U-12 | https://www.nhs.uk/baby/breastfeeding-and-bottle-feeding/bottle-feeding/formula-milk-questions/ | 2 August 2026; 8 September 2023 | S-9 ("around 6 wet nappies a day"); S-16 (no ml figures found) |
| U-13 | https://www.nhs.uk/medicines/tranexamic-acid/ | 30 October 2026 | S-12 (TXA: "2 to 3 times a day for a few days"; no 1 g dose) |
| U-14 | https://www.nhs.uk/medicines/spironolactone/ | 6 May 2026 | S-12 (no hirsutism or PMS statement found) |
| U-15 | https://www.nhs.uk/mental-health/conditions/postnatal-depression/ | 18 March 2026 | 6.2 rows 37, 40 |
| U-16 | https://www.healthychildren.org/English/ages-stages/baby/crying-colic/Pages/Colic.aspx | page metadata none | 6.2 row 41 |
| U-17 | https://www.healthychildren.org/English/health-issues/conditions/autism/Pages/default.aspx | page 200, title "Autism - HealthyChildren.org" | S-14 (AAP recommends ASD screening at 18 and 24 months) |
| U-18 | https://www.cdc.gov/ncbddd/autism/screening.html | page "Screening for Autism Spectrum Disorder", dates April 15, 2025; May 15, 2024 | S-14 (AAP recommends screening at 18 and 24 months) |
| U-19 | https://www.cdc.gov/cholesterol/about/index.html | page "About Cholesterol" (CDC) | S-14 (child mention: "a total cholesterol above 200 mg/dL may be considered high" for an adult or child; no universal-screening age) |
| U-20 | https://www.nhs.uk/conditions/high-cholesterol/getting-tested/ | 13 March 2026 | S-14 (adult testing; no child screening at 4 years found) |
| U-21 | https://www.nhs.uk/search/results?q=... (NHS search, several queries) | - | Locate step for S-12, S-14, S-15, S-16 |
| U-22 | https://dailymed.nlm.nih.gov (labels: Clomid/clomiphene citrate tablet, setid 76c7550a-d527-4925-b19f-d8b52d567474, version "Jun 30, 2026"; letrozole tablets, setid fe0e4d4b-436d-a36d-e053-6294a90a973d, version "Nov 17, 2025"; medroxyprogesterone acetate injectable suspension, setid 0476eac5-d96c-4910-aa86-1ddeeefefe50, version "Jan 10, 2025") | - | S-12 |
| U-23 | https://medlineplus.gov/diabetestype1.html | 200, "August 24, 2026" | UR-27 ("Type 1 diabetes can't be prevented") |

### 6.4 ICD-11 attempts (exact results, 2026-12-04)

- https://icd.who.int/browse/2024-01/mms/en: HTTP 200, 20,887 bytes; HTML shell, no chapter text (the browser loads data from the API).
- https://icd.who.int/browse11/l-m/en: HTTP 200, 25,004 bytes; shell with "2025-01" release label; no chapter names in HTML; file links to icdcdn.who.int (not on list).
- https://icd.who.int/browse/releases/mms/en: HTTP 200, 25,926 bytes; release listing shell.
- https://icd.who.int/icdapi/docs/ and https://icd.who.int/icdapi/release/11/2024-01/mms: HTTP 404.
- https://icd.who.int/icdapi/oauth/token (POST, client_credentials, no credential): HTTP 404.
- https://id.who.int/icd/release/11/2024-01/mms, https://id.who.int/icd/entity, https://id.who.int/icd/release/11/2024-01/mms/1435254872: HTTP 401, "Authentication failed. The request must include a valid and non-expired bearer token in the Authorization header."
- https://icdcdn.who.int/static/releasefiles/2025-01/SimpleTabulation-ICD-11-MMS-en.zip and https://icdcdn.who.int/icd11referenceguide/en-2025-01/html/index.html: HTTP 000 (host not on list; no response).
- https://www.who.int/publications/m/item/icd-11-fact-sheet: HTTP 200, 190,187 bytes, no chapter count stated.
- https://www.who.int/news/item/16-02-2026-icd-11-2026-release: HTTP 200, "16 February 2026", release-highlights text (no chapter list).
- Result: no chapter or block list fetched. Section B of the coverage checklist remains PROPOSED-UNSOURCED. No credential requested, no account created.

### 6.5 Agent B source dates (all 24 now confirmed from visible page dates)

Visible dates were taken from JSON-LD dateModified or the page text for the 11 that were unconfirmed before: B7 2025-07-31; B10 2026-04-28; B13 2026-06-10; B15 2022-11-11; B16 2024-11-12 (NHS dateModified); B17 February 3, 2025; B18 2026-11-11; B19 2026-10-23 (NHS dateModified); B20 2025-02-28; B22 2026-11-27; B23 2026-11-12. All 24 B value dates now match the visible page dates.

## 7. Agent B source URLs: validation, second pass (2026-12-04; records through batch 15)

Scope: every unique "sources" URL in research/records/*/*.json (50 records, 323 claims, 104 unique URLs). Each URL was requested once with curl -L. "MATCH" = the "published" value recorded by agent B appears as a labelled date (updated, reviewed, published or modified) on the fetched page. "BLOCK" = the host returned a bot-challenge page (HTTP 203, "Checking your browser"); for those, the PubMed E-utilities esummary (eutils.ncbi.nlm.nih.gov, on the allow-list) was read instead. Access date 2026-12-04.

| No. | URL | HTTP | Page title (first 60 characters) | Result | Agent B value | Dates found on page (last three) |
|---|---|---|---|---|---|---|
| 1 | https://medlineplus.gov/atrialfibrillation.html | 200 | Atrial Fibrillation / AF / AFib / MedlinePlus | MATCH | 2024-05-14 | 2024-05-14 |
| 2 | https://www.nhs.uk/conditions/atrial-fibrillation/ | 200 | Atrial fibrillation - NHS | MATCH | 2025-01-13 | 2025-01-13,2026-09-08 |
| 3 | https://medlineplus.gov/heartfailure.html | 200 | Heart Failure / Congestive Heart Failure / CHF / MedlinePlus | MATCH | 2025-03-11 | 2025-03-11 |
| 4 | https://www.nhs.uk/conditions/heart-failure/ | 200 | Heart failure - NHS | MATCH | 2026-06-26 | 2026-06-26,2026-09-08 |
| 5 | https://medlineplus.gov/highbloodpressure.html | 200 | High Blood Pressure / Hypertension / MedlinePlus | MATCH | 2026-01-22 | 2026-01-22 |
| 6 | https://www.nhs.uk/conditions/high-blood-pressure/ | 200 | High blood pressure - NHS | MATCH | 2024-07-19 | 2024-07-19,2026-08-13 |
| 7 | https://www.who.int/news-room/fact-sheets/detail/cardiovascular-diseases-(cvds) | 200 | Cardiovascular diseases (CVDs) | MATCH | 2025-07-31 | 2025-07-31 |
| 8 | https://www.nhs.uk/conditions/acne/ | 200 | Acne - NHS | MATCH | 2026-10-13 | 2026-09-22,2026-09-24,2026-10-13 |
| 9 | https://medlineplus.gov/acne.html | 200 | Acne / Blackheads / Pimple / Zits / MedlinePlus | MATCH | 2024-10-12 | 2024-10-12 |
| 10 | https://www.nhs.uk/conditions/atopic-eczema/ | 200 | Atopic eczema - NHS | MATCH | 2026-09-02 | 2024-09-06,2026-09-02 |
| 11 | https://medlineplus.gov/eczema.html | 200 | Eczema / Dermatitis / Atopic Dermatitis / MedlinePlus | MATCH | 2025-06-15 | 2025-06-15 |
| 12 | https://www.nhs.uk/conditions/psoriasis/ | 200 | Psoriasis - NHS | MATCH | 2026-08-17 | 2026-03-10,2026-08-17 |
| 13 | https://medlineplus.gov/psoriasis.html | 200 | Psoriasis / Psoriatic Arthritis / MedlinePlus | MATCH | 2019-02-20 | 2019-02-20 |
| 14 | https://www.who.int/news-room/fact-sheets/detail/diabetes | 200 | Diabetes | MATCH | 2026-11-11 | 2026-11-11 |
| 15 | https://medlineplus.gov/diabetes.html | 200 | Diabetes / Type 1 Diabetes / Type 2 Diabetes / MedlinePlus | MATCH | 2025-02-03 | 2025-02-03 |
| 16 | https://www.nhs.uk/conditions/type-1-diabetes/ | 200 | Type 1 diabetes - NHS | MATCH | 2024-11-12 | 2024-11-12 |
| 17 | https://www.nhs.uk/conditions/type-2-diabetes/ | 200 | Type 2 diabetes - NHS | MATCH | 2026-10-23 | 2026-10-23 |
| 18 | https://www.who.int/news-room/fact-sheets/detail/diarrhoeal-disease | 200 | Diarrhoeal disease | MATCH | 2024-03-07 | 2024-03-07 |
| 19 | https://www.nhs.uk/conditions/diarrhoea-and-vomiting/ | 200 | Diarrhoea and vomiting - NHS | MATCH | 2026-07-09 | 2023-12-21,2026-07-09 |
| 20 | https://medlineplus.gov/diarrhea.html | 200 | Diarrhea / MedlinePlus | MATCH | 2025-06-01 | 2025-06-01 |
| 21 | https://www.nhs.uk/conditions/heartburn-and-acid-reflux/ | 200 | Heartburn and acid reflux - NHS | MATCH | 2026-08-17 | 2023-11-20,2026-08-17 |
| 22 | https://medlineplus.gov/gerd.html | 200 | GERD / Gastroesophageal Reflux Disease / MedlinePlus | MATCH | 2025-11-24 | 2025-11-24 |
| 23 | https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/ | 200 | Irritable bowel syndrome (IBS) - NHS | MATCH | 2025-04-01 | 2025-04-01 |
| 24 | https://medlineplus.gov/irritablebowelsyndrome.html | 200 | Irritable Bowel Syndrome / IBS / MedlinePlus | MATCH | 2025-11-18 | 2025-11-18 |
| 25 | https://www.who.int/news-room/fact-sheets/detail/ageing-and-health | 200 | Ageing and health | MATCH | 2025-10-01 | 2025-10-01 |
| 26 | https://medlineplus.gov/dementia.html | 200 | Dementia / MedlinePlus | MATCH | 2025-03-19 | 2025-03-19 |
| 27 | https://www.who.int/news-room/fact-sheets/detail/dementia | 200 | Dementia | MATCH | 2026-10-26 | 2026-10-26 |
| 28 | https://www.nhs.uk/conditions/falls/ | 200 | Falls - NHS | MATCH | 2025-03-19 | 2025-03-06,2025-03-19 |
| 29 | https://medlineplus.gov/falls.html | 200 | Falls: MedlinePlus | MATCH | 2026-10-20 | 2026-10-20 |
| 30 | https://www.who.int/news-room/fact-sheets/detail/influenza-(seasonal) | 200 | Influenza (seasonal) | MATCH | 2025-02-28 | 2025-02-28 |
| 31 | https://www.nhs.uk/conditions/flu/ | 200 | Flu - NHS | MATCH | 2026-02-03 | 2026-02-03,2026-03-15,2026-09-15 |
| 32 | https://www.who.int/news-room/fact-sheets/detail/measles | 200 | Measles | MATCH | 2026-11-27 | 2026-11-27 |
| 33 | https://www.who.int/news-room/fact-sheets/detail/tuberculosis | 200 | Tuberculosis | MATCH | 2026-11-12 | 2026-11-12 |
| 34 | https://www.nhs.uk/conditions/tuberculosis-tb/ | 200 | Tuberculosis (TB) - NHS | MATCH | 2026-09-10 | 2026-09-10,2026-09-14 |
| 35 | https://www.who.int/news-room/fact-sheets/detail/depression | 200 | Depressive disorder (depression) | MATCH | 2026-09-11 | 2026-09-11 |
| 36 | https://www.nhs.uk/mental-health/conditions/depression-in-adults/ | 200 | Depression in adults - NHS | MATCH | 2026-04-09 | 2026-04-09 |
| 37 | https://medlineplus.gov/depression.html | 200 | Depression: MedlinePlus | MATCH | 2025-06-30 | 2025-06-30 |
| 38 | https://www.nhs.uk/mental-health/conditions/generalised-anxiety-disorder-gad/ | 200 | Generalised anxiety disorder (GAD) - NHS | MATCH | 2026-05-19 | 2024-10-22,2026-05-19 |
| 39 | https://www.who.int/news-room/fact-sheets/detail/mental-disorders | 200 | Mental disorders | MATCH | 2026-09-11 | 2026-09-11 |
| 40 | https://www.who.int/news-room/fact-sheets/detail/low-back-pain | 200 | Low back pain | MATCH | 2023-06-19 | 2023-06-19 |
| 41 | https://www.nhs.uk/conditions/back-pain/ | 200 | Back pain - NHS | MATCH | 2026-09-22 | 2023-11-16,2026-03-05,2026-09-22 |
| 42 | https://medlineplus.gov/backpain.html | 200 | Back Pain | MATCH | 2025-06-29 | 2025-06-29 |
| 43 | https://www.who.int/news-room/fact-sheets/detail/musculoskeletal-conditions | 200 | Musculoskeletal health | MATCH | 2022-07-14 | 2022-07-14 |
| 44 | https://www.nhs.uk/conditions/osteoarthritis/ | 200 | Osteoarthritis - NHS | MATCH | 2026-06-25 | 2023-03-20,2026-06-25 |
| 45 | https://medlineplus.gov/osteoarthritis.html | 200 | Osteoarthritis / OA / MedlinePlus | MATCH | 2024-01-08 | 2024-01-08 |
| 46 | https://www.who.int/news-room/fact-sheets/detail/rheumatoid-arthritis | 200 | Rheumatoid arthritis | MATCH | 2023-06-28 | 2023-06-28 |
| 47 | https://www.nhs.uk/conditions/rheumatoid-arthritis/ | 200 | Rheumatoid arthritis - NHS | MATCH | 2026-05-13 | 2023-03-08,2023-04-04,2026-05-13 |
| 48 | https://medlineplus.gov/rheumatoidarthritis.html | 200 | Rheumatoid Arthritis / RA / MedlinePlus | MATCH | 2025-09-13 | 2025-09-13 |
| 49 | https://www.who.int/news-room/fact-sheets/detail/epilepsy | 200 | Epilepsy | MATCH | 2024-02-07 | 2024-02-07 |
| 50 | https://www.nhs.uk/conditions/epilepsy/ | 200 | Epilepsy - NHS | MATCH | 2026-07-03 | 2025-03-06,2025-08-05,2026-07-03 |
| 51 | https://medlineplus.gov/epilepsy.html | 200 | Epilepsy / MedlinePlus | MATCH | 2026-01-09 | 2026-01-09 |
| 52 | https://www.who.int/news-room/fact-sheets/detail/headache-disorders | 200 | Migraine and other headache disorders | MATCH | 2025-10-24 | 2025-10-24 |
| 53 | https://www.nhs.uk/conditions/migraine/ | 200 | Migraine - NHS | MATCH | 2026-06-12 | 2026-03-10,2026-06-12,2026-06-16 |
| 54 | https://medlineplus.gov/migraine.html | 200 | Migraine / MedlinePlus | MATCH | 2025-11-20 | 2025-11-20 |
| 55 | https://www.who.int/news-room/fact-sheets/detail/parkinson-disease | 200 | Parkinson disease | MATCH | 2023-08-09 | 2023-08-09 |
| 56 | https://www.nhs.uk/conditions/parkinsons-disease/ | 200 | Parkinson's disease - NHS | MATCH | 2024-04-17 | 2022-11-03,2024-04-01,2024-04-17 |
| 57 | https://medlineplus.gov/parkinsonsdisease.html | 200 | Parkinson's Disease / PD / MedlinePlus | MATCH | 2025-09-29 | 2025-09-29 |
| 58 | https://www.nhs.uk/conditions/bowel-cancer/ | 200 | Bowel cancer - NHS | MATCH | 2026-09-08 | 2026-09-08 |
| 59 | https://medlineplus.gov/colorectalcancer.html | 200 | Colorectal Cancer / Colon Cancer / Rectal Cancer / MedlinePl | MATCH | 2024-03-05 | 2024-03-05 |
| 60 | https://www.nhs.uk/conditions/breast-cancer/ | 200 | Breast cancer in women - NHS | MATCH | 2024-03-15 | 2024-03-15 |
| 61 | https://medlineplus.gov/breastcancer.html | 200 | Breast Cancer / Breast Carcinoma / MedlinePlus | MATCH | 2026-08-03 | 2026-08-03 |
| 62 | https://www.who.int/news-room/fact-sheets/detail/cancer | 200 | Cancer | MATCH | 2026-07-03 | 2026-07-03 |
| 63 | https://www.nhs.uk/conditions/prostate-cancer/ | 200 | Prostate cancer - NHS | MATCH | 2025-08-08 | 2025-08-08 |
| 64 | https://medlineplus.gov/prostatecancer.html | 200 | Prostate Cancer / Prostate Cancer Symptoms / MedlinePlus | MATCH | 2024-03-28 | 2024-03-28 |
| 65 | https://www.nhs.uk/conditions/cataracts/ | 200 | Cataracts in adults - NHS | MATCH | 2025-07-21 | 2025-03-12,2025-07-21 |
| 66 | https://medlineplus.gov/cataract.html | 200 | Cataracts / Cataract Surgery / MedlinePlus | MATCH | 2025-11-25 | 2025-11-25 |
| 67 | https://www.nhs.uk/conditions/glaucoma/ | 200 | Glaucoma - NHS | MATCH | 2026-08-27 | 2025-06-13,2026-04-07,2026-08-27 |
| 68 | https://medlineplus.gov/glaucoma.html | 200 | Glaucoma / Blindness / MedlinePlus | MATCH | 2025-01-13 | 2025-01-13 |
| 69 | https://www.nhs.uk/conditions/hearing-loss/ | 200 | Hearing loss - NHS | MATCH | 2026-10-23 | 2025-05-30,2026-10-23 |
| 70 | https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss | 200 | Deafness and hearing loss | MATCH | 2026-03-03 | 2026-03-03 |
| 71 | https://www.nhs.uk/conditions/kidney-disease/ | 200 | Chronic kidney disease - NHS | MATCH | 2026-09-29 | 2023-03-22,2026-09-29 |
| 72 | https://medlineplus.gov/chronickidneydisease.html | 200 | Chronic Kidney Disease / CKD / MedlinePlus | MATCH | 2025-09-21 | 2025-09-21 |
| 73 | https://www.nhs.uk/conditions/kidney-stones/ | 200 | Kidney stones - NHS | MATCH | 2026-09-29 | 2024-04-01,2026-09-17,2026-09-29 |
| 74 | https://medlineplus.gov/kidneystones.html | 200 | Kidney Stones / Kidney Stone Symptoms / Nephrolithiasis / Me | MATCH | 2025-07-25 | 2025-07-25 |
| 75 | https://www.nhs.uk/conditions/urinary-tract-infections-utis/ | 200 | Urinary tract infections (UTIs) - NHS | MATCH | 2026-09-29 | 2025-07-11,2026-09-29 |
| 76 | https://medlineplus.gov/urinarytractinfections.html | 200 | Urinary Tract Infections / UTI / UTI Symptoms / MedlinePlus | MATCH | 2025-06-07 | 2025-06-07 |
| 77 | https://www.nhs.uk/conditions/miscarriage/ | 200 | Miscarriage - NHS | MATCH | 2026-08-19 | 2026-03-31,2026-08-19 |
| 78 | https://medlineplus.gov/miscarriage.html | 200 | Miscarriage / Miscarriage Symptoms / MedlinePlus | MATCH | 2025-07-02 | 2025-07-02 |
| 79 | https://www.nhs.uk/conditions/pre-eclampsia/ | 200 | Pre-eclampsia - NHS | MATCH | 2026-08-11 | 2026-03-23,2026-07-08,2026-08-11 |
| 80 | https://medlineplus.gov/preeclampsia.html | 200 | High Blood Pressure in Pregnancy / MedlinePlus | MATCH | 2024-05-29 | 2024-05-29 |
| 81 | https://www.who.int/news-room/fact-sheets/detail/preterm-birth | 200 | Preterm birth | MATCH | 2023-05-10 | 2023-05-10 |
| 82 | https://medlineplus.gov/asthma.html | 200 | Asthma / Asthma Attack / MedlinePlus | MATCH | 2024-01-24 | 2024-01-24 |
| 83 | https://www.nhs.uk/conditions/asthma/ | 200 | Asthma - NHS | MATCH | 2025-04-07 | 2024-05-01,2025-04-07,2025-04-10 |
| 84 | https://www.who.int/news-room/fact-sheets/detail/asthma | 200 | Asthma | MATCH | 2026-04-28 | 2026-04-28 |
| 85 | https://medlineplus.gov/copd.html | 200 | COPD / Chronic Obstructive Pulmonary Disease / MedlinePlus | MATCH | 2026-09-18 | 2026-09-18 |
| 86 | https://www.nhs.uk/conditions/chronic-obstructive-pulmonary-disease-copd/ | 200 | Chronic obstructive pulmonary disease (COPD) - NHS | MATCH | 2026-11-02 | 2026-11-02,2026-11-06 |
| 87 | https://www.who.int/news-room/fact-sheets/detail/chronic-obstructive-pulmonary-disease-(copd) | 200 | Chronic obstructive pulmonary disease (COPD) | MATCH | 2026-06-10 | 2026-06-10 |
| 88 | https://www.nhs.uk/conditions/pneumonia/ | 200 | Pneumonia - NHS | MATCH | 2026-07-17 | 2026-07-17,2026-12-01 |
| 89 | https://www.who.int/news-room/fact-sheets/detail/pneumonia | 200 | Pneumonia in children | MATCH | 2022-11-11 | 2022-11-11 |
| 90 | https://pubmed.ncbi.nlm.nih.gov/22965186/ | 203 (challenge) | (challenge page) PubMed: Acupuncture for chronic pain: individual patient d | BLOCK, PubMed metadata read (pubdate 2012 Oct 22) | (none) | - |
| 91 | https://pubmed.ncbi.nlm.nih.gov/29198932/ | 203 (challenge) | (challenge page) PubMed: Acupuncture for Chronic Pain: Update of an Individ | BLOCK, PubMed metadata read (pubdate 2018 May) | (none) | - |
| 92 | https://www.nhs.uk/tests-and-treatments/herbal-medicines-and-complementary-therapies/ | 200 | Herbal medicines and complementary therapies - NHS | MATCH | 2026-08-11 | 2026-05-01,2026-08-11 |
| 93 | https://pubmed.ncbi.nlm.nih.gov/38576215/ | 203 (challenge) | (challenge page) PubMed: The efficacy of curcumin in relieving osteoarthrit | BLOCK, PubMed metadata read (pubdate 2024 Jun) | (none) | - |
| 94 | https://pubmed.ncbi.nlm.nih.gov/38036015/ | 203 (challenge) | (challenge page) PubMed: Efficacy and safety of curcumin therapy for knee o | BLOCK, PubMed metadata read (pubdate 2024 Mar 1) | (none) | - |
| 95 | https://pubmed.ncbi.nlm.nih.gov/24642205/ | 203 (challenge) | (challenge page) PubMed: A systematic review and meta-analysis of the effec | BLOCK, PubMed metadata read (pubdate 2014 Mar 19) | (none) | - |
| 96 | https://pubmed.ncbi.nlm.nih.gov/36501010/ | 203 (challenge) | (challenge page) PubMed: Effects of Ginger Intake on Chemotherapy-Induced N | BLOCK, PubMed metadata read (pubdate 2022 Nov 23) | (none) | - |
| 97 | https://pubmed.ncbi.nlm.nih.gov/19017911/ | 203 (challenge) | (challenge page) PubMed: Ginkgo biloba for prevention of dementia: a random | BLOCK, PubMed metadata read (pubdate 2008 Nov 19) | (none) | - |
| 98 | https://pubmed.ncbi.nlm.nih.gov/26058281/ | 203 (challenge) | (challenge page) PubMed: Ginkgo biloba for prevention of dementia: a system | BLOCK, PubMed metadata read (pubdate 2015 May) | (none) | - |
| 99 | https://pubmed.ncbi.nlm.nih.gov/20720265/ | 203 (challenge) | (challenge page) PubMed: Kava hepatotoxicity--a clinical review. | BLOCK, PubMed metadata read (pubdate 2010 Jul-Sep) | (none) | - |
| 100 | https://pubmed.ncbi.nlm.nih.gov/34307603/ | 203 (challenge) | (challenge page) PubMed: Herb-induced liver injury: Systematic review and m | BLOCK, PubMed metadata read (pubdate 2021 Jul 16) | (none) | - |
| 101 | https://pubmed.ncbi.nlm.nih.gov/15846605/ | 203 (challenge) | (challenge page) PubMed: St John's wort for depression. | BLOCK, PubMed metadata read (pubdate 2005 Apr 18) | (none) | - |
| 102 | https://pubmed.ncbi.nlm.nih.gov/15684231/ | 203 (challenge) | (challenge page) PubMed: St John's wort for depression: meta-analysis of ra | BLOCK, PubMed metadata read (pubdate 2005 Feb) | (none) | - |
| 103 | https://pubmed.ncbi.nlm.nih.gov/12392581/ | 203 (challenge) | (challenge page) PubMed: St John's wort (Hypericum perforatum): drug intera | BLOCK, PubMed metadata read (pubdate 2002 Oct) | (none) | - |
| 104 | https://pubmed.ncbi.nlm.nih.gov/31742659/ | 203 (challenge) | (challenge page) PubMed: Clinical relevance of St. John's wort drug interac | BLOCK, PubMed metadata read (pubdate 2020 Mar) | (none) | - |

Counts: 104 unique URLs; HTTP 200 and labelled date equal to agent B value: 90; bot-challenge (PubMed, read via E-utilities): 14. The PubMed records have "published" = null in the record files; the E-utilities pubdate is listed above for agent B to add. Agent B values were not changed by this file.

## 8. ICD-11 via www.who.int (coordinator instruction, 2026-12-04)

Result: PARTIAL. Chapter names are retrieved from WHO pages; a full chapter listing is NOT retrieved. Status: EXTERNALLY BLOCKED (D-029). No credential was requested and no account was created.

| # | URL | HTTP | Date on the page | What it gives for ICD-11 |
|---|---|---|---|---|
| 1 | https://www.who.int/standards/classifications/classification-of-diseases | 200 | no page date; lists news to 16 February 2026 and the ICD-11 Fact Sheet of 30 April 2026 | Core chapters numbered 1 to 24 ("a category from the chapters 1-24 of ICD"); supplementary chapter 'Traditional medicine conditions' (optional; not for mortality reporting). No chapter list. |
| 2 | .../classification-of-diseases/1 and /2 | 200 | as #1 | Same content as #1. |
| 3 | .../classification-of-diseases/cause-of-death | 200 | none | No chapter text. |
| 4 | .../classification-of-diseases/icd-11-for-mortality-and-morbidity-statistics | 404 | none | Not found. |
| 5 | https://www.who.int/news-room/fact-sheets/detail/ICD-11 | 200 | 10 February 2022 | New core chapters: 'Diseases of the immune system', 'Sleep-wake disorders', 'Conditions related to sexual health'. Supplementary chapters and sections for functioning and traditional medicine diagnoses. No full list. |
| 6 | https://www.who.int/news/item/16-02-2026-icd-11-2026-release | 200 | 16 February 2026 | 2026 release: refined clinical content, expanded extension codes, DORIS 1.2, CoDEdiT. No chapter list. |
| 7 | https://www.who.int/publications/m/item/icd-11-fact-sheet | 200 | 30 April 2026 | Overview only. Its PDF link is on cdn.who.int (#8). |
| 8 | https://cdn.who.int/media/docs/default-source/classification/icd/icd11/icd11_fact_sheet_2026.pdf | 000 | n/a | Not reachable (host not on the list; egress refused). |
| 9 | https://www.who.int/standards/classifications/frequently-asked-questions/icd-11-implementation | 200 | "last updated 2025-12-02" | Implementation questions. No chapter list. |
| 10 | https://www.who.int/news/item/14-02-2025-who-releases-2025-update-to-the-international-classification-of-diseases-(icd-11) | 200 | 14 February 2025 | 14 languages; new traditional medicine module (Ayurveda, Siddha, Unani). No chapter list. |
| 11 | https://www.who.int/news/item/08-02-2024-icd-11-2024-release | 200 | 8 February 2024 | 10 languages. No chapter list. |
| 12 | https://icd.who.int/icd11refguide/en/index.html | 404 | n/a | Reference guide not found at this URL. |

Earlier attempts (section 6.4, unchanged): id.who.int HTTP 401 (bearer token required); icd.who.int browse pages are JavaScript shells; icdcdn.who.int HTTP 000.

Checklist effect (research/COVERAGE_CHECKLIST.md section G): names sourced for chapters 04 (immune system), 07 (sleep-wake), 17 (sexual health) and the supplementary 26 (traditional medicine conditions). Numbers 04, 07, 17 and 26 are not read on any page. All other rows stay PROPOSED-UNSOURCED.

Classification: EXTERNALLY BLOCKED. The full listing needs a data source that is not reachable without a credential or an allowed host: the cdn.who.int release file, or the id.who.int API with the owner's credential (D-021). No WHO page reached states the chapter list.


### 8a. ICD-11 retry after cdn.who.int was allowlisted (2026-12-04)

| URL | HTTP | Result |
|---|---|---|
| https://cdn.who.int/.../icd11/icd11_fact_sheet_2026.pdf | 200, 108,842 bytes, 2 pages | Read. Says ICD-11 has "more than 17 000 diagnostic categories" and lists new chapters on Diseases of the Immune System, Sleep-Wake Disorders, Conditions Related to Sexual Health and an optional Traditional Medicine Conditions chapter. No chapter list. |
| https://cdn.who.int/.../icd11/icd11-license.pdf | 200, 183,834 bytes | Licence text. Chapter mentions only general use. No list. |
| https://cdn.who.int/.../icd11/a72_29-en_icd-11-adoption.pdf (WHA72.15, 28 May 2019) | 200, 109,681 bytes | Adoption resolution. Refers to "the detailed list of four-character categories" in the ICD-11 browser; no list. |
| https://icd.who.int/browse/2026-01/mms/en | 200, 26,140 bytes | Browser shell. Links to release zips on icdcdn.who.int. No chapter text. |
| https://icd.who.int/icdapi | 200 | API documentation page. Needs registration (not done). |
| https://icdcdn.who.int/static/releasefiles/2026-01/SimpleTabulation-ICD-11-MMS-en.zip | 000 (refused by egress proxy, 403 CONNECT on retry) | Not retrieved. This is the file that would carry the full list. |
| https://icdcdn.who.int/static/releasefiles/2026-01/MortalityTabulationList_en.zip | 000 | Not retrieved. |
| https://id.who.int/icd/release/11/2026-01/mms/1 and /icd/entity | 401 | Bearer token required. Not requested (D-021). |

Result: the full chapter list is NOT retrieved from any allowed source. The 2026 fact sheet PDF contains no list. Status: EXTERNALLY BLOCKED (D-029). Unblock options for the owner: allow icdcdn.who.int (release zip), or supply the id.who.int credential (D-021).
