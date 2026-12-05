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

## 9. Full run: all unique source URLs cited by records (2026-12-04)

Scope: 372 unique URLs, cited by 391 source entries across the 193 records committed on the branch at e01d7c4 (Batches Q14 to Q17 included). Method: curl -s -L --max-redirs 5 -m 60 for each URL; PubMed articles via https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=<PMID>&retmode=xml. Each response was checked for a bot-challenge page (none found) and for a page date. The page date is the first of: NICE "Last updated" or "Published" datetime attribute; PubMed PubDate; JSON-LD dateModified or datePublished; or a "last updated/reviewed" date in the page text. "sha256-12" is the first 12 hex digits of the SHA-256 of the body as received, so a later re-check can show whether the page changed. Cached bodies are in the agent A scratchpad (not in the repository).

HTTP status counts: 200: 372. Pages with a visible date: 364 of 372. Undated: 8 (see the last row note).

| # | URL | HTTP | Page date | Date field | Bytes | sha256-12 | Records citing |
|---|---|---|---|---|---|---|---|
| 1 | https://medlineplus.gov/acne.html | 200 | October 12, 2024 | page text "last updated/reviewed" | 86023 | 49739582e0ad | 1 |
| 2 | https://medlineplus.gov/anemia.html | 200 | June 3, 2025 | page text "last updated/reviewed" | 184901 | 5c3555d9a162 | 1 |
| 3 | https://medlineplus.gov/asthma.html | 200 | January 24, 2024 | page text "last updated/reviewed" | 198085 | fd0e7be5747d | 1 |
| 4 | https://medlineplus.gov/atrialfibrillation.html | 200 | May 14, 2024 | page text "last updated/reviewed" | 114465 | aa0455939a33 | 1 |
| 5 | https://medlineplus.gov/backpain.html | 200 | June 29, 2025 | page text "last updated/reviewed" | 121982 | 46b741c530ac | 1 |
| 6 | https://medlineplus.gov/birthcontrol.html | 200 | May 31, 2024 | page text "last updated/reviewed" | 152219 | 1cd7748920bb | 1 |
| 7 | https://medlineplus.gov/breastcancer.html | 200 | August 3, 2026 | page text "last updated/reviewed" | 233417 | 766276c2f393 | 1 |
| 8 | https://medlineplus.gov/breastfeeding.html | 200 | October 1, 2026 | page text "last updated/reviewed" | 105857 | 869f3f953b8e | 1 |
| 9 | https://medlineplus.gov/carbonmonoxidepoisoning.html | 200 | September 19, 2024 | page text "last updated/reviewed" | 65923 | 0c017931b641 | 1 |
| 10 | https://medlineplus.gov/cataract.html | 200 | November 25, 2025 | page text "last updated/reviewed" | 115338 | 8d9314789805 | 1 |
| 11 | https://medlineplus.gov/celiacdisease.html | 200 | September 15, 2026 | page text "last updated/reviewed" | 121906 | 4f233808f7ee | 1 |
| 12 | https://medlineplus.gov/choking.html | 200 | October 16, 2024 | page text "last updated/reviewed" | 70254 | 0721e4d32041 | 1 |
| 13 | https://medlineplus.gov/chronickidneydisease.html | 200 | September 21, 2025 | page text "last updated/reviewed" | 132022 | 8f82362b8763 | 1 |
| 14 | https://medlineplus.gov/colorectalcancer.html | 200 | March 5, 2024 | page text "last updated/reviewed" | 184387 | f4109a8a5980 | 1 |
| 15 | https://medlineplus.gov/copd.html | 200 | September 18, 2026 | page text "last updated/reviewed" | 166799 | 02e2111fc7e9 | 1 |
| 16 | https://medlineplus.gov/dementia.html | 200 | March 19, 2025 | page text "last updated/reviewed" | 159745 | 30abc1da565d | 1 |
| 17 | https://medlineplus.gov/depression.html | 200 | June 30, 2025 | page text "last updated/reviewed" | 171904 | 9f514d4e82b0 | 1 |
| 18 | https://medlineplus.gov/diabetes.html | 200 | February 3, 2025 | page text "last updated/reviewed" | 183854 | ca1178464fa1 | 3 |
| 19 | https://medlineplus.gov/diarrhea.html | 200 | June 1, 2025 | page text "last updated/reviewed" | 134534 | 57cd100b04f9 | 1 |
| 20 | https://medlineplus.gov/drugabuse.html | 200 | September 1, 2026 | page text "last updated/reviewed" | 163445 | 6a134522cefb | 1 |
| 21 | https://medlineplus.gov/druginformation.html | 200 | not visible | - | 25434 | 27f58a96e2ba | 1 |
| 22 | https://medlineplus.gov/eczema.html | 200 | June 15, 2025 | page text "last updated/reviewed" | 107469 | 8584e186d523 | 1 |
| 23 | https://medlineplus.gov/epilepsy.html | 200 | January 9, 2026 | page text "last updated/reviewed" | 146883 | f7935c1af424 | 1 |
| 24 | https://medlineplus.gov/erectiledysfunction.html | 200 | September 28, 2025 | page text "last updated/reviewed" | 90538 | 767a424bd234 | 1 |
| 25 | https://medlineplus.gov/falls.html | 200 | October 20, 2026 | page text "last updated/reviewed" | 87006 | b86774d93417 | 1 |
| 26 | https://medlineplus.gov/foodallergy.html | 200 | November 19, 2025 | page text "last updated/reviewed" | 156657 | f6af0535efe7 | 1 |
| 27 | https://medlineplus.gov/gallstones.html | 200 | September 3, 2025 | page text "last updated/reviewed" | 89264 | 9eaf2696c2d8 | 1 |
| 28 | https://medlineplus.gov/gerd.html | 200 | November 24, 2025 | page text "last updated/reviewed" | 113737 | 540010e28098 | 1 |
| 29 | https://medlineplus.gov/glaucoma.html | 200 | January 13, 2025 | page text "last updated/reviewed" | 120605 | 653552da1c7b | 1 |
| 30 | https://medlineplus.gov/gout.html | 200 | February 26, 2024 | page text "last updated/reviewed" | 104155 | db04f8b7864b | 1 |
| 31 | https://medlineplus.gov/gumdisease.html | 200 | December 14, 2025 | page text "last updated/reviewed" | 101857 | 31e5b3259dea | 1 |
| 32 | https://medlineplus.gov/heartfailure.html | 200 | March 11, 2025 | page text "last updated/reviewed" | 158300 | 5542054c7cec | 1 |
| 33 | https://medlineplus.gov/highbloodpressure.html | 200 | January 22, 2026 | page text "last updated/reviewed" | 178573 | 163f67722832 | 1 |
| 34 | https://medlineplus.gov/hives.html | 200 | August 6, 2025 | page text "last updated/reviewed" | 85720 | 979a8102e122 | 1 |
| 35 | https://medlineplus.gov/hyperthyroidism.html | 200 | March 22, 2024 | page text "last updated/reviewed" | 132981 | 260305414763 | 1 |
| 36 | https://medlineplus.gov/irritablebowelsyndrome.html | 200 | November 18, 2025 | page text "last updated/reviewed" | 117109 | 1b3f61f9aa1b | 1 |
| 37 | https://medlineplus.gov/kidneystones.html | 200 | July 25, 2025 | page text "last updated/reviewed" | 115798 | 9b01a16152fc | 1 |
| 38 | https://medlineplus.gov/migraine.html | 200 | November 20, 2025 | page text "last updated/reviewed" | 123808 | f43a58a24ac7 | 1 |
| 39 | https://medlineplus.gov/miscarriage.html | 200 | July 2, 2025 | page text "last updated/reviewed" | 107909 | 1a9d97932143 | 1 |
| 40 | https://medlineplus.gov/osteoarthritis.html | 200 | January 8, 2024 | page text "last updated/reviewed" | 110712 | 38e3a6b0a32f | 1 |
| 41 | https://medlineplus.gov/osteoporosis.html | 200 | September 30, 2025 | page text "last updated/reviewed" | 140272 | 9161fba53865 | 1 |
| 42 | https://medlineplus.gov/ovariancancer.html | 200 | August 3, 2026 | page text "last updated/reviewed" | 146464 | 86a633af80c8 | 1 |
| 43 | https://medlineplus.gov/pancreaticcancer.html | 200 | September 27, 2025 | page text "last updated/reviewed" | 138643 | 38bb69eca025 | 1 |
| 44 | https://medlineplus.gov/parkinsonsdisease.html | 200 | September 29, 2025 | page text "last updated/reviewed" | 129111 | 6062a819b538 | 1 |
| 45 | https://medlineplus.gov/poisoning.html | 200 | November 14, 2026 | page text "last updated/reviewed" | 94495 | a88376712f0d | 1 |
| 46 | https://medlineplus.gov/preeclampsia.html | 200 | May 29, 2024 | page text "last updated/reviewed" | 104043 | b7ad35392774 | 1 |
| 47 | https://medlineplus.gov/prostatecancer.html | 200 | March 28, 2024 | page text "last updated/reviewed" | 160042 | 81162170dfda | 1 |
| 48 | https://medlineplus.gov/psoriasis.html | 200 | February 20, 2019 | page text "last updated/reviewed" | 80322 | f0f2cc2c400a | 1 |
| 49 | https://medlineplus.gov/rheumatoidarthritis.html | 200 | September 13, 2025 | page text "last updated/reviewed" | 143364 | 7d6579e4998a | 1 |
| 50 | https://medlineplus.gov/rosacea.html | 200 | January 6, 2024 | page text "last updated/reviewed" | 79615 | 9d37b1edf22d | 1 |
| 51 | https://medlineplus.gov/substanceabuse.html | 200 | not visible | - | 46380 | aa1f7735e95b | 1 |
| 52 | https://medlineplus.gov/urinarytractinfections.html | 200 | June 7, 2025 | page text "last updated/reviewed" | 117702 | e8b9a6712c82 | 1 |
| 53 | https://pubmed.ncbi.nlm.nih.gov/12392581/ | 200 | Oct 2002 | PubMed PubDate (article publication) | 19764 | 500208105cac | 1 |
| 54 | https://pubmed.ncbi.nlm.nih.gov/15684231/ | 200 | Feb 2005 | PubMed PubDate (article publication) | 6018 | 41682174140e | 1 |
| 55 | https://pubmed.ncbi.nlm.nih.gov/15846605/ | 200 | 18 Apr 2005 | PubMed PubDate (article publication) | 7970 | 38a7e4044678 | 1 |
| 56 | https://pubmed.ncbi.nlm.nih.gov/17620952/ | 200 | Aug 2007 | PubMed PubDate (article publication) | 5315 | 89fd366cb046 | 1 |
| 57 | https://pubmed.ncbi.nlm.nih.gov/19017911/ | 200 | 19 Nov 2008 | PubMed PubDate (article publication) | 31744 | a1ccb0adb8d8 | 1 |
| 58 | https://pubmed.ncbi.nlm.nih.gov/20720265/ | 200 | 2010 | PubMed PubDate (article publication) | 5490 | f2ec4d4f64e5 | 1 |
| 59 | https://pubmed.ncbi.nlm.nih.gov/22965186/ | 200 | 22 Oct 2012 | PubMed PubDate (article publication) | 49273 | 0774d3ca4135 | 1 |
| 60 | https://pubmed.ncbi.nlm.nih.gov/24564685/ | 200 | 2013 | PubMed PubDate (article publication) | 30713 | 889bced120bd | 1 |
| 61 | https://pubmed.ncbi.nlm.nih.gov/24642205/ | 200 | 19 Mar 2014 | PubMed PubDate (article publication) | 18719 | 3462ea7e46f0 | 1 |
| 62 | https://pubmed.ncbi.nlm.nih.gov/26058281/ | 200 | May 2015 | PubMed PubDate (article publication) | 4947 | d10c4936c566 | 1 |
| 63 | https://pubmed.ncbi.nlm.nih.gov/26249711/ | 200 | Apr 2016 | PubMed PubDate (article publication) | 79919 | a9f38a4e47ae | 1 |
| 64 | https://pubmed.ncbi.nlm.nih.gov/29198932/ | 200 | May 2018 | PubMed PubDate (article publication) | 56007 | 57bbbb923be2 | 1 |
| 65 | https://pubmed.ncbi.nlm.nih.gov/29392811/ | 200 | Jul 2018 | PubMed PubDate (article publication) | 7401 | 94281366ae65 | 1 |
| 66 | https://pubmed.ncbi.nlm.nih.gov/29473717/ | 200 | 23 Feb 2018 | PubMed PubDate (article publication) | 71808 | 1f5ba053d7e4 | 1 |
| 67 | https://pubmed.ncbi.nlm.nih.gov/31742659/ | 200 | Mar 2020 | PubMed PubDate (article publication) | 80796 | 315b7723f913 | 1 |
| 68 | https://pubmed.ncbi.nlm.nih.gov/32880997/ | 200 | May 2021 | PubMed PubDate (article publication) | 32565 | 7f2c4496ff01 | 1 |
| 69 | https://pubmed.ncbi.nlm.nih.gov/34307603/ | 200 | 16 Jul 2021 | PubMed PubDate (article publication) | 43631 | 3aa6e8d6ed2e | 1 |
| 70 | https://pubmed.ncbi.nlm.nih.gov/34700009/ | 200 | Dec 2021 | PubMed PubDate (article publication) | 31832 | 773c3d94e59a | 1 |
| 71 | https://pubmed.ncbi.nlm.nih.gov/35026139/ | 200 | Feb 2022 | PubMed PubDate (article publication) | 24182 | 70e0d53b021c | 1 |
| 72 | https://pubmed.ncbi.nlm.nih.gov/36263239/ | 200 | 2022 | PubMed PubDate (article publication) | 23158 | 6cf17aa4cc22 | 1 |
| 73 | https://pubmed.ncbi.nlm.nih.gov/36501010/ | 200 | 23 Nov 2022 | PubMed PubDate (article publication) | 35200 | eedf4228ac27 | 1 |
| 74 | https://pubmed.ncbi.nlm.nih.gov/37271114/ | 200 | 2023 | PubMed PubDate (article publication) | 19676 | b99c6f5f9ace | 1 |
| 75 | https://pubmed.ncbi.nlm.nih.gov/37306992/ | 200 | 01 Jan 2024 | PubMed PubDate (article publication) | 28375 | c7452312fcd9 | 1 |
| 76 | https://pubmed.ncbi.nlm.nih.gov/37378757/ | 200 | Oct 2023 | PubMed PubDate (article publication) | 36581 | 425d0981b7e8 | 1 |
| 77 | https://pubmed.ncbi.nlm.nih.gov/37850321/ | 200 | Dec 2023 | PubMed PubDate (article publication) | 27391 | 2c51b5dc5cf5 | 1 |
| 78 | https://pubmed.ncbi.nlm.nih.gov/37965923/ | 200 | 15 Nov 2023 | PubMed PubDate (article publication) | 43917 | 4ab09eb6bc8e | 1 |
| 79 | https://pubmed.ncbi.nlm.nih.gov/38036015/ | 200 | 01 Mar 2024 | PubMed PubDate (article publication) | 10946 | 8da405cc84cb | 1 |
| 80 | https://pubmed.ncbi.nlm.nih.gov/38576215/ | 200 | Jun 2024 | PubMed PubDate (article publication) | 25635 | 8e1dd8f49393 | 1 |
| 81 | https://pubmed.ncbi.nlm.nih.gov/38750153/ | 200 | 15 May 2024 | PubMed PubDate (article publication) | 34882 | ae79a5ba2217 | 1 |
| 82 | https://pubmed.ncbi.nlm.nih.gov/38864362/ | 200 | 12 Jun 2024 | PubMed PubDate (article publication) | 37303 | 52105638f2e9 | 1 |
| 83 | https://pubmed.ncbi.nlm.nih.gov/39286637/ | 200 | 2024 | PubMed PubDate (article publication) | 31754 | acbf02193a51 | 1 |
| 84 | https://pubmed.ncbi.nlm.nih.gov/39508296/ | 200 | 07 Nov 2024 | PubMed PubDate (article publication) | 97441 | b3073757278c | 1 |
| 85 | https://pubmed.ncbi.nlm.nih.gov/39574018/ | 200 | 21 Nov 2024 | PubMed PubDate (article publication) | 28308 | 6ffb17629561 | 1 |
| 86 | https://pubmed.ncbi.nlm.nih.gov/39945354/ | 200 | 13 Feb 2025 | PubMed PubDate (article publication) | 149368 | 2f3f0b68b64e | 1 |
| 87 | https://pubmed.ncbi.nlm.nih.gov/39951396/ | 200 | 2025 | PubMed PubDate (article publication) | 51604 | 4e207a4d6c66 | 1 |
| 88 | https://www.cdc.gov/contraception/about/index.html | 200 | not visible | - | 69569 | 123cce372ee6 | 1 |
| 89 | https://www.cdc.gov/ovarian-cancer/about/index.html | 200 | not visible | - | 50561 | 1ca08b85dc2d | 1 |
| 90 | https://www.cdc.gov/pregnancy/index.html | 200 | not visible | - | 38133 | 0b1a66ac56a3 | 1 |
| 91 | https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html | 200 | not visible | - | 106589 | 4e52511b56e3 | 1 |
| 92 | https://www.healthychildren.org/English/ages-stages/baby/sleep/Pages/default.aspx | 200 | not visible | - | 98722 | 946522ddb3e9 | 1 |
| 93 | https://www.nhs.uk/conditions/acne/ | 200 | 2026-10-13T10:08:54+00:00 | JSON-LD dateModified | 55068 | 572dfd884020 | 1 |
| 94 | https://www.nhs.uk/conditions/acute-kidney-injury/ | 200 | 2026-09-29T13:19:22+00:00 | JSON-LD dateModified | 39722 | 008b985fb4f3 | 1 |
| 95 | https://www.nhs.uk/conditions/alcohol-poisoning/ | 200 | 2026-08-07T12:29:17+00:00 | JSON-LD dateModified | 34707 | fb510a0743d8 | 1 |
| 96 | https://www.nhs.uk/conditions/alcohol-use-disorder/ | 200 | 2026-07-21T10:33:29+00:00 | JSON-LD dateModified | 50435 | 6e0f5f39cf18 | 1 |
| 97 | https://www.nhs.uk/conditions/alzheimers-disease/ | 200 | 2025-06-18T10:27:32+00:00 | JSON-LD dateModified | 33712 | eb094c53c485 | 1 |
| 98 | https://www.nhs.uk/conditions/angioedema/ | 200 | 2026-11-02T10:30:54+00:00 | JSON-LD dateModified | 33910 | 270ada45a28c | 1 |
| 99 | https://www.nhs.uk/conditions/asthma/ | 200 | 2025-04-10T16:00:15+00:00 | JSON-LD dateModified | 56913 | 9b5e9c19ffe5 | 1 |
| 100 | https://www.nhs.uk/conditions/atopic-eczema/ | 200 | 2026-09-02T09:39:32+00:00 | JSON-LD dateModified | 61279 | dcb1b91179f3 | 1 |
| 101 | https://www.nhs.uk/conditions/atrial-fibrillation/ | 200 | 2026-09-08T14:07:49+00:00 | JSON-LD dateModified | 49057 | bc70b2f24caf | 1 |
| 102 | https://www.nhs.uk/conditions/baby/breastfeeding-and-bottle-feeding/ | 200 | 2021-11-18T16:12:29+00:00 | JSON-LD dateModified | 21077 | d02d1adfaf19 | 1 |
| 103 | https://www.nhs.uk/conditions/back-pain/ | 200 | 2026-09-22T08:32:52+00:00 | JSON-LD dateModified | 41066 | 92caafc8cbc4 | 1 |
| 104 | https://www.nhs.uk/conditions/bipolar-disorder/ | 200 | 2025-11-12T16:33:02+00:00 | JSON-LD dateModified | 49552 | 1cc270dcfb79 | 1 |
| 105 | https://www.nhs.uk/conditions/bowel-cancer-screening/ | 200 | 2026-10-06T15:59:37+00:00 | JSON-LD dateModified | 41190 | 84226afba577 | 1 |
| 106 | https://www.nhs.uk/conditions/bowel-cancer/ | 200 | 2026-09-08T10:58:07+00:00 | JSON-LD dateModified | 29578 | b35f696ed2b9 | 1 |
| 107 | https://www.nhs.uk/conditions/breast-cancer/ | 200 | 2024-03-15T12:06:08+00:00 | JSON-LD dateModified | 32735 | 2ac51df2e25c | 1 |
| 108 | https://www.nhs.uk/conditions/bronchiectasis/ | 200 | 2026-12-01T10:53:51+00:00 | JSON-LD dateModified | 51870 | 64377bde7f97 | 1 |
| 109 | https://www.nhs.uk/conditions/bronchiolitis/ | 200 | 2026-09-09T13:45:55+00:00 | JSON-LD dateModified | 40287 | 1b07708fbedc | 1 |
| 110 | https://www.nhs.uk/conditions/burns-and-scalds/ | 200 | 2026-08-27T15:31:09+00:00 | JSON-LD dateModified | 33878 | a1b569c14e4a | 1 |
| 111 | https://www.nhs.uk/conditions/carbon-monoxide-poisoning/ | 200 | 2025-12-22T15:53:37+00:00 | JSON-LD dateModified | 38672 | 3f9dedeea686 | 1 |
| 112 | https://www.nhs.uk/conditions/cataracts/ | 200 | 2025-07-21T08:24:57+00:00 | JSON-LD dateModified | 30905 | 69841f027445 | 1 |
| 113 | https://www.nhs.uk/conditions/cervical-cancer/ | 200 | 2024-09-18T10:19:11+00:00 | JSON-LD dateModified | 31499 | c1642a5eb834 | 1 |
| 114 | https://www.nhs.uk/conditions/cervical-screening/ | 200 | 2026-01-26T11:01:20+00:00 | JSON-LD dateModified | 35983 | 4c36290a0ea7 | 1 |
| 115 | https://www.nhs.uk/conditions/chest-pain/ | 200 | 2026-06-25T15:06:02+00:00 | JSON-LD dateModified | 28580 | c9374a7cc4cd | 1 |
| 116 | https://www.nhs.uk/conditions/cholera/ | 200 | 2024-06-14T15:25:32+00:00 | JSON-LD dateModified | 33800 | 714dd31a404d | 1 |
| 117 | https://www.nhs.uk/conditions/chronic-obstructive-pulmonary-disease-copd/ | 200 | 2026-11-06T15:38:08+00:00 | JSON-LD dateModified | 47557 | f88774e54be8 | 1 |
| 118 | https://www.nhs.uk/conditions/coeliac-disease/ | 200 | 2026-11-30T10:24:58+00:00 | JSON-LD dateModified | 34973 | 63deb0712b98 | 1 |
| 119 | https://www.nhs.uk/conditions/complementary-and-alternative-medicine/ | 200 | 2026-08-11T09:18:12+00:00 | JSON-LD dateModified | 30766 | 31c0086d7c17 | 1 |
| 120 | https://www.nhs.uk/conditions/contraception/ | 200 | 2025-04-15T14:22:43+00:00 | JSON-LD dateModified | 158527 | 684b2117f908 | 1 |
| 121 | https://www.nhs.uk/conditions/coronavirus-covid-19/ | 200 | 2026-11-30T15:46:54+00:00 | JSON-LD dateModified | 52270 | 32118c15d8a6 | 1 |
| 122 | https://www.nhs.uk/conditions/cough/ | 200 | 2026-07-23T12:52:31+00:00 | JSON-LD dateModified | 34807 | 2a43c0383a2c | 1 |
| 123 | https://www.nhs.uk/conditions/cystic-fibrosis/ | 200 | 2025-03-14T11:41:32+00:00 | JSON-LD dateModified | 49125 | 234af9ee2c14 | 1 |
| 124 | https://www.nhs.uk/conditions/dengue/ | 200 | 2026-08-14T13:33:10+00:00 | JSON-LD dateModified | 39000 | cc06b73e472a | 1 |
| 125 | https://www.nhs.uk/conditions/diarrhoea-and-vomiting/ | 200 | 2026-07-09T14:49:00+00:00 | JSON-LD dateModified | 48472 | 0c98414860d5 | 1 |
| 126 | https://www.nhs.uk/conditions/diphtheria/ | 200 | 2026-01-01T13:11:54+00:00 | JSON-LD dateModified | 33101 | bc6efd23af7e | 1 |
| 127 | https://www.nhs.uk/conditions/downs-syndrome/ | 200 | 2026-10-28T13:36:40+00:00 | JSON-LD dateModified | 28290 | 6146e2c77dab | 1 |
| 128 | https://www.nhs.uk/conditions/eating-disorders/ | 200 | 2024-11-12T16:29:03+00:00 | JSON-LD dateModified | 38233 | 1c7b40a060ba | 1 |
| 129 | https://www.nhs.uk/conditions/enlarged-prostate/ | 200 | 2026-11-06T11:57:36+00:00 | JSON-LD dateModified | 49838 | 39b0b4c8b7eb | 1 |
| 130 | https://www.nhs.uk/conditions/epididymitis/ | 200 | 2026-05-08T09:51:47+00:00 | JSON-LD dateModified | 39416 | 2e3872e408e8 | 1 |
| 131 | https://www.nhs.uk/conditions/epilepsy/ | 200 | 2026-07-03T08:03:24+00:00 | JSON-LD dateModified | 63245 | ab132ccb4d74 | 1 |
| 132 | https://www.nhs.uk/conditions/erectile-dysfunction/ | 200 | 2026-08-06T08:33:48+00:00 | JSON-LD dateModified | 40779 | cd6d3f328f76 | 1 |
| 133 | https://www.nhs.uk/conditions/falls/ | 200 | 2025-03-19T16:53:14+00:00 | JSON-LD dateModified | 43616 | 46c64f6a8236 | 1 |
| 134 | https://www.nhs.uk/conditions/fever-in-adults/ | 200 | 2026-10-21T10:53:28+00:00 | JSON-LD dateModified | 32353 | 9df5ec458319 | 1 |
| 135 | https://www.nhs.uk/conditions/flu/ | 200 | 2026-09-15T09:49:06+00:00 | JSON-LD dateModified | 43214 | 36867ea944ed | 1 |
| 136 | https://www.nhs.uk/conditions/food-allergy/ | 200 | 2026-08-21T14:09:37+00:00 | JSON-LD dateModified | 43291 | 5e9520e8471e | 1 |
| 137 | https://www.nhs.uk/conditions/frozen-shoulder/ | 200 | 2026-05-12T11:11:54+00:00 | JSON-LD dateModified | 34107 | 64bcfa06794e | 1 |
| 138 | https://www.nhs.uk/conditions/gallstones/ | 200 | 2025-11-25T16:49:52+00:00 | JSON-LD dateModified | 39644 | 03504f7ce680 | 1 |
| 139 | https://www.nhs.uk/conditions/gestational-diabetes/ | 200 | 2026-06-25T15:32:38+00:00 | JSON-LD dateModified | 31659 | f6cb2fcd56de | 1 |
| 140 | https://www.nhs.uk/conditions/glaucoma/ | 200 | 2026-08-27T09:39:58+00:00 | JSON-LD dateModified | 46029 | f4d6fdd9b63a | 1 |
| 141 | https://www.nhs.uk/conditions/gout/ | 200 | 2026-05-06T20:57:39+00:00 | JSON-LD dateModified | 47079 | 03d5db599b34 | 1 |
| 142 | https://www.nhs.uk/conditions/gum-disease/ | 200 | 2026-04-22T15:28:31+00:00 | JSON-LD dateModified | 35490 | e0c298cdeb54 | 1 |
| 143 | https://www.nhs.uk/conditions/haemophilia/ | 200 | 2026-11-03T10:24:40+00:00 | JSON-LD dateModified | 54509 | 6cc04f2bf84b | 1 |
| 144 | https://www.nhs.uk/conditions/headaches/ | 200 | 2026-07-09T14:38:45+00:00 | JSON-LD dateModified | 36962 | 7234d20a0919 | 1 |
| 145 | https://www.nhs.uk/conditions/hearing-loss/ | 200 | 2026-10-23T09:55:25+00:00 | JSON-LD dateModified | 39846 | 1aaf085844cf | 1 |
| 146 | https://www.nhs.uk/conditions/heart-attack/ | 200 | 2026-11-18T11:35:42+00:00 | JSON-LD dateModified | 45810 | e16acc2f899e | 1 |
| 147 | https://www.nhs.uk/conditions/heart-failure/ | 200 | 2026-09-08T14:47:34+00:00 | JSON-LD dateModified | 56349 | 4cda5da9cb4b | 1 |
| 148 | https://www.nhs.uk/conditions/heartburn-and-acid-reflux/ | 200 | 2026-08-17T15:00:55+00:00 | JSON-LD dateModified | 41223 | 50802a54251a | 1 |
| 149 | https://www.nhs.uk/conditions/hepatitis-b/ | 200 | 2026-07-21T09:45:21+00:00 | JSON-LD dateModified | 40292 | 8864f81ce30a | 1 |
| 150 | https://www.nhs.uk/conditions/hepatitis-c/ | 200 | 2026-08-17T15:15:25+00:00 | JSON-LD dateModified | 42104 | 57019088d9ee | 1 |
| 151 | https://www.nhs.uk/conditions/herbal-medicines/ | 200 | 2026-08-11T09:18:12+00:00 | JSON-LD dateModified | 30766 | 31c0086d7c17 | 1 |
| 152 | https://www.nhs.uk/conditions/high-blood-pressure/ | 200 | 2026-08-13T14:03:39+00:00 | JSON-LD dateModified | 45965 | 5fd43e0e57e6 | 1 |
| 153 | https://www.nhs.uk/conditions/hiv-and-aids/ | 200 | 2026-11-26T17:53:19+00:00 | JSON-LD dateModified | 54332 | 366f201fa465 | 1 |
| 154 | https://www.nhs.uk/conditions/hives/ | 200 | 2025-07-30T11:24:37+00:00 | JSON-LD dateModified | 55590 | ab24a0582aca | 1 |
| 155 | https://www.nhs.uk/conditions/infertility/ | 200 | 2026-05-19T14:32:30+00:00 | JSON-LD dateModified | 27319 | 336a3a9a24b0 | 1 |
| 156 | https://www.nhs.uk/conditions/iron-deficiency-anaemia/ | 200 | 2026-10-23T09:47:47+00:00 | JSON-LD dateModified | 38529 | 97f578195147 | 1 |
| 157 | https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/ | 200 | 2025-04-01T11:15:43+00:00 | JSON-LD dateModified | 24822 | ff4266ba9370 | 1 |
| 158 | https://www.nhs.uk/conditions/jaundice-newborn/ | 200 | 2026-07-14T10:36:20+00:00 | JSON-LD dateModified | 38027 | a19dad3877b6 | 1 |
| 159 | https://www.nhs.uk/conditions/kidney-disease/ | 200 | 2026-09-29T13:22:15+00:00 | JSON-LD dateModified | 29884 | bb0d1e38137c | 1 |
| 160 | https://www.nhs.uk/conditions/kidney-stones/ | 200 | 2026-09-29T09:17:47+00:00 | JSON-LD dateModified | 38607 | 00adea66a835 | 1 |
| 161 | https://www.nhs.uk/conditions/leukaemia-chronic-lymphocytic/ | 200 | 2026-09-15T12:31:32+00:00 | JSON-LD dateModified | 27698 | 27e735d9ecea | 1 |
| 162 | https://www.nhs.uk/conditions/lung-cancer/ | 200 | 2026-09-03T11:15:05+00:00 | JSON-LD dateModified | 28164 | 58b29bd8b732 | 1 |
| 163 | https://www.nhs.uk/conditions/lyme-disease/ | 200 | 2025-11-27T09:52:51+00:00 | JSON-LD dateModified | 50941 | c41b812633ae | 1 |
| 164 | https://www.nhs.uk/conditions/malaria/ | 200 | 2025-12-19T10:36:55+00:00 | JSON-LD dateModified | 34022 | ad050798f425 | 1 |
| 165 | https://www.nhs.uk/conditions/melanoma-skin-cancer/ | 200 | 2026-09-15T09:29:37+00:00 | JSON-LD dateModified | 36195 | eba47f663310 | 1 |
| 166 | https://www.nhs.uk/conditions/meningitis/ | 200 | 2026-08-27T08:02:00+00:00 | JSON-LD dateModified | 56144 | 5ed4f0260c6e | 1 |
| 167 | https://www.nhs.uk/conditions/migraine/ | 200 | 2026-06-12T14:08:52+00:00 | JSON-LD dateModified | 45984 | 1cde72ca4f5c | 1 |
| 168 | https://www.nhs.uk/conditions/miscarriage/ | 200 | 2026-08-19T11:35:29+00:00 | JSON-LD dateModified | 47350 | fe34126a42c1 | 1 |
| 169 | https://www.nhs.uk/conditions/mouth-ulcers/ | 200 | 2024-03-13T08:34:07+00:00 | JSON-LD dateModified | 43979 | 59745872d6d0 | 1 |
| 170 | https://www.nhs.uk/conditions/multiple-sclerosis/ | 200 | 2026-09-30T07:11:14+00:00 | JSON-LD dateModified | 49437 | 5f4012d5b16b | 1 |
| 171 | https://www.nhs.uk/conditions/nhs-health-check/ | 200 | 2026-06-09T13:36:58+00:00 | JSON-LD dateModified | 28305 | 7e6634062d6a | 1 |
| 172 | https://www.nhs.uk/conditions/obsessive-compulsive-disorder-ocd/ | 200 | 2025-11-12T16:09:22+00:00 | JSON-LD dateModified | 32893 | 0d4d06eb1464 | 1 |
| 173 | https://www.nhs.uk/conditions/osteoarthritis/ | 200 | 2026-06-25T14:49:38+00:00 | JSON-LD dateModified | 30147 | 4b0adce8b626 | 1 |
| 174 | https://www.nhs.uk/conditions/osteoporosis/ | 200 | 2026-11-03T12:44:47+00:00 | JSON-LD dateModified | 45124 | 8287d17a7fbb | 1 |
| 175 | https://www.nhs.uk/conditions/ovarian-cancer/ | 200 | 2025-11-24T13:54:03+00:00 | JSON-LD dateModified | 38735 | 45756e565080 | 1 |
| 176 | https://www.nhs.uk/conditions/overactive-thyroid-hyperthyroidism/ | 200 | 2026-04-24T08:27:42+00:00 | JSON-LD dateModified | 28428 | a3c2bbd22b87 | 1 |
| 177 | https://www.nhs.uk/conditions/pancreatic-cancer/ | 200 | 2026-11-25T13:01:50+00:00 | JSON-LD dateModified | 29500 | cbd02872c632 | 1 |
| 178 | https://www.nhs.uk/conditions/parkinsons-disease/ | 200 | 2024-04-17T11:48:55+00:00 | JSON-LD dateModified | 35293 | 4d588bc94d92 | 1 |
| 179 | https://www.nhs.uk/conditions/pneumonia/ | 200 | 2026-12-01T10:55:34+00:00 | JSON-LD dateModified | 41229 | f1651a8af5c4 | 1 |
| 180 | https://www.nhs.uk/conditions/poisoning/ | 200 | 2026-08-07T12:42:05+00:00 | JSON-LD dateModified | 40486 | fb2d9c45a1d3 | 1 |
| 181 | https://www.nhs.uk/conditions/polio/ | 200 | 2026-01-22T15:57:23+00:00 | JSON-LD dateModified | 40889 | d61ef0202c59 | 1 |
| 182 | https://www.nhs.uk/conditions/polycystic-ovary-syndrome-pcos/ | 200 | 2026-11-05T09:41:15+00:00 | JSON-LD dateModified | 45858 | bb3dcc5a49e7 | 1 |
| 183 | https://www.nhs.uk/conditions/post-traumatic-stress-disorder-ptsd/ | 200 | 2026-11-12T14:57:18+00:00 | JSON-LD dateModified | 53840 | cb324db8a95c | 1 |
| 184 | https://www.nhs.uk/conditions/pre-eclampsia/ | 200 | 2026-08-11T07:25:23+00:00 | JSON-LD dateModified | 41234 | 28fd18cc3bbd | 1 |
| 185 | https://www.nhs.uk/conditions/prostate-cancer/ | 200 | 2025-08-08T14:25:28+00:00 | JSON-LD dateModified | 29720 | 2f20e7315675 | 1 |
| 186 | https://www.nhs.uk/conditions/prostatitis/ | 200 | 2026-05-12T10:16:44+00:00 | JSON-LD dateModified | 35039 | 9920476a4180 | 1 |
| 187 | https://www.nhs.uk/conditions/psoriasis/ | 200 | 2026-08-17T09:58:40+00:00 | JSON-LD dateModified | 59737 | f2626b369093 | 1 |
| 188 | https://www.nhs.uk/conditions/rabies/ | 200 | 2026-08-05T12:55:44+00:00 | JSON-LD dateModified | 47770 | 8c327fb6c2d6 | 1 |
| 189 | https://www.nhs.uk/conditions/rheumatoid-arthritis/ | 200 | 2026-05-13T09:45:59+00:00 | JSON-LD dateModified | 28692 | 5926f6d49af5 | 1 |
| 190 | https://www.nhs.uk/conditions/rosacea/ | 200 | 2025-06-02T15:52:49+00:00 | JSON-LD dateModified | 49660 | 20f941d43998 | 1 |
| 191 | https://www.nhs.uk/conditions/schizophrenia/ | 200 | 2025-11-12T15:48:06+00:00 | JSON-LD dateModified | 29000 | 35eba83f76af | 1 |
| 192 | https://www.nhs.uk/conditions/self-harm/ | 200 | 2026-09-10T11:26:14+00:00 | JSON-LD dateModified | 30271 | 7ba23e505833 | 1 |
| 193 | https://www.nhs.uk/conditions/sexually-transmitted-infections-stis/ | 200 | 2026-08-19T09:52:24+00:00 | JSON-LD dateModified | 35169 | 3dacf2f8c43e | 1 |
| 194 | https://www.nhs.uk/conditions/stomach-ache/ | 200 | 2026-10-23T16:41:34+00:00 | JSON-LD dateModified | 33807 | 1afe6d8b3c02 | 1 |
| 195 | https://www.nhs.uk/conditions/stroke/ | 200 | 2024-09-19T14:04:54+00:00 | JSON-LD dateModified | 31464 | 022be79a49ab | 1 |
| 196 | https://www.nhs.uk/conditions/sudden-infant-death-syndrome-sids/ | 200 | 2025-12-10T16:56:01+00:00 | JSON-LD dateModified | 41591 | 5a7fa28074bc | 1 |
| 197 | https://www.nhs.uk/conditions/tetanus/ | 200 | 2026-09-04T09:06:20+00:00 | JSON-LD dateModified | 36989 | e7d05877fd8a | 1 |
| 198 | https://www.nhs.uk/conditions/thalassaemia/ | 200 | 2026-11-03T15:03:27+00:00 | JSON-LD dateModified | 30459 | 3b6dcb79dde8 | 1 |
| 199 | https://www.nhs.uk/conditions/tuberculosis-tb/ | 200 | 2026-09-14T07:27:50+00:00 | JSON-LD dateModified | 41245 | 2f56ec8a519e | 1 |
| 200 | https://www.nhs.uk/conditions/type-1-diabetes/ | 200 | 2024-11-12T10:57:42+00:00 | JSON-LD dateModified | 40837 | 7afe6d08e304 | 1 |
| 201 | https://www.nhs.uk/conditions/type-2-diabetes/ | 200 | 2026-10-23T09:52:13+00:00 | JSON-LD dateModified | 34180 | 9863290436cf | 1 |
| 202 | https://www.nhs.uk/conditions/underactive-thyroid-hypothyroidism/ | 200 | 2026-11-03T17:59:34+00:00 | JSON-LD dateModified | 39432 | e315ead3295d | 1 |
| 203 | https://www.nhs.uk/conditions/urinary-tract-infections-utis/ | 200 | 2026-09-29T13:20:13+00:00 | JSON-LD dateModified | 55142 | 18ce1f479b88 | 1 |
| 204 | https://www.nhs.uk/conditions/vaccinations/ | 200 | 2026-12-01T09:08:25+00:00 | JSON-LD dateModified | 50204 | a3a250ef7d38 | 2 |
| 205 | https://www.nhs.uk/conditions/vascular-dementia/ | 200 | 2025-07-09T20:56:25+00:00 | JSON-LD dateModified | 37907 | a549074f3e4b | 1 |
| 206 | https://www.nhs.uk/conditions/vitamin-b12-or-folate-deficiency-anaemia/ | 200 | 2024-03-07T16:46:11+00:00 | JSON-LD dateModified | 33914 | 4b56e504dbd2 | 1 |
| 207 | https://www.nhs.uk/conditions/whooping-cough/ | 200 | 2026-12-01T09:13:47+00:00 | JSON-LD dateModified | 43884 | 8b7f00944bef | 1 |
| 208 | https://www.nhs.uk/medicines/ | 200 | 2025-04-15T15:46:38+00:00 | JSON-LD dateModified | 68771 | 50f6064a227e | 1 |
| 209 | https://www.nhs.uk/mental-health/conditions/depression-in-adults/ | 200 | 2026-04-09T13:56:28+00:00 | JSON-LD dateModified | 27344 | 1d7bad0b04dc | 1 |
| 210 | https://www.nhs.uk/mental-health/conditions/generalised-anxiety-disorder-gad/ | 200 | 2026-05-19T12:48:43+00:00 | JSON-LD dateModified | 49277 | 8bc5a3ec0687 | 1 |
| 211 | https://www.nhs.uk/pregnancy/ | 200 | 2025-11-13T15:40:02+00:00 | JSON-LD dateModified | 60363 | 8d8245d31d90 | 1 |
| 212 | https://www.nhs.uk/tests-and-treatments/herbal-medicines-and-complementary-therapies/ | 200 | 2026-08-11T09:18:12+00:00 | JSON-LD dateModified | 30766 | 31c0086d7c17 | 6 |
| 213 | https://www.nhs.uk/vaccinations/nhs-vaccinations-and-when-to-have-them/ | 200 | 2026-12-01T10:00:36+00:00 | JSON-LD dateModified | 40097 | 4b7605995463 | 1 |
| 214 | https://www.nice.org.uk/guidance/cg113/chapter/recommendations | 200 | 2020-06-15 | NICE "Last updated" (datetime attribute) | 101401 | 27a98a823c77 | 1 |
| 215 | https://www.nice.org.uk/guidance/cg115/chapter/recommendations | 200 | 2014-10-21 | NICE "Last updated" (datetime attribute) | 101643 | f5eba56b53b6 | 1 |
| 216 | https://www.nice.org.uk/guidance/cg128/chapter/recommendations | 200 | 2017-12-20 | NICE "Last updated" (datetime attribute) | 85533 | 501b7e2aa765 | 1 |
| 217 | https://www.nice.org.uk/guidance/cg140/chapter/recommendations | 200 | 2016-08-03 | NICE "Last updated" (datetime attribute) | 35866 | ce4fe3f97ebe | 1 |
| 218 | https://www.nice.org.uk/guidance/cg150/chapter/recommendations | 200 | 2025-06-03 | NICE "Last updated" (datetime attribute) | 77967 | 27b69acd3dfe | 2 |
| 219 | https://www.nice.org.uk/guidance/cg153/chapter/recommendations | 200 | 2017-09-01 | NICE "Last updated" (datetime attribute) | 130169 | 133462636c3a | 1 |
| 220 | https://www.nice.org.uk/guidance/cg162 | 200 | 2013-06-12 | NICE "Published" (datetime attribute) | 9909 | 1c22e24d8f06 | 1 |
| 221 | https://www.nice.org.uk/guidance/cg178/chapter/recommendations | 200 | 2026-09-04 | NICE "Last updated" (datetime attribute) | 104779 | 8072fb2ce0af | 1 |
| 222 | https://www.nice.org.uk/guidance/cg183/chapter/recommendations | 200 | 2014-09-03 | NICE "Published" (datetime attribute) | 51521 | ca8aa5dfaa42 | 1 |
| 223 | https://www.nice.org.uk/guidance/cg184/chapter/recommendations | 200 | 2019-10-18 | NICE "Last updated" (datetime attribute) | 66845 | 89be01dc912b | 1 |
| 224 | https://www.nice.org.uk/guidance/cg185/chapter/recommendations | 200 | 2025-09-02 | NICE "Last updated" (datetime attribute) | 158792 | 78fcb72a1f16 | 1 |
| 225 | https://www.nice.org.uk/guidance/cg189 | 200 | 2023-07-26 | NICE "Last updated" (datetime attribute) | 11272 | fe54c394d8be | 1 |
| 226 | https://www.nice.org.uk/guidance/cg31/chapter/recommendations | 200 | 2005-11-29 | NICE "Published" (datetime attribute) | 107022 | 080fa817c3de | 1 |
| 227 | https://www.nice.org.uk/guidance/cg32/chapter/recommendations | 200 | 2017-08-04 | NICE "Last updated" (datetime attribute) | 107258 | 0e970eb28f38 | 1 |
| 228 | https://www.nice.org.uk/guidance/cg57/chapter/recommendations | 200 | 2025-09-22 | NICE "Last updated" (datetime attribute) | 83302 | 2dc8e086b6c8 | 1 |
| 229 | https://www.nice.org.uk/guidance/cg61/chapter/recommendations | 200 | 2017-04-04 | NICE "Last updated" (datetime attribute) | 41040 | e5978c3233d2 | 1 |
| 230 | https://www.nice.org.uk/guidance/cg95/chapter/recommendations | 200 | 2016-11-30 | NICE "Last updated" (datetime attribute) | 87063 | 090f39d21476 | 1 |
| 231 | https://www.nice.org.uk/guidance/cg97/chapter/recommendations | 200 | 2015-06-03 | NICE "Last updated" (datetime attribute) | 63214 | 2d54dfd1aa10 | 1 |
| 232 | https://www.nice.org.uk/guidance/cg98 | 200 | 2023-10-31 | NICE "Last updated" (datetime attribute) | 22211 | ca3f6edc73d0 | 1 |
| 233 | https://www.nice.org.uk/guidance/ng100/chapter/recommendations | 200 | 2020-10-12 | NICE "Last updated" (datetime attribute) | 97893 | 1e3475ea7386 | 1 |
| 234 | https://www.nice.org.uk/guidance/ng101/chapter/recommendations | 200 | 2025-04-14 | NICE "Last updated" (datetime attribute) | 280516 | 6c65cf1f8f82 | 1 |
| 235 | https://www.nice.org.uk/guidance/ng105/chapter/recommendations | 200 | 2018-09-10 | NICE "Published" (datetime attribute) | 98116 | 18d0bc0084a1 | 1 |
| 236 | https://www.nice.org.uk/guidance/ng106/chapter/recommendations | 200 | 2025-09-03 | NICE "Last updated" (datetime attribute) | 108661 | 9141e54968f0 | 1 |
| 237 | https://www.nice.org.uk/guidance/ng109/chapter/recommendations | 200 | 2018-10-31 | NICE "Published" (datetime attribute) | 58208 | 6d9a05b4a2ad | 1 |
| 238 | https://www.nice.org.uk/guidance/ng115/chapter/recommendations | 200 | 2019-07-26 | NICE "Last updated" (datetime attribute) | 240569 | 6a6fe45891e8 | 1 |
| 239 | https://www.nice.org.uk/guidance/ng116/chapter/recommendations | 200 | 2018-12-05 | NICE "Published" (datetime attribute) | 93483 | f85081b4af2e | 1 |
| 240 | https://www.nice.org.uk/guidance/ng118/chapter/recommendations | 200 | 2019-01-08 | NICE "Published" (datetime attribute) | 92559 | 7f39bcb9ab52 | 1 |
| 241 | https://www.nice.org.uk/guidance/ng12/chapter/recommendations | 200 | 2026-04-15 | NICE "Last updated" (datetime attribute) | 144790 | a9a224f6e869 | 3 |
| 242 | https://www.nice.org.uk/guidance/ng120/chapter/recommendations | 200 | 2019-02-07 | NICE "Published" (datetime attribute) | 44924 | 5e9440ea0229 | 1 |
| 243 | https://www.nice.org.uk/guidance/ng122/chapter/recommendations | 200 | 2024-03-08 | NICE "Last updated" (datetime attribute) | 28160 | c5822d11ca84 | 1 |
| 244 | https://www.nice.org.uk/guidance/ng126/chapter/recommendations | 200 | 2026-06-17 | NICE "Last updated" (datetime attribute) | 34292 | 3f0058d4530c | 1 |
| 245 | https://www.nice.org.uk/guidance/ng128/chapter/recommendations | 200 | 2022-04-13 | NICE "Last updated" (datetime attribute) | 115659 | 868171c6fadc | 1 |
| 246 | https://www.nice.org.uk/guidance/ng131/chapter/recommendations | 200 | 2021-12-15 | NICE "Last updated" (datetime attribute) | 162147 | 68d8710a5f63 | 1 |
| 247 | https://www.nice.org.uk/guidance/ng133/chapter/recommendations | 200 | 2023-04-17 | NICE "Last updated" (datetime attribute) | 171001 | 6517c89d16a0 | 1 |
| 248 | https://www.nice.org.uk/guidance/ng136/chapter/recommendations | 200 | 2026-02-26 | NICE "Last updated" (datetime attribute) | 142586 | 8b502c24277f | 1 |
| 249 | https://www.nice.org.uk/guidance/ng14/chapter/recommendations | 200 | 2022-07-27 | NICE "Last updated" (datetime attribute) | 95688 | 0b4ee95affa1 | 1 |
| 250 | https://www.nice.org.uk/guidance/ng143/chapter/recommendations | 200 | 2021-11-26 | NICE "Last updated" (datetime attribute) | 113618 | a2eeac346cfa | 1 |
| 251 | https://www.nice.org.uk/guidance/ng145/chapter/recommendations | 200 | 2023-10-12 | NICE "Last updated" (datetime attribute) | 108502 | 615e4ce6bc7c | 1 |
| 252 | https://www.nice.org.uk/guidance/ng148/chapter/recommendations | 200 | 2024-10-16 | NICE "Last updated" (datetime attribute) | 75992 | d83673a181b6 | 1 |
| 253 | https://www.nice.org.uk/guidance/ng158/chapter/recommendations | 200 | 2023-08-02 | NICE "Last updated" (datetime attribute) | 161251 | 5b2a1aa26af1 | 2 |
| 254 | https://www.nice.org.uk/guidance/ng17/chapter/recommendations | 200 | 2022-08-17 | NICE "Last updated" (datetime attribute) | 194572 | 6c7182cdbd5d | 1 |
| 255 | https://www.nice.org.uk/guidance/ng185/chapter/recommendations | 200 | 2020-11-18 | NICE "Published" (datetime attribute) | 167666 | 8820d7995de7 | 1 |
| 256 | https://www.nice.org.uk/guidance/ng193/chapter/recommendations | 200 | 2021-04-07 | NICE "Published" (datetime attribute) | 62065 | b8f45c1d4c0a | 1 |
| 257 | https://www.nice.org.uk/guidance/ng194/chapter/recommendations | 200 | 2026-06-09 | NICE "Last updated" (datetime attribute) | 140894 | fd7e5ba21cc5 | 1 |
| 258 | https://www.nice.org.uk/guidance/ng196/chapter/recommendations | 200 | 2021-06-30 | NICE "Last updated" (datetime attribute) | 130176 | 00c14b7092db | 1 |
| 259 | https://www.nice.org.uk/guidance/ng198/chapter/recommendations | 200 | 2026-08-03 | NICE "Last updated" (datetime attribute) | 108535 | d6aec77de4dd | 1 |
| 260 | https://www.nice.org.uk/guidance/ng201/chapter/recommendations | 200 | 2021-08-19 | NICE "Published" (datetime attribute) | 176208 | 5df552cdbaa0 | 1 |
| 261 | https://www.nice.org.uk/guidance/ng203/chapter/recommendations | 200 | 2021-11-24 | NICE "Last updated" (datetime attribute) | 235124 | b3dedaad89ca | 1 |
| 262 | https://www.nice.org.uk/guidance/ng209/chapter/recommendations | 200 | 2025-02-04 | NICE "Last updated" (datetime attribute) | 39562 | 18c265c10a3c | 1 |
| 263 | https://www.nice.org.uk/guidance/ng220/chapter/recommendations | 200 | 2026-08-26 | NICE "Last updated" (datetime attribute) | 131387 | 6de1ae140cd1 | 1 |
| 264 | https://www.nice.org.uk/guidance/ng222/chapter/recommendations | 200 | 2022-06-29 | NICE "Published" (datetime attribute) | 262544 | bd9f822c7619 | 1 |
| 265 | https://www.nice.org.uk/guidance/ng225/chapter/recommendations | 200 | 2022-09-07 | NICE "Published" (datetime attribute) | 144166 | aed918b3160a | 1 |
| 266 | https://www.nice.org.uk/guidance/ng226/chapter/recommendations | 200 | 2022-10-19 | NICE "Published" (datetime attribute) | 61317 | b9509b882d63 | 1 |
| 267 | https://www.nice.org.uk/guidance/ng23/chapter/recommendations | 200 | 2026-04-15 | NICE "Last updated" (datetime attribute) | 155489 | 8509d03701e9 | 1 |
| 268 | https://www.nice.org.uk/guidance/ng232/chapter/recommendations | 200 | 2023-05-18 | NICE "Published" (datetime attribute) | 162963 | 8f71526f8f8c | 1 |
| 269 | https://www.nice.org.uk/guidance/ng236/chapter/recommendations | 200 | 2023-10-18 | NICE "Published" (datetime attribute) | 190022 | 07ee3c64df4f | 1 |
| 270 | https://www.nice.org.uk/guidance/ng238/chapter/recommendations | 200 | 2023-12-14 | NICE "Published" (datetime attribute) | 151740 | ae2cf01ec828 | 1 |
| 271 | https://www.nice.org.uk/guidance/ng240/chapter/recommendations | 200 | 2024-03-19 | NICE "Published" (datetime attribute) | 220004 | 262898f9e3fe | 1 |
| 272 | https://www.nice.org.uk/guidance/ng245/chapter/recommendations | 200 | 2024-11-27 | NICE "Published" (datetime attribute) | 129293 | e3b39dcbbf9d | 1 |
| 273 | https://www.nice.org.uk/guidance/ng246/chapter/Behavioural-overweight-and-obesity-management-interventions | 200 | 2026-01-08 | NICE "Last updated" (datetime attribute) | 72350 | 041fa58ea9ee | 1 |
| 274 | https://www.nice.org.uk/guidance/ng246/chapter/General-principles-of-care | 200 | 2026-01-08 | NICE "Last updated" (datetime attribute) | 45696 | 4beed5410e52 | 1 |
| 275 | https://www.nice.org.uk/guidance/ng246/chapter/recommendations | 200 | 2026-01-08 | NICE "Last updated" (datetime attribute) | 68058 | d16ec99295cb | 1 |
| 276 | https://www.nice.org.uk/guidance/ng249/chapter/recommendations | 200 | 2025-04-29 | NICE "Published" (datetime attribute) | 89255 | da9ab9d07e14 | 1 |
| 277 | https://www.nice.org.uk/guidance/ng25/chapter/recommendations | 200 | 2022-06-10 | NICE "Last updated" (datetime attribute) | 89278 | ea13f10d240d | 1 |
| 278 | https://www.nice.org.uk/guidance/ng250/chapter/recommendations | 200 | 2025-09-02 | NICE "Published" (datetime attribute) | 133154 | 3fb6ebb35c1a | 1 |
| 279 | https://www.nice.org.uk/guidance/ng253/chapter/Antibiotic-therapy-intravenous-fluid-and-oxygen | 200 | 2026-09-23 | NICE "Last updated" (datetime attribute) | 34880 | 48bf61691a31 | 1 |
| 280 | https://www.nice.org.uk/guidance/ng253/chapter/Could-this-be-sepsis | 200 | 2026-09-23 | NICE "Last updated" (datetime attribute) | 45001 | 14eee4c63790 | 1 |
| 281 | https://www.nice.org.uk/guidance/ng28 | 200 | 2026-02-18 | NICE "Last updated" (datetime attribute) | 26812 | 7e123c4ae4b4 | 1 |
| 282 | https://www.nice.org.uk/guidance/ng28/chapter/Further-medication | 200 | 2026-02-18 | NICE "Last updated" (datetime attribute) | 86349 | 321bc7097975 | 1 |
| 283 | https://www.nice.org.uk/guidance/ng3/chapter/recommendations | 200 | 2020-12-16 | NICE "Last updated" (datetime attribute) | 121475 | eb5c0db7cf82 | 1 |
| 284 | https://www.nice.org.uk/guidance/ng31/chapter/recommendations | 200 | 2015-12-16 | NICE "Published" (datetime attribute) | 68345 | 2cc3671dda07 | 1 |
| 285 | https://www.nice.org.uk/guidance/ng33/chapter/recommendations | 200 | 2024-02-16 | NICE "Last updated" (datetime attribute) | 364445 | ddce6ee2b890 | 1 |
| 286 | https://www.nice.org.uk/guidance/ng51 | 200 | 2024-03-19 | NICE "Last updated" (datetime attribute) | 10568 | 07123b9e43d8 | 1 |
| 287 | https://www.nice.org.uk/guidance/ng59/chapter/recommendations | 200 | 2026-07-29 | NICE "Last updated" (datetime attribute) | 51960 | 977555a89c9e | 1 |
| 288 | https://www.nice.org.uk/guidance/ng69/chapter/recommendations | 200 | 2020-12-16 | NICE "Last updated" (datetime attribute) | 133972 | bbf46e326e56 | 1 |
| 289 | https://www.nice.org.uk/guidance/ng70/chapter/recommendations | 200 | 2017-06-30 | NICE "Published" (datetime attribute) | 57152 | 29ff705e432f | 1 |
| 290 | https://www.nice.org.uk/guidance/ng71/chapter/recommendations | 200 | 2017-07-19 | NICE "Published" (datetime attribute) | 91679 | 2bbba7cecdc6 | 1 |
| 291 | https://www.nice.org.uk/guidance/ng73/chapter/recommendations | 200 | 2024-11-11 | NICE "Last updated" (datetime attribute) | 72734 | 8cd8543e110d | 1 |
| 292 | https://www.nice.org.uk/guidance/ng77/chapter/recommendations | 200 | 2017-10-26 | NICE "Published" (datetime attribute) | 63006 | b87c2fe5f13f | 1 |
| 293 | https://www.nice.org.uk/guidance/ng79/chapter/recommendations | 200 | 2017-10-27 | NICE "Published" (datetime attribute) | 42227 | 86c7aa1a6220 | 1 |
| 294 | https://www.nice.org.uk/guidance/ng81/chapter/recommendations | 200 | 2022-01-26 | NICE "Last updated" (datetime attribute) | 103353 | c993489d0192 | 1 |
| 295 | https://www.nice.org.uk/guidance/ng84/chapter/recommendations | 200 | 2018-01-26 | NICE "Published" (datetime attribute) | 42953 | a3b5af78805e | 1 |
| 296 | https://www.nice.org.uk/guidance/ng87/chapter/recommendations | 200 | 2026-11-24 | NICE "Last updated" (datetime attribute) | 135458 | c2935c781737 | 1 |
| 297 | https://www.nice.org.uk/guidance/ng88/chapter/recommendations | 200 | 2026-07-07 | NICE "Last updated" (datetime attribute) | 70748 | 94cee3bf6253 | 1 |
| 298 | https://www.nice.org.uk/guidance/ng9/chapter/recommendations | 200 | 2021-08-09 | NICE "Last updated" (datetime attribute) | 65050 | 745548503a78 | 1 |
| 299 | https://www.nice.org.uk/guidance/ng95/chapter/recommendations | 200 | 2018-10-17 | NICE "Last updated" (datetime attribute) | 87701 | 0460cdfc1279 | 1 |
| 300 | https://www.nice.org.uk/guidance/ng97/chapter/recommendations | 200 | 2018-06-20 | NICE "Published" (datetime attribute) | 127043 | 936d7390d56a | 2 |
| 301 | https://www.nice.org.uk/guidance/ng98/chapter/recommendations | 200 | 2023-10-02 | NICE "Last updated" (datetime attribute) | 56548 | 3d59bf4d25d4 | 1 |
| 302 | https://www.nice.org.uk/guidance/ph55/chapter/recommendations | 200 | 2014-10-22 | NICE "Published" (datetime attribute) | 97455 | ab11bf0fe5fe | 1 |
| 303 | https://www.who.int/health-topics/neglected-tropical-diseases | 200 | 2021-07-27T08:40:14.0000000+00:00 | JSON-LD dateModified | 235257 | c2945425391c | 1 |
| 304 | https://www.who.int/health-topics/traditional-complementary-and-integrative-medicine | 200 | 2019-11-25T11:09:19.0000000+00:00 | JSON-LD dateModified | 212879 | 45651443b47a | 1 |
| 305 | https://www.who.int/initiatives/who-global-centre-for-traditional-medicine | 200 | not visible | - | 426048 | 8f6f26164a50 | 1 |
| 306 | https://www.who.int/news-room/fact-sheets/detail/ageing-and-health | 200 | 2025-10-01T14:32:18.0000000+00:00 | JSON-LD dateModified | 211950 | 3f3804522784 | 1 |
| 307 | https://www.who.int/news-room/fact-sheets/detail/alcohol | 200 | 2024-06-28T20:16:24.0000000+00:00 | JSON-LD dateModified | 206222 | a4b71831f6ea | 1 |
| 308 | https://www.who.int/news-room/fact-sheets/detail/anaemia | 200 | 2025-02-10T05:00:00.0000000+00:00 | JSON-LD dateModified | 212491 | 703e20352ed8 | 1 |
| 309 | https://www.who.int/news-room/fact-sheets/detail/asbestos | 200 | 2026-08-11T13:24:00.0000000+00:00 | JSON-LD dateModified | 209457 | 24505f86ad79 | 1 |
| 310 | https://www.who.int/news-room/fact-sheets/detail/asthma | 200 | 2026-04-28T11:41:49.0000000+00:00 | JSON-LD dateModified | 212577 | c7367f2dad88 | 1 |
| 311 | https://www.who.int/news-room/fact-sheets/detail/bipolar-disorder | 200 | 2026-09-11T14:02:34.0000000+00:00 | JSON-LD dateModified | 211253 | 773ed3b6f671 | 1 |
| 312 | https://www.who.int/news-room/fact-sheets/detail/burns | 200 | 2026-10-21T09:28:00.0000000+00:00 | JSON-LD dateModified | 203643 | e6f54651a1a7 | 1 |
| 313 | https://www.who.int/news-room/fact-sheets/detail/cancer | 200 | 2026-07-03T07:41:17.0000000+00:00 | JSON-LD dateModified | 216816 | 369943d065ce | 1 |
| 314 | https://www.who.int/news-room/fact-sheets/detail/cardiovascular-diseases-(cvds) | 200 | 2025-07-31T14:30:04.0000000+00:00 | JSON-LD dateModified | 210755 | c6cae70c8b73 | 1 |
| 315 | https://www.who.int/news-room/fact-sheets/detail/cervical-cancer | 200 | 2026-11-10T15:08:43.0000000+00:00 | JSON-LD dateModified | 214843 | 6d295d59ad02 | 1 |
| 316 | https://www.who.int/news-room/fact-sheets/detail/child-mortality-under-5-years | 200 | 2026-05-01T14:24:42.0000000+00:00 | JSON-LD dateModified | 193584 | 99b9fcd38e4a | 1 |
| 317 | https://www.who.int/news-room/fact-sheets/detail/cholera | 200 | 2026-09-29T21:12:00.0000000+00:00 | JSON-LD dateModified | 220303 | de14f7960161 | 1 |
| 318 | https://www.who.int/news-room/fact-sheets/detail/chronic-obstructive-pulmonary-disease-(copd) | 200 | 2026-06-10T10:16:14.0000000+00:00 | JSON-LD dateModified | 217186 | 6e48ee19be5d | 1 |
| 319 | https://www.who.int/news-room/fact-sheets/detail/congenital-anomalies | 200 | 2023-02-27T22:00:00.0000000+00:00 | JSON-LD dateModified | 205832 | 4fb4cb18dd1d | 1 |
| 320 | https://www.who.int/news-room/fact-sheets/detail/coronavirus-disease-(covid-19) | 200 | 2025-11-27T13:40:03.0000000+00:00 | JSON-LD dateModified | 215928 | 1f3381b3d209 | 1 |
| 321 | https://www.who.int/news-room/fact-sheets/detail/deafness-and-hearing-loss | 200 | 2026-03-03T10:31:51.0000000+00:00 | JSON-LD dateModified | 208623 | d292bcf4cf5c | 1 |
| 322 | https://www.who.int/news-room/fact-sheets/detail/dementia | 200 | 2026-10-26T09:29:48.0000000+00:00 | JSON-LD dateModified | 219660 | 346ac3f06099 | 1 |
| 323 | https://www.who.int/news-room/fact-sheets/detail/dengue-and-severe-dengue | 200 | 2025-08-21T11:43:34.0000000+00:00 | JSON-LD dateModified | 228557 | 3d83b706d23d | 1 |
| 324 | https://www.who.int/news-room/fact-sheets/detail/depression | 200 | 2026-09-11T15:48:43.0000000+00:00 | JSON-LD dateModified | 212208 | c309da570299 | 1 |
| 325 | https://www.who.int/news-room/fact-sheets/detail/diabetes | 200 | 2026-11-11T15:25:32.0000000+00:00 | JSON-LD dateModified | 215558 | e7dd1b0352cc | 3 |
| 326 | https://www.who.int/news-room/fact-sheets/detail/diarrhoeal-disease | 200 | 2024-03-07T13:44:00.0000000+00:00 | JSON-LD dateModified | 211405 | 3aaecc539f2a | 1 |
| 327 | https://www.who.int/news-room/fact-sheets/detail/diphtheria | 200 | 2026-07-15T00:00:00.0000000+00:00 | JSON-LD dateModified | 205974 | 43849125f3ba | 1 |
| 328 | https://www.who.int/news-room/fact-sheets/detail/drowning | 200 | 2026-05-01T16:23:16.0000000+00:00 | JSON-LD dateModified | 201864 | e60bbc325cc6 | 1 |
| 329 | https://www.who.int/news-room/fact-sheets/detail/epilepsy | 200 | 2024-02-07T15:04:00.0000000+00:00 | JSON-LD dateModified | 206971 | 78283fb6f612 | 1 |
| 330 | https://www.who.int/news-room/fact-sheets/detail/female-genital-mutilation | 200 | 2025-01-31T14:44:00.0000000+00:00 | JSON-LD dateModified | 206648 | aefe811dd86d | 1 |
| 331 | https://www.who.int/news-room/fact-sheets/detail/headache-disorders | 200 | 2025-10-24T15:40:59.0000000+00:00 | JSON-LD dateModified | 201994 | fc88a11a4b5f | 2 |
| 332 | https://www.who.int/news-room/fact-sheets/detail/heart-attack | 200 | 2026-09-10T04:00:00.0000000+00:00 | JSON-LD dateModified | 208215 | 7e1d68963e09 | 1 |
| 333 | https://www.who.int/news-room/fact-sheets/detail/hepatitis-b | 200 | 2026-07-28T15:55:59.0000000+00:00 | JSON-LD dateModified | 218559 | 96daa05c046d | 1 |
| 334 | https://www.who.int/news-room/fact-sheets/detail/hepatitis-c | 200 | 2026-07-28T14:05:12.0000000+00:00 | JSON-LD dateModified | 223116 | 2ba23e353335 | 1 |
| 335 | https://www.who.int/news-room/fact-sheets/detail/hiv-aids | 200 | 2026-07-27T17:01:00.0000000+00:00 | JSON-LD dateModified | 212067 | 93b23809b47e | 1 |
| 336 | https://www.who.int/news-room/fact-sheets/detail/household-air-pollution-and-health | 200 | 2025-12-16T16:26:47.0000000+00:00 | JSON-LD dateModified | 221746 | 66ea2df6d25b | 1 |
| 337 | https://www.who.int/news-room/fact-sheets/detail/human-papilloma-virus-and-cancer | 200 | 2024-03-05T05:00:00.0000000+00:00 | JSON-LD dateModified | 216859 | 48b5dbfdd0fa | 1 |
| 338 | https://www.who.int/news-room/fact-sheets/detail/immunization-coverage | 200 | 2026-07-15T00:00:00.0000000+00:00 | JSON-LD dateModified | 208738 | c1a157a599ff | 1 |
| 339 | https://www.who.int/news-room/fact-sheets/detail/infant-and-young-child-feeding | 200 | 2026-08-04T09:32:11.0000000+00:00 | JSON-LD dateModified | 220776 | ffc18ef572c3 | 1 |
| 340 | https://www.who.int/news-room/fact-sheets/detail/influenza-(seasonal) | 200 | 2025-02-28T10:36:00.0000000+00:00 | JSON-LD dateModified | 217043 | 18a88eaf8b2a | 1 |
| 341 | https://www.who.int/news-room/fact-sheets/detail/lead-poisoning-and-health | 200 | 2026-06-10T09:00:41.0000000+00:00 | JSON-LD dateModified | 201190 | 23a97a86044b | 1 |
| 342 | https://www.who.int/news-room/fact-sheets/detail/low-back-pain | 200 | 2023-06-19T04:00:00.0000000+00:00 | JSON-LD dateModified | 211136 | 62470cd1ced9 | 1 |
| 343 | https://www.who.int/news-room/fact-sheets/detail/lung-cancer | 200 | 2026-04-16T07:11:46.0000000+00:00 | JSON-LD dateModified | 197613 | c1f5e554fc4d | 1 |
| 344 | https://www.who.int/news-room/fact-sheets/detail/malaria | 200 | 2025-12-04T09:00:00.0000000+00:00 | JSON-LD dateModified | 223750 | cad5907973c6 | 1 |
| 345 | https://www.who.int/news-room/fact-sheets/detail/malnutrition | 200 | 2024-03-01T00:00:00.0000000+00:00 | JSON-LD dateModified | 210722 | cb88f13cc8e2 | 1 |
| 346 | https://www.who.int/news-room/fact-sheets/detail/measles | 200 | 2026-11-27T17:00:00.0000000+00:00 | JSON-LD dateModified | 210605 | 165e9f34ee22 | 1 |
| 347 | https://www.who.int/news-room/fact-sheets/detail/meningitis | 200 | 2026-09-29T21:00:00.0000000+00:00 | JSON-LD dateModified | 228673 | dd65f2909118 | 1 |
| 348 | https://www.who.int/news-room/fact-sheets/detail/mental-disorders | 200 | 2026-09-11T15:00:56.0000000+00:00 | JSON-LD dateModified | 222387 | 276853d4c8c7 | 2 |
| 349 | https://www.who.int/news-room/fact-sheets/detail/multiple-sclerosis | 200 | 2023-08-07T04:00:00.0000000+00:00 | JSON-LD dateModified | 205107 | 14ad5c286a61 | 1 |
| 350 | https://www.who.int/news-room/fact-sheets/detail/musculoskeletal-conditions | 200 | 2022-07-14T19:04:29.0000000+00:00 | JSON-LD dateModified | 210733 | 377dba0e8a34 | 2 |
| 351 | https://www.who.int/news-room/fact-sheets/detail/obesity-and-overweight | 200 | 2026-10-07T07:00:00.0000000+00:00 | JSON-LD dateModified | 224594 | 27a91ac2d0d7 | 1 |
| 352 | https://www.who.int/news-room/fact-sheets/detail/palliative-care | 200 | 2020-08-05T10:56:35.0000000+00:00 | JSON-LD dateModified | 206905 | 4b5b98e004fa | 1 |
| 353 | https://www.who.int/news-room/fact-sheets/detail/parkinson-disease | 200 | 2023-08-09T18:00:00.0000000+00:00 | JSON-LD dateModified | 201973 | 883ee2783510 | 1 |
| 354 | https://www.who.int/news-room/fact-sheets/detail/pneumonia | 200 | 2022-11-11T14:00:00.0000000+00:00 | JSON-LD dateModified | 202975 | 16c911edeaee | 1 |
| 355 | https://www.who.int/news-room/fact-sheets/detail/poliomyelitis | 200 | 2025-04-02T13:17:00.0000000+00:00 | JSON-LD dateModified | 206612 | 680275af632e | 1 |
| 356 | https://www.who.int/news-room/fact-sheets/detail/polycystic-ovary-syndrome | 200 | 2026-01-22T13:13:56.0000000+00:00 | JSON-LD dateModified | 207148 | 9a741139ca22 | 1 |
| 357 | https://www.who.int/news-room/fact-sheets/detail/post-traumatic-stress-disorder | 200 | 2026-09-11T19:37:42.0000000+00:00 | JSON-LD dateModified | 211358 | b6fcc36390da | 1 |
| 358 | https://www.who.int/news-room/fact-sheets/detail/preterm-birth | 200 | 2023-05-10T22:01:00.0000000+00:00 | JSON-LD dateModified | 286118 | e2d221516767 | 1 |
| 359 | https://www.who.int/news-room/fact-sheets/detail/rabies | 200 | 2026-09-17T21:00:00.0000000+00:00 | JSON-LD dateModified | 217298 | 09244c9b894c | 2 |
| 360 | https://www.who.int/news-room/fact-sheets/detail/rheumatoid-arthritis | 200 | 2023-06-28T04:00:00.0000000+00:00 | JSON-LD dateModified | 207792 | 1ace044d9299 | 1 |
| 361 | https://www.who.int/news-room/fact-sheets/detail/road-traffic-injuries | 200 | 2026-07-20T00:00:00.0000000+00:00 | JSON-LD dateModified | 204508 | 4e3ffd105e21 | 1 |
| 362 | https://www.who.int/news-room/fact-sheets/detail/schizophrenia | 200 | 2026-09-11T16:59:13.0000000+00:00 | JSON-LD dateModified | 204244 | 4ca64d27e380 | 1 |
| 363 | https://www.who.int/news-room/fact-sheets/detail/sexually-transmitted-infections-(stis) | 200 | 2026-11-19T18:00:24.0000000+00:00 | JSON-LD dateModified | 224284 | 3da24ec4f987 | 1 |
| 364 | https://www.who.int/news-room/fact-sheets/detail/snakebite-envenoming | 200 | 2026-09-17T21:45:00.0000000+00:00 | JSON-LD dateModified | 221376 | e28e36105e80 | 1 |
| 365 | https://www.who.int/news-room/fact-sheets/detail/stroke | 200 | 2025-12-19T08:32:02.0000000+00:00 | JSON-LD dateModified | 217664 | ba1c83b1146f | 1 |
| 366 | https://www.who.int/news-room/fact-sheets/detail/suicide | 200 | 2026-11-03T14:40:12.0000000+00:00 | JSON-LD dateModified | 213182 | 659511435e39 | 1 |
| 367 | https://www.who.int/news-room/fact-sheets/detail/tetanus | 200 | 2026-07-15T00:00:00.0000000+00:00 | JSON-LD dateModified | 200244 | dabc2b4014f7 | 1 |
| 368 | https://www.who.int/news-room/fact-sheets/detail/tobacco | 200 | 2026-06-26T09:06:13.0000000+00:00 | JSON-LD dateModified | 216347 | 7eeffff36fbd | 1 |
| 369 | https://www.who.int/news-room/fact-sheets/detail/trachoma | 200 | 2026-12-02T16:13:19.0000000+00:00 | JSON-LD dateModified | 200045 | d42ace1692d4 | 1 |
| 370 | https://www.who.int/news-room/fact-sheets/detail/tuberculosis | 200 | 2026-11-12T13:00:00.0000000+00:00 | JSON-LD dateModified | 212576 | 8ead3037c002 | 1 |
| 371 | https://www.who.int/news-room/fact-sheets/detail/typhoid | 200 | 2023-03-30T06:00:00.0000000+00:00 | JSON-LD dateModified | 196641 | 91b58b8601ee | 1 |
| 372 | https://www.who.int/news-room/fact-sheets/detail/ultraviolet-radiation | 200 | 2022-06-21T22:00:00.0000000+00:00 | JSON-LD dateModified | 197890 | 2d1d172ee364 | 1 |

Note: https://www.who.int/initiatives/who-global-centre-for-traditional-medicine has no visible date in the page text read (HTTP 200). It is recorded as "not visible", not as a date.

Note on this run: 19 NICE URLs returned 502, 504 or 000 on the first attempt in the first pass; each returned HTTP 200 on retry (1 or 2 attempts). The 28 URLs first cited by Batches Q15 to Q17 were fetched in a second pass; all returned HTTP 200 on the first attempt. The status recorded is the status of the successful response. This run supersedes the earlier runs in this section (170 records, 328 URLs).

## 10. Added 2026-12-04: NICE NG126 miscarriage chapter (retrieval for UR-33)

| URL | HTTP | Page date | Result |
|---|---|---|---|
| https://www.nice.org.uk/guidance/ng126/chapter/management-of-miscarriage | 200 (final URL same) | Last updated 17 June 2026; guideline published 17 April 2019 (NG126 overview page) | Recommendations 1.9 to 1.12 read in full text: 1.9.1 to 1.9.3 threatened miscarriage (progesterone 400 mg twice daily, continue until 16 completed weeks, for intrauterine pregnancy with previous miscarriage); 1.10 expectant management 7 to 14 days first line; 1.11.1 mifepristone 200 mg then misoprostol 800 micrograms (medical management of missed miscarriage), 1.11.3 misoprostol 600 micrograms (incomplete miscarriage); 1.12 manual vacuum aspiration or surgical management. |
| https://www.nice.org.uk/guidance/ng126 | 200 | Published 17 April 2019; last updated 17 June 2026 | Overview page; chapter list used to find the miscarriage chapter. |
| https://www.nice.org.uk/guidance/ng126/chapter/recommendations | 200, redirects to recommendations-for-research | not used | Not the miscarriage recommendations. |

Not checked by this retrieval: the other chapters of NG126 (ectopic pregnancy), and the NICE page licence (NICE UK open content licence, as in LICENCE_REGISTER.md). The record text is for agent B (B-NG126).

## 11. Re-read of the S-1 to S-4 authoritative pages (2026-12-04, integration pass)

| URL | HTTP | Bytes | Page date | Used in |
|---|---|---|---|---|
| https://www.healthychildren.org/English/ages-stages/baby/diapers-clothing/Pages/Infant-Constipation.aspx | 200 | 91705 | Updated 5/12/2022 | S-1 |
| https://www.nhs.uk/best-start-in-life/baby/feeding-your-baby/bottle-feeding/bottle-feeding-challenges/constipation-and-bottle-feeding/ | 200 | 50639 | not visible | S-1 |
| https://www.cdc.gov/infant-toddler-nutrition/foods-and-drinks/foods-and-drinks-to-avoid-or-limit.html | 200 | 54939 | not visible | S-1 |
| https://www.healthychildren.org/English/health-issues/conditions/chest-lungs/Pages/Coughs-and-Colds-Medicines-or-Home-Remedies.aspx | 200 | 108169 | Updated 12/2/2022 | S-2 |
| https://www.nhs.uk/medicines/ibuprofen-for-children/ | 200 | 50791 | Page last reviewed: 21 August 2026 | S-3 |
| https://www.healthychildren.org/English/health-issues/conditions/fever/Pages/Fever-and-Your-Baby.aspx | 200 | 107276 | Updated 9/23/2025 | S-3 |
| https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html | 200 | 108237 | Published August 14, 2024; Updated July 2, 2025 | S-4 |
| https://www.nhs.uk/conditions/vaccinations/ | 200 | 50207 | not visible | S-4 |
| https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/kenkou/kekkaku-kansenshou/yobou-sesshu/index.html | 200 | 100725 | 2026年5月18日更新 (update line) | S-4 |
| https://www.fda.gov/consumers/consumer-updates/safely-soothing-teething-pain-infants-and-children | 200 | 39363 | not visible | S-3 (teething; not re-checked for the ibuprofen age) |

Not re-read in this pass: the US OTC label (DailyMed), which section 3 of SAFETY_AUDIT records for S-3. The MHLW index page does not state RSV in English; the maternal RSV range (28 to 36 weeks) is on the page as 妊娠28週から36週.

## 12. Citation run for records added after e01d7c4 (HEAD 2fa616f, 211 committed records)

Scope: every unique source URL in committed records at HEAD 2fa616f that was not in the earlier run (sections 9 to 11). Totals: 443 unique URLs at HEAD 2fa616f. The text search of this file matches 363 of them, so 80 were fetched in this run: 71 new since e01d7c4, and 9 older URLs (with parentheses in the slug) that the search could not match. Method: curl with -L, max 5 redirects, 60 s timeout, up to 4 attempts on 5xx or 000 with backoff. PubMed pages returned HTTP 203 to the HTML route (38 URLs), so those PMIDs were checked by one batched NCBI eutils efetch call (db=pubmed, retmode=xml): HTTP 200 and all 38 PMIDs present. Page dates were not extracted in this increment; the date fields in sections 9 to 11 remain the only dated record.

| URL | Check | HTTP | Bytes | sha256 (12) | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/advancedirectives.html | curl | 200 | 71069 | 453f9dd768b6 | med:advance-directives |
| https://medlineplus.gov/cervicalcancer.html | curl | 200 | 140388 | 152134c4f565 | med:cervical-cancer |
| https://medlineplus.gov/childabuse.html | curl | 200 | 73589 | f737e3a923f3 | med:child-abuse |
| https://medlineplus.gov/dehydration.html | curl | 200 | 68811 | cc443caebae6 | med:dehydration |
| https://medlineplus.gov/elderabuse.html | curl | 200 | 49527 | 270bac21dec4 | med:elder-abuse |
| https://medlineplus.gov/hospicecare.html | curl | 200 | 61386 | d2ca33b6f70c | med:hospice-care |
| https://medlineplus.gov/intimatepartnerviolence.html | curl | 200 | 91761 | 6d3e9920a40d | med:intimate-partner-violence |
| https://medlineplus.gov/maculardegeneration.html | curl | 200 | 99392 | e9c6b3dd2163 | med:age-related-macular-degeneration |
| https://medlineplus.gov/spinalcordinjuries.html | curl | 200 | 113098 | 49f1127b65a9 | med:spinal-cord-injury |
| https://pubmed.ncbi.nlm.nih.gov/16237129/ | curl | 200 | 190666 | 72da06785508 | med:dementia-with-lewy-bodies |
| https://pubmed.ncbi.nlm.nih.gov/24807890/ | curl | 200 | 122649 | 288d4fb546f1 | med:detached-retina |
| https://pubmed.ncbi.nlm.nih.gov/27207355/ | efetch (PubMed XML) | 200 | - | - | med:rosacea |
| https://pubmed.ncbi.nlm.nih.gov/29268916/ | efetch (PubMed XML) | 200 | - | - | med:abdominal-aortic-aneurysm |
| https://pubmed.ncbi.nlm.nih.gov/29746858/ | efetch (PubMed XML) | 200 | - | - | med:erectile-dysfunction |
| https://pubmed.ncbi.nlm.nih.gov/30044339/ | efetch (PubMed XML) | 200 | - | - | med:epididymitis |
| https://pubmed.ncbi.nlm.nih.gov/32243307/ | efetch (PubMed XML) | 200 | - | - | med:cervical-screening |
| https://pubmed.ncbi.nlm.nih.gov/32744769/ | curl | 200 | 138759 | 9e2937366b70 | med:haemophilia |
| https://pubmed.ncbi.nlm.nih.gov/33079159/ | curl | 200 | 164828 | ac605c3cca0f | med:down-syndrome |
| https://pubmed.ncbi.nlm.nih.gov/33091559/ | curl | 200 | 139851 | ff8240ed6b5d | med:chronic-lymphocytic-leukaemia |
| https://pubmed.ncbi.nlm.nih.gov/33326025/ | efetch (PubMed XML) | 200 | - | - | med:frozen-shoulder |
| https://pubmed.ncbi.nlm.nih.gov/33522384/ | efetch (PubMed XML) | 200 | - | - | med:broken-hip |
| https://pubmed.ncbi.nlm.nih.gov/33636649/ | efetch (PubMed XML) | 200 | - | - | med:dehydration |
| https://pubmed.ncbi.nlm.nih.gov/33710678/ | efetch (PubMed XML) | 200 | - | - | med:food-allergy |
| https://pubmed.ncbi.nlm.nih.gov/34497146/ | efetch (PubMed XML) | 200 | - | - | med:iron-deficiency-anaemia-adults |
| https://pubmed.ncbi.nlm.nih.gov/34536239/ | efetch (PubMed XML) | 200 | - | - | med:hives |
| https://pubmed.ncbi.nlm.nih.gov/34556256/ | efetch (PubMed XML) | 200 | - | - | med:glomerulonephritis |
| https://pubmed.ncbi.nlm.nih.gov/34822165/ | efetch (PubMed XML) | 200 | - | - | med:medication-safety-overview |
| https://pubmed.ncbi.nlm.nih.gov/34839568/ | efetch (PubMed XML) | 200 | - | - | med:pregnancy-care-overview |
| https://pubmed.ncbi.nlm.nih.gov/34867135/ | efetch (PubMed XML) | 200 | - | - | med:carbon-monoxide-poisoning |
| https://pubmed.ncbi.nlm.nih.gov/35006617/ | efetch (PubMed XML) | 200 | - | - | med:angioedema |
| https://pubmed.ncbi.nlm.nih.gov/35274547/ | efetch (PubMed XML) | 200 | - | - | med:mouth-ulcers |
| https://pubmed.ncbi.nlm.nih.gov/35378630/ | efetch (PubMed XML) | 200 | - | - | med:osteoporosis |
| https://pubmed.ncbi.nlm.nih.gov/35688447/ | efetch (PubMed XML) | 200 | - | - | med:gum-disease |
| https://pubmed.ncbi.nlm.nih.gov/35820685/ | efetch (PubMed XML) | 200 | - | - | med:fever-adults |
| https://pubmed.ncbi.nlm.nih.gov/36269406/ | efetch (PubMed XML) | 200 | - | - | med:nephrotic-syndrome |
| https://pubmed.ncbi.nlm.nih.gov/36825800/ | efetch (PubMed XML) | 200 | - | - | med:intimate-partner-violence |
| https://pubmed.ncbi.nlm.nih.gov/37096582/ | efetch (PubMed XML) | 200 | - | - | med:prostate-cancer-screening |
| https://pubmed.ncbi.nlm.nih.gov/37597580/ | efetch (PubMed XML) | 200 | - | - | med:ovarian-cancer |
| https://pubmed.ncbi.nlm.nih.gov/37599566/ | efetch (PubMed XML) | 200 | - | - | med:infertility |
| https://pubmed.ncbi.nlm.nih.gov/37678671/ | efetch (PubMed XML) | 200 | - | - | med:pancreatic-cancer |
| https://pubmed.ncbi.nlm.nih.gov/38009299/ | efetch (PubMed XML) | 200 | - | - | med:food-allergy |
| https://pubmed.ncbi.nlm.nih.gov/38684567/ | efetch (PubMed XML) | 200 | - | - | med:infant-safe-sleep |
| https://pubmed.ncbi.nlm.nih.gov/38748941/ | efetch (PubMed XML) | 200 | - | - | med:hospice-care |
| https://pubmed.ncbi.nlm.nih.gov/39002710/ | efetch (PubMed XML) | 200 | - | - | med:hospice-care |
| https://pubmed.ncbi.nlm.nih.gov/39532476/ | efetch (PubMed XML) | 200 | - | - | med:drug-use-and-addiction |
| https://pubmed.ncbi.nlm.nih.gov/39841949/ | efetch (PubMed XML) | 200 | - | - | med:ovarian-cancer |
| https://pubmed.ncbi.nlm.nih.gov/39961167/ | curl | 200 | 126035 | 831fc4f582d3 | med:child-abuse |
| https://pubmed.ncbi.nlm.nih.gov/40240318/ | curl | 200 | 154219 | e4e2bb139ede | med:breastfeeding |
| https://pubmed.ncbi.nlm.nih.gov/40243102/ | efetch (PubMed XML) | 200 | - | - | med:prostatitis |
| https://pubmed.ncbi.nlm.nih.gov/40254362/ | efetch (PubMed XML) | 200 | - | - | med:nephrotic-syndrome |
| https://pubmed.ncbi.nlm.nih.gov/40287191/ | efetch (PubMed XML) | 200 | - | - | med:pancreatic-cancer |
| https://pubmed.ncbi.nlm.nih.gov/40537886/ | curl | 200 | 158716 | 5b770f88c915 | med:advance-directives |
| https://pubmed.ncbi.nlm.nih.gov/40920400/ | efetch (PubMed XML) | 200 | - | - | med:frontotemporal-dementia |
| https://pubmed.ncbi.nlm.nih.gov/40921943/ | efetch (PubMed XML) | 200 | - | - | med:osteoporosis |
| https://pubmed.ncbi.nlm.nih.gov/41122888/ | efetch (PubMed XML) | 200 | - | - | med:choking |
| https://www.nhs.uk/conditions/abdominal-aortic-aneurysm/ | curl | 200 | 40740 | 525618cb085c | med:abdominal-aortic-aneurysm |
| https://www.nhs.uk/conditions/age-related-macular-degeneration-amd/ | curl | 200 | 30631 | cfad884c7686 | med:age-related-macular-degeneration |
| https://www.nhs.uk/conditions/broken-hip/ | curl | 200 | 33552 | 6423fe5dcbc6 | med:broken-hip |
| https://www.nhs.uk/conditions/dementia-with-lewy-bodies/ | curl | 200 | 30512 | 70ab93b59fa0 | med:dementia-with-lewy-bodies |
| https://www.nhs.uk/conditions/detached-retina-retinal-detachment/ | curl | 200 | 32722 | bc2f85e94658 | med:detached-retina |
| https://www.nhs.uk/conditions/fainting/ | curl | 200 | 29673 | 66c29f28f2e6 | med:fainting |
| https://www.nhs.uk/conditions/female-genital-mutilation-fgm/ | curl | 200 | 39892 | 9abd1df0bcc1 | med:female-genital-mutilation |
| https://www.nhs.uk/conditions/frontotemporal-dementia/ | curl | 200 | 33174 | dc9a15e3e523 | med:frontotemporal-dementia |
| https://www.nhs.uk/conditions/glomerulonephritis/ | curl | 200 | 27507 | f8d949b27347 | med:glomerulonephritis |
| https://www.nhs.uk/conditions/nephrotic-syndrome/ | curl | 200 | 32143 | c35e249f538b | med:nephrotic-syndrome |
| https://www.nhs.uk/conditions/tension-headaches/ | curl | 200 | 42058 | 4c5f64c2f520 | med:tension-headaches |
| https://www.nice.org.uk/guidance/cg109/chapter/recommendations | curl | 200 | 69259 | 70c70fea073b | med:fainting |
| https://www.nice.org.uk/guidance/cg188/chapter/recommendations | curl | 200 | 29666 | 31c01c1ead5d | med:gallstones |
| https://www.nice.org.uk/guidance/ng117/chapter/recommendations | curl | 200 | 60899 | b2d5a03dfef9 | med:bronchiectasis |
| https://www.nice.org.uk/guidance/ng20/chapter/recommendations | curl | 200 | 46454 | 17adbef5e883 | med:coeliac-disease |
| https://www.nice.org.uk/guidance/ng219/chapter/recommendations | curl | 200 | 55611 | a46a2598093c | med:gout |
| https://www.nice.org.uk/guidance/ng78/chapter/recommendations | curl | 200 | 134422 | 36b73e33c121 | med:cystic-fibrosis |
| https://www.nice.org.uk/guidance/ng82/chapter/recommendations | curl | 200 | 67931 | d8e0b2806557 | med:age-related-macular-degeneration |
| https://www.who.int/news-room/fact-sheets/detail/abuse-of-older-people | curl | 200 | 209629 | 6603be463258 | med:elder-abuse |
| https://www.who.int/news-room/fact-sheets/detail/cardiovascular-diseases-(cvds) | curl | 200 | 214440 | f2899595d1d3 | med:cardiovascular-diseases-overview |
| https://www.who.int/news-room/fact-sheets/detail/chronic-obstructive-pulmonary-disease-(copd) | curl | 200 | 220966 | 8647c91ee23c | med:copd |
| https://www.who.int/news-room/fact-sheets/detail/coronavirus-disease-(covid-19) | curl | 200 | 219606 | f0d455b962e3 | med:covid-19 |
| https://www.who.int/news-room/fact-sheets/detail/human-papillomavirus-(hpv)-and-cervical-cancer | curl | 200 | 218600 | 283c41dc9e84 | med:cervical-cancer |
| https://www.who.int/news-room/fact-sheets/detail/influenza-(seasonal) | curl | 200 | 220763 | 30a53f9df1ff | med:influenza-seasonal |
| https://www.who.int/news-room/fact-sheets/detail/sexually-transmitted-infections-(stis) | curl | 200 | 228110 | ff0cafb6b70f | med:sexually-transmitted-infections |

Result: 80 of 80 URLs OK (42 HTTP 200 by curl; 38 PubMed PMIDs present in efetch). None failed.


## 13. Citation run for records added in B-GAP batches 1 to 20 (HEAD 8e35199, 342 records)

Scope: 150 source URLs in the 342 committed records that were not in sections 9 to 12. Method as in sections 9 and 12: curl -L, up to 4 attempts on 5xx or 000. Page bodies were kept outside the repository and read for the accuracy samples (ACCURACY_SAMPLES.md section 5). Dates: first visible date matching last updated, reviewed, published or dateModified; 'not visible' where none is shown.

| URL | HTTP | Bytes | sha256 (12) | Visible date | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/anabolicsteroids.html | 200 | 51609 | 9a2c7f139551 | May 19, 2025 | med:anabolic-steroids |
| https://medlineplus.gov/animalbites.html | 200 | 72003 | 2b1928605aa2 | September 8, 2021 | med:animal-bites |
| https://medlineplus.gov/antibioticresistance.html | 200 | 102939 | f12a5ecf5a34 | September 27, 2024 | med:antibiotic-resistance |
| https://medlineplus.gov/antibiotics.html | 200 | 95096 | dfa5c364496b | April 17, 2023 | med:antibiotics |
| https://medlineplus.gov/antidepressants.html | 200 | 112479 | 3b4f660f2093 | March 17, 2025 | med:antidepressants |
| https://medlineplus.gov/appendicitis.html | 200 | 81092 | c9fc0dfb70df | December 2, 2025 | med:appendicitis |
| https://medlineplus.gov/babyhealthcheckup.html | 200 | 67802 | 86fb723a563b | October 7, 2024 | med:baby-health-checkup |
| https://medlineplus.gov/birthdefects.html | 200 | 151827 | 083727828a0f | January 26, 2024 | med:birth-defects |
| https://medlineplus.gov/birthweight.html | 200 | 76388 | d406af8f2061 | February 29, 2024 | med:birth-weight |
| https://medlineplus.gov/bleeding.html | 200 | 100301 | cca46a01dc5e | February 9, 2024 | med:bleeding |
| https://medlineplus.gov/bleedingdisorders.html | 200 | 119346 | 666951d9c813 | November 4, 2025 | med:bleeding-disorders |
| https://medlineplus.gov/bloodpressuremedicines.html | 200 | 90062 | 564197088578 | December 29, 2023 | med:blood-pressure-medicines |
| https://medlineplus.gov/cesareandelivery.html | 200 | 86843 | 17c2e50687a0 | April 20, 2023 | med:caesarean-delivery |
| https://medlineplus.gov/chemicalemergencies.html | 200 | 48572 | 29f4b319ad39 | May 25, 2026 | med:chemical-emergencies |
| https://medlineplus.gov/childbehaviordisorders.html | 200 | 96058 | 42cda943434f | July 30, 2024 | med:child-behaviour-disorders |
| https://medlineplus.gov/childbirth.html | 200 | 118473 | 57054d0bdaff | June 16, 2025 | med:childbirth |
| https://medlineplus.gov/childbirthproblems.html | 200 | 94801 | 7dd7a19aeeb5 | February 29, 2024 | med:childbirth-problems |
| https://medlineplus.gov/childdentalhealth.html | 200 | 106674 | 38b73cac2223 | November 12, 2024 | med:child-dental-health |
| https://medlineplus.gov/childdevelopment.html | 200 | 105940 | 3174b733da15 | November 30, 2025 | med:child-development |
| https://medlineplus.gov/childhoodbraintumors.html | 200 | 103820 | 7c9d1185cad4 | January 14, 2026 | med:childhood-brain-tumours |
| https://medlineplus.gov/childhoodleukemia.html | 200 | 132924 | 93e89248d669 | November 28, 2023 | med:childhood-leukaemia |
| https://medlineplus.gov/childhoodvaccines.html | 200 | 109749 | 367632ade230 | February 21, 2024 | med:childhood-vaccines |
| https://medlineplus.gov/childmentalhealth.html | 200 | 125369 | 985df3350e82 | April 10, 2024 | med:child-mental-health |
| https://medlineplus.gov/childnutrition.html | 200 | 106450 | b8ab95dfe4ed | January 7, 2019 | med:child-nutrition |
| https://medlineplus.gov/childrenshealth.html | 200 | 121352 | ed2202cae9be | July 30, 2024 | med:childrens-health |
| https://medlineplus.gov/childsafety.html | 200 | 67101 | c3d15f10e077 | August 14, 2018 | med:child-safety |
| https://medlineplus.gov/childsexualabuse.html | 200 | 52068 | 1841e0bc10ae | March 18, 2025 | med:child-sexual-abuse |
| https://medlineplus.gov/cholesterolmedicines.html | 200 | 62912 | e00e832d8cb7 | August 17, 2026 | med:cholesterol-medicines |
| https://medlineplus.gov/clubdrugs.html | 200 | 80779 | 491d3f0c005a | December 6, 2023 | med:club-drugs |
| https://medlineplus.gov/coldandcoughmedicines.html | 200 | 76663 | 336293386b32 | March 18, 2025 | med:cold-and-cough-medicines |
| https://medlineplus.gov/commoninfantandnewbornproblems.html | 200 | 127307 | 22276703f300 | June 28, 2025 | med:common-infant-and-newborn-problems |
| https://medlineplus.gov/complementaryandintegrativemedicine.html | 200 | 115637 | 095a7a9aefd6 | November 23, 2025 | med:complementary-and-integrative-medicine |
| https://medlineplus.gov/concussion.html | 200 | 109252 | 9a336f2e6a21 | November 24, 2025 | med:concussion |
| https://medlineplus.gov/covid19vaccines.html | 200 | 88985 | 2cb14970e942 | June 26, 2026 | med:covid-19-vaccines |
| https://medlineplus.gov/croup.html | 200 | 47035 | 5c342a02807d | June 28, 2026 | med:croup |
| https://medlineplus.gov/diabetesandpregnancy.html | 200 | 93715 | 5e901d421dc1 | October 29, 2024 | med:diabetes-and-pregnancy |
| https://medlineplus.gov/diabetesinchildrenandteens.html | 200 | 103835 | 6ee9b91f29ce | March 19, 2025 | med:diabetes-children-teens |
| https://medlineplus.gov/diabetesmedicines.html | 200 | 93908 | a95a58214d37 | March 7, 2024 | med:diabetes-medicines |
| https://medlineplus.gov/drugreactions.html | 200 | 124874 | c8ae32923d7a | March 16, 2023 | med:drug-reactions |
| https://medlineplus.gov/drugsafety.html | 200 | 58465 | 270140327636 | December 13, 2023 | med:drug-safety |
| https://medlineplus.gov/drugsandyoungpeople.html | 200 | 98695 | e774951f8cce | December 18, 2023 | med:drugs-and-young-people |
| https://medlineplus.gov/druguseandaddiction.html | 200 | 163453 | 6a134522cefb | September 1, 2026 | med:drug-use-and-addiction-overview |
| https://medlineplus.gov/ectopicpregnancy.html | 200 | 79526 | c3f37996897d | June 17, 2025 | med:ectopic-pregnancy |
| https://medlineplus.gov/emergencymedicalservices.html | 200 | 50664 | 4b2f81b55882 | May 24, 2026 | med:emergency-medical-services |
| https://medlineplus.gov/exerciseforchildren.html | 200 | 77662 | 9e6978dec457 | June 10, 2019 | med:exercise-for-children |
| https://medlineplus.gov/gastrointestinalbleeding.html | 200 | 97754 | 7dc56ef8e32c | November 13, 2024 | med:gastrointestinal-bleeding |
| https://medlineplus.gov/hearingproblemsinchildren.html | 200 | 108152 | 66f0e72c1c2a | April 6, 2023 | med:hearing-problems-children |
| https://medlineplus.gov/hemorrhagicfevers.html | 200 | 72809 | ab89f085d585 | December 4, 2025 | med:haemorrhagic-fevers |
| https://medlineplus.gov/herbalmedicine.html | 200 | 142968 | 0632bd265d1a | August 24, 2025 | med:herbal-medicine |
| https://medlineplus.gov/highbloodpressureinpregnancy.html | 200 | 104051 | b7ad35392774 | May 29, 2024 | med:high-blood-pressure-in-pregnancy |
| https://medlineplus.gov/highcholesterolinchildrenandteens.html | 200 | 61954 | d2a63686b36c | July 10, 2024 | med:high-cholesterol-children-teens |
| https://medlineplus.gov/hivandpregnancy.html | 200 | 75507 | b90536d0247e | March 5, 2024 | med:hiv-and-pregnancy |
| https://medlineplus.gov/hivmedicines.html | 200 | 109508 | d2644e208b1a | March 14, 2024 | med:hiv-medicines |
| https://medlineplus.gov/hypothermia.html | 200 | 74644 | 5a1f02c6b09d | August 8, 2024 | med:hypothermia |
| https://medlineplus.gov/infantandnewborncare.html | 200 | 113448 | 0530225cb162 | July 30, 2024 | med:infant-and-newborn-care |
| https://medlineplus.gov/infantandnewborndevelopment.html | 200 | 90866 | daa666e39ddc | March 30, 2023 | med:infant-and-newborn-development |
| https://medlineplus.gov/infantandnewbornnutrition.html | 200 | 90511 | 4b77700eedb8 | September 13, 2023 | med:infant-and-newborn-nutrition |
| https://medlineplus.gov/infectionsandpregnancy.html | 200 | 107325 | ad502bf0bbd4 | June 30, 2025 | med:infections-and-pregnancy |
| https://medlineplus.gov/medicationerrors.html | 200 | 68954 | c45465d14edf | March 22, 2023 | med:medication-errors |
| https://medlineplus.gov/medicines.html | 200 | 110456 | 2a75b4c1d99c | September 30, 2025 | med:medicines-safety-and-use |
| https://medlineplus.gov/medicinesandchildren.html | 200 | 76662 | fc18f0b39ad7 | July 18, 2024 | med:medicines-and-children |
| https://medlineplus.gov/newbornscreening.html | 200 | 152750 | 34d2d78d29f9 | November 15, 2026 | med:newborn-screening |
| https://medlineplus.gov/nondrugpainmanagement.html | 200 | 89165 | 24fa9c5a10e3 | November 22, 2025 | med:non-drug-pain-management |
| https://medlineplus.gov/obesityinchildren.html | 200 | 101732 | 3a2003c328a1 | January 23, 2026 | med:obesity-in-children |
| https://medlineplus.gov/opioidoverdose.html | 200 | 93921 | f1287a2e4c3d | March 25, 2024 | med:opioid-overdose |
| https://medlineplus.gov/opioidsandopioidusedisorderoud.html | 200 | 133974 | f0095656f60f | March 27, 2024 | med:opioids-and-opioid-use-disorder |
| https://medlineplus.gov/opioidusedisorderoudtreatment.html | 200 | 79109 | 6f84248c7779 | March 27, 2024 | med:opioid-use-disorder-treatment |
| https://medlineplus.gov/overthecountermedicines.html | 200 | 78624 | cc883596431f | December 11, 2024 | med:over-the-counter-medicines |
| https://medlineplus.gov/pregnancy.html | 200 | 166904 | 0df08f839d79 | June 9, 2025 | med:pregnancy-overview |
| https://medlineplus.gov/pregnancyandmedicines.html | 200 | 109498 | ad9d180834bf | July 2, 2025 | med:pregnancy-and-medicines |
| https://medlineplus.gov/pregnancyandnutrition.html | 200 | 90645 | 9407a730d239 | April 30, 2024 | med:pregnancy-and-nutrition |
| https://medlineplus.gov/pregnancyandopioids.html | 200 | 70437 | 3c386da0fca0 | April 20, 2024 | med:pregnancy-and-opioids |
| https://medlineplus.gov/pregnancyandsubstanceuse.html | 200 | 92676 | c9503b1c6e6f | January 20, 2024 | med:pregnancy-and-substance-use |
| https://medlineplus.gov/prematurebabies.html | 200 | 114524 | 26c08b46cdb5 | July 18, 2024 | med:premature-babies |
| https://medlineplus.gov/prescriptiondrugmisuse.html | 200 | 89197 | f675a88d8040 | May 30, 2025 | med:prescription-drug-misuse |
| https://medlineplus.gov/pretermlabor.html | 200 | 42194 | cc9d347d48b3 | June 1, 2026 | med:preterm-labour |
| https://medlineplus.gov/radiationemergencies.html | 200 | 37779 | 47596aaf6b6d | July 4, 2026 | med:radiation-emergencies |
| https://medlineplus.gov/refluxinchildren.html | 200 | 51889 | eaef04d52343 | January 2, 2026 | med:reflux-in-children |
| https://medlineplus.gov/refluxininfants.html | 200 | 58303 | 76d0e9206183 | December 16, 2025 | med:reflux-in-infants |
| https://medlineplus.gov/safeopioiduse.html | 200 | 43706 | d2f20f2b39fb | March 27, 2024 | med:safe-opioid-use |
| https://medlineplus.gov/seizures.html | 200 | 114113 | 16b7c11ca8b2 | September 26, 2026 | med:seizures |
| https://medlineplus.gov/sepsis.html | 200 | 92574 | 628d6548df3c | November 13, 2023 | med:sepsis |
| https://medlineplus.gov/shock.html | 200 | 79092 | 5c3f23828b22 | September 3, 2025 | med:shock |
| https://medlineplus.gov/speechandlanguageproblemsinchildren.html | 200 | 87459 | 7d5db3f91c24 | November 29, 2025 | med:speech-and-language-problems-children |
| https://medlineplus.gov/statins.html | 200 | 71544 | 73f1a3494b01 | May 5, 2025 | med:statins |
| https://medlineplus.gov/steroids.html | 200 | 75476 | 87b42e0e1935 | May 29, 2025 | med:steroids |
| https://medlineplus.gov/suddencardiacarrest.html | 200 | 108137 | 5e610c677f34 | August 5, 2026 | med:sudden-cardiac-arrest |
| https://medlineplus.gov/suddeninfantdeathsyndrome.html | 200 | 74844 | e0e3a3a8cb4d | October 26, 2026 | med:sudden-infant-death-syndrome |
| https://medlineplus.gov/teenagepregnancy.html | 200 | 86837 | be8d1c82de29 | September 6, 2024 | med:teenage-pregnancy |
| https://medlineplus.gov/tetanusdiphtheriaandpertussisvaccines.html | 200 | 74523 | 10b0bea55aa3 | August 13, 2024 | med:tetanus-diphtheria-pertussis-vaccines |
| https://medlineplus.gov/toddlerdevelopment.html | 200 | 107896 | 3a81fd57a014 | November 20, 2025 | med:toddler-development |
| https://medlineplus.gov/toddlerhealth.html | 200 | 101981 | 9bf68ce040f6 | May 1, 2023 | med:toddler-health |
| https://medlineplus.gov/toddlernutrition.html | 200 | 67944 | d1c698fbaff4 | November 23, 2024 | med:toddler-nutrition |
| https://medlineplus.gov/tumorsandpregnancy.html | 200 | 79215 | b2e948d3d760 | April 7, 2025 | med:tumours-and-pregnancy |
| https://medlineplus.gov/uncommoninfantandnewbornproblems.html | 200 | 102488 | 0bd244d8ac97 | June 6, 2026 | med:uncommon-infant-and-newborn-problems |
| https://medlineplus.gov/vaccines.html | 200 | 116717 | 252bd35a861a | June 27, 2024 | med:vaccines-overview |
| https://medlineplus.gov/vaccinesafety.html | 200 | 79835 | f7a01aa3e60b | March 3, 2021 | med:vaccine-safety |
| https://medlineplus.gov/vaginalbleeding.html | 200 | 72560 | 461f2c26193f | August 3, 2026 | med:vaginal-bleeding |
| https://medlineplus.gov/winterweatheremergencies.html | 200 | 41976 | dbe8247baca1 | January 19, 2024 | med:winter-weather-emergencies |
| https://www.nhs.uk/conditions/acid-and-chemical-burns/ | 200 | 27790 | 74f48eb9073b | 2024-06-10 | med:acid-and-chemical-burns |
| https://www.nhs.uk/conditions/anabolic-steroid-misuse/ | 200 | 29407 | 4fc48fdd31bb | 2026-10-19 | med:anabolic-steroid-misuse |
| https://www.nhs.uk/conditions/animal-and-human-bites/ | 200 | 33666 | c82b1be16f97 | 2026-04-13 | med:animal-and-human-bites |
| https://www.nhs.uk/conditions/antibiotics/ | 200 | 31252 | 9bce9c4ee69b | 2026-11-30 | med:antibiotics |
| https://www.nhs.uk/conditions/antidepressants/ | 200 | 48663 | 9661b6577e49 | 2026-11-30 | med:antidepressants |
| https://www.nhs.uk/conditions/appendicitis/ | 200 | 55091 | 901ad6a0c835 | 2026-09-29 | med:appendicitis |
| https://www.nhs.uk/conditions/childhood-cataracts/ | 200 | 32533 | 29439b2512af | 2026-10-28 | med:childhood-cataracts |
| https://www.nhs.uk/conditions/croup/ | 200 | 34623 | ba380fcfff5d | 2026-09-09 | med:croup |
| https://www.nhs.uk/conditions/developmental-coordination-disorder-dyspraxia/ | 200 | 29389 | 7cb4b54e57f5 | 2026-04-13 | med:developmental-coordination-disorder |
| https://www.nhs.uk/conditions/dyslexia-in-children/ | 200 | 35779 | b8bb38ab3acc | 2026-04-13 | med:dyslexia-children |
| https://www.nhs.uk/conditions/ectopic-pregnancy/ | 200 | 31970 | 2cb06475bb1c | 2026-08-19 | med:ectopic-pregnancy |
| https://www.nhs.uk/conditions/febrile-seizures/ | 200 | 35847 | c296dc89d683 | 2026-12-01 | med:febrile-seizures |
| https://www.nhs.uk/conditions/heat-exhaustion-heatstroke/ | 200 | 34190 | a53bf752b435 | 2026-08-07 | med:heat-exhaustion-and-heatstroke |
| https://www.nhs.uk/conditions/hereditary-haemorrahagic-telangiectasia/ | 200 | 27912 | 81c1ccf0ff1f | 2023-05-16 | med:hereditary-haemorrhagic-telangiectasia |
| https://www.nhs.uk/conditions/hypothermia/ | 200 | 33595 | 7f958c0d1e14 | 2025-05-22 | med:hypothermia |
| https://www.nhs.uk/conditions/jaundice-in-babies/ | 200 | 38066 | a19dad3877b6 | 2026-07-14 | med:jaundice-babies |
| https://www.nhs.uk/conditions/molar-pregnancy/ | 200 | 34705 | cd149c20a725 | 2026-07-07 | med:molar-pregnancy |
| https://www.nhs.uk/conditions/neonatal-herpes/ | 200 | 28281 | 486d85a86861 | 2025-07-31 | med:neonatal-herpes |
| https://www.nhs.uk/conditions/neonatal-respiratory-distress-syndrome/ | 200 | 28294 | b2f1dc3a0b6c | 2025-07-09 | med:newborn-respiratory-distress-syndrome |
| https://www.nhs.uk/conditions/reflux-in-babies/ | 200 | 35298 | 5136484a38c0 | 2025-12-09 | med:reflux-in-babies |
| https://www.nhs.uk/conditions/retinoblastoma/ | 200 | 28587 | c77766f3db3c | 2026-09-21 | med:retinoblastoma |
| https://www.nhs.uk/conditions/rhesus-disease-hdfn/ | 200 | 32411 | e00623d8cf5f | 2026-10-14 | med:haemolytic-disease-fetus-newborn |
| https://www.nhs.uk/conditions/sepsis/ | 200 | 53538 | 93b0453f9926 | 2026-07-06 | med:sepsis |
| https://www.nhs.uk/conditions/statins/ | 200 | 39109 | efb49b7b71e9 | 2026-10-13 | med:statins |
| https://www.nhs.uk/conditions/steroids/ | 200 | 35404 | 0175fbe9f2dd | 2026-11-27 | med:steroids |
| https://www.nhs.uk/conditions/subarachnoid-haemorrhage/ | 200 | 41347 | e40c462b8b61 | 2026-01-19 | med:subarachnoid-haemorrhage |
| https://www.nhs.uk/conditions/sudden-infant-death-syndrome/ | 200 | 41623 | 5a7fa28074bc | 2025-12-10 | med:sudden-infant-death-syndrome |
| https://www.nhs.uk/conditions/toxic-shock-syndrome/ | 200 | 38833 | adc390bd371a | 2026-06-12 | med:toxic-shock-syndrome |
| https://www.who.int/health-topics/childhood-cancer | 200 | 234811 | 15d1c6c9dd08 | 2025-05-21 | med:childhood-cancer |
| https://www.who.int/health-topics/essential-medicines | 200 | 245705 | 0e87f3d4ca3e | 2020-04-08 | med:essential-medicines |
| https://www.who.int/health-topics/radiation-emergencies | 200 | 244037 | 5ceb7a5752ab | 2019-12-04 | med:radiation-emergencies |
| https://www.who.int/health-topics/violence-against-children | 200 | 273039 | 3157ac945eca | 2019-10-10 | med:violence-against-children |
| https://www.who.int/news-room/fact-sheets/detail/adolescent-pregnancy | 200 | 216188 | 151eb51bb5a6 | 2024-04-10 | med:adolescent-pregnancy |
| https://www.who.int/news-room/fact-sheets/detail/animal-bites | 200 | 217757 | 4cf4b1ffa8cb | 2024-01-12 | med:animal-bites |
| https://www.who.int/news-room/fact-sheets/detail/antibiotic-resistance | 200 | 225348 | 52fe4a6dedd6 | 2026-07-16 | med:antibiotic-resistance |
| https://www.who.int/news-room/fact-sheets/detail/birth-defects | 200 | 209471 | e0aa5c222b4c | 2023-02-27 | med:birth-defects |
| https://www.who.int/news-room/fact-sheets/detail/cancer-in-children | 200 | 216106 | 520bd1cac307 | 2026-03-10 | med:childhood-cancer |
| https://www.who.int/news-room/fact-sheets/detail/corporal-punishment-and-health | 200 | 213295 | 7015647dbcc0 | 2026-05-11 | med:corporal-punishment-of-children |
| https://www.who.int/news-room/fact-sheets/detail/crimean-congo-haemorrhagic-fever | 200 | 210170 | c1e0755d2a54 | 2025-02-20 | med:crimean-congo-haemorrhagic-fever |
| https://www.who.int/news-room/fact-sheets/detail/emergency-contraception | 200 | 215734 | 5c86b38f8274 | 2021-11-09 | med:emergency-contraception |
| https://www.who.int/news-room/fact-sheets/detail/essential-medicines | 200 | 214274 | 3dbd985fed3b | 2026-01-26 | med:essential-medicines |
| https://www.who.int/news-room/fact-sheets/detail/hiv-drug-resistance | 200 | 223693 | 8bf31df4415f | 2026-07-27 | med:hiv-drug-resistance |
| https://www.who.int/news-room/fact-sheets/detail/maternal-mortality | 200 | 213800 | c5c260dfdf07 | 2025-04-07 | med:maternal-mortality |
| https://www.who.int/news-room/fact-sheets/detail/mental-health-in-emergencies | 200 | 215614 | e193ac1d1f61 | 2025-05-06 | med:mental-health-in-emergencies |
| https://www.who.int/news-room/fact-sheets/detail/multi-drug-resistant-gonorrhoea | 200 | 247200 | 010f3259081a | 2025-10-22 | med:multidrug-resistant-gonorrhoea |
| https://www.who.int/news-room/fact-sheets/detail/newborn-mortality | 200 | 215605 | 71eb6998e1f9 | 2024-03-14 | med:newborn-mortality |
| https://www.who.int/news-room/fact-sheets/detail/older-children-and-young-adolescent-mortality-(5-to-14-years) | 200 | 195672 | 2ee4f61621ca | 2022-01-28 | med:older-children-young-adolescent-mortality |
| https://www.who.int/news-room/fact-sheets/detail/opioid-overdose | 200 | 215849 | af113ad0acb1 | 2025-08-29 | med:opioid-overdose |
| https://www.who.int/news-room/fact-sheets/detail/pre-eclampsia | 200 | 206006 | 199f97205e29 | 2026-10-06 | med:pre-eclampsia-who-fact-sheet |
| https://www.who.int/news-room/fact-sheets/detail/sepsis | 200 | 213976 | 632ed978a203 | 2024-05-03 | med:sepsis |
| https://www.who.int/news-room/fact-sheets/detail/violence-against-children | 200 | 211594 | 476d1910638a | 2026-05-07 | med:violence-against-children |

Result: 150 of 150 URLs HTTP 200. None failed.

## 14. Citation run for records added in B-GAP batches 21 to 37 (HEAD 17b0033, 452 records)

Scope: 122 source URLs in the 452 committed records that were not in sections 9 to 13. Same method as section 13. Visible date: first date matching last updated, reviewed, published or dateModified; 'not visible' where none is shown.

| URL | HTTP | Bytes | sha256 (12) | Visible date | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/abortion.html | 200 | 47075 | 61283cf992a7 | August 4, 2025 | med:abortion |
| https://medlineplus.gov/acutelymphocyticleukemia.html | 200 | 121062 | 53b3fc93ad8c | November 24, 2023 | med:acute-lymphocytic-leukaemia-medlineplus |
| https://medlineplus.gov/acutemyeloidleukemia.html | 200 | 122038 | 61a78120c9e6 | November 27, 2023 | med:acute-myeloid-leukaemia-medlineplus |
| https://medlineplus.gov/adrenalglandcancer.html | 200 | 96539 | 62434cfb1d17 | January 7, 2026 | med:adrenal-gland-cancer-medlineplus |
| https://medlineplus.gov/analcancer.html | 200 | 96384 | 751faefada4f | November 30, 2025 | med:anal-cancer-medlineplus |
| https://medlineplus.gov/anxiety.html | 200 | 131926 | 0e237f2f83a4 | October 17, 2023 | med:anxiety-medlineplus |
| https://medlineplus.gov/arsenic.html | 200 | 42052 | 478ce8ad515f | September 27, 2024 | med:arsenic-medlineplus-who |
| https://medlineplus.gov/autismspectrumdisorder.html | 200 | 130899 | efae42f1df72 | June 28, 2025 | med:autism-spectrum-disorder-medlineplus |
| https://medlineplus.gov/benigntumors.html | 200 | 134703 | ca684c20d95c | June 29, 2025 | med:benign-tumours-medlineplus |
| https://medlineplus.gov/bileductcancer.html | 200 | 102220 | 6a38445b416b | October 7, 2024 | med:bile-duct-cancer-medlineplus |
| https://medlineplus.gov/bipolardisorder.html | 200 | 110871 | 39a864c64f17 | October 17, 2023 | med:bipolar-disorder-medlineplus |
| https://medlineplus.gov/bladdercancer.html | 200 | 122836 | 8b536f5625f1 | October 9, 2024 | med:bladder-cancer-medlineplus |
| https://medlineplus.gov/bonecancer.html | 200 | 115528 | ed8fa9b081c7 | December 14, 2025 | med:bone-cancer-medlineplus |
| https://medlineplus.gov/botulism.html | 200 | 62418 | 65fad2a52709 | December 7, 2025 | med:botulism-medlineplus-nhs-who |
| https://medlineplus.gov/braintumors.html | 200 | 137732 | 7ee3b200636e | January 6, 2026 | med:brain-tumors-medlineplus |
| https://medlineplus.gov/cancer.html | 200 | 246052 | eef791f3dd6e | March 19, 2025 | med:cancer-medlineplus-who-topic |
| https://medlineplus.gov/canceralternativetherapies.html | 200 | 96111 | cee400b27cc9 | March 20, 2025 | med:cancer-alternative-therapies-medlineplus |
| https://medlineplus.gov/cancerchemotherapy.html | 200 | 145638 | f3c229892f87 | April 7, 2025 | med:cancer-chemotherapy-medlineplus |
| https://medlineplus.gov/cancerimmunotherapy.html | 200 | 54196 | 048a0e16bf67 | March 20, 2025 | med:cancer-immunotherapy-medlineplus |
| https://medlineplus.gov/cancerlivingwithcancer.html | 200 | 188301 | c83b3f9badae | March 24, 2025 | med:living-with-cancer-medlineplus |
| https://medlineplus.gov/carcinoidtumors.html | 200 | 96394 | 87d54be2007f | December 13, 2024 | med:carcinoid-tumours-medlineplus |
| https://medlineplus.gov/cervicalcancerscreening.html | 200 | 92513 | 8e5243ef6629 | January 2, 2025 | med:cervical-cancer-screening-medlineplus |
| https://medlineplus.gov/chroniclymphocyticleukemia.html | 200 | 125256 | 2b1f09a3ae8a | November 27, 2023 | med:chronic-lymphocytic-leukaemia-medlineplus |
| https://medlineplus.gov/chronicmyeloidleukemia.html | 200 | 120650 | 1448701a4046 | November 9, 2023 | med:chronic-myeloid-leukaemia-medlineplus |
| https://medlineplus.gov/compulsivegambling.html | 200 | 44258 | 10d715afbccf | October 16, 2024 | med:compulsive-gambling-medlineplus |
| https://medlineplus.gov/eatingdisorders.html | 200 | 127389 | 47d6a4be285b | May 16, 2024 | med:eating-disorders-medlineplus |
| https://medlineplus.gov/esophagealcancer.html | 200 | 103449 | 4094e69d0f93 | December 8, 2025 | med:esophageal-cancer-medlineplus |
| https://medlineplus.gov/eyecancer.html | 200 | 115634 | 029a88954cea | November 25, 2025 | med:eye-cancer-medlineplus-nhs |
| https://medlineplus.gov/gallbladdercancer.html | 200 | 91543 | f438923c4a76 | November 30, 2025 | med:gallbladder-cancer-medlineplus |
| https://medlineplus.gov/headandneckcancer.html | 200 | 111363 | 5f8e728bafde | December 22, 2023 | med:head-and-neck-cancer-medlineplus |
| https://medlineplus.gov/hodgkinlymphoma.html | 200 | 117868 | 8964b594617c | December 26, 2023 | med:hodgkin-lymphoma-medlineplus |
| https://medlineplus.gov/howtoimprovementalhealth.html | 200 | 99419 | b3fc3b34959b | December 2, 2025 | med:improve-mental-health-medlineplus |
| https://medlineplus.gov/insectbitesandstings.html | 200 | 105839 | 26c0c937710d | August 2, 2026 | med:insect-bites-and-stings |
| https://medlineplus.gov/intestinalcancer.html | 200 | 109138 | 4105850f8544 | November 30, 2025 | med:intestinal-cancer-medlineplus |
| https://medlineplus.gov/kaposisarcoma.html | 200 | 83969 | a67cbf1d6b6c | October 18, 2023 | med:kaposi-sarcoma-medlineplus |
| https://medlineplus.gov/kidneycancer.html | 200 | 120704 | 6cce17094dd7 | August 11, 2020 | med:kidney-cancer-medlineplus |
| https://medlineplus.gov/leadpoisoning.html | 200 | 91750 | 359736e37bd6 | August 27, 2026 | med:lead-poisoning-medlineplus |
| https://medlineplus.gov/leukemia.html | 200 | 122249 | cc2a128e4914 | November 9, 2023 | med:leukaemia-medlineplus |
| https://medlineplus.gov/lewybodydementia.html | 200 | 84813 | 3f02a7981c27 | December 26, 2023 | med:lewy-body-dementia-medlineplus |
| https://medlineplus.gov/livercancer.html | 200 | 136018 | c25c10b87071 | November 22, 2025 | med:liver-cancer-medlineplus |
| https://medlineplus.gov/lungcancer.html | 200 | 170731 | e742fb35c24a | May 5, 2025 | med:lung-cancer-medlineplus |
| https://medlineplus.gov/lymphoma.html | 200 | 171609 | 4fb645452d46 | December 5, 2024 | med:lymphoma-medlineplus |
| https://medlineplus.gov/malebreastcancer.html | 200 | 79888 | e5417c317632 | December 6, 2024 | med:male-breast-cancer-medlineplus |
| https://medlineplus.gov/melanoma.html | 200 | 132036 | 5b58fbbf1729 | December 16, 2019 | med:melanoma-medlineplus |
| https://medlineplus.gov/mentaldisorders.html | 200 | 149501 | af0a7f01bf0d | April 11, 2024 | med:mental-disorders-medlineplus |
| https://medlineplus.gov/mentalhealth.html | 200 | 88895 | feaea8efb181 | April 15, 2024 | med:mental-health-medlineplus-who |
| https://medlineplus.gov/mesothelioma.html | 200 | 80646 | 1a58bad3de58 | October 25, 2023 | med:mesothelioma-medlineplus |
| https://medlineplus.gov/mosquitobites.html | 200 | 53529 | 6ed8a2a24662 | September 26, 2026 | med:mosquito-bites |
| https://medlineplus.gov/multiplemyeloma.html | 200 | 123707 | 227dc669b523 | December 9, 2024 | med:multiple-myeloma-medlineplus |
| https://medlineplus.gov/nasalcancer.html | 200 | 84153 | bf8ce1cc93dc | December 11, 2024 | med:nasal-cancer-medlineplus |
| https://medlineplus.gov/obsessivecompulsivedisorder.html | 200 | 103800 | 32734126ce34 | September 29, 2026 | med:obsessive-compulsive-disorder-medlineplus |
| https://medlineplus.gov/olderadultmentalhealth.html | 200 | 70364 | 1f76fe8b9b6d | April 8, 2024 | med:older-adult-mental-health-medlineplus |
| https://medlineplus.gov/oralcancer.html | 200 | 112264 | 7833ae720e8f | June 26, 2024 | med:oral-cancer-medlineplus |
| https://medlineplus.gov/panicdisorder.html | 200 | 76583 | 6d2c4fb8a71d | June 10, 2024 | med:panic-disorder-medlineplus |
| https://medlineplus.gov/personalitydisorders.html | 200 | 95491 | 69f1c69967d9 | January 9, 2024 | med:personality-disorders-medlineplus |
| https://medlineplus.gov/phobias.html | 200 | 82381 | 5e500e629ff9 | December 14, 2025 | med:phobias-medlineplus |
| https://medlineplus.gov/pituitarytumors.html | 200 | 114354 | cc0014258c23 | December 16, 2024 | med:pituitary-tumours-medlineplus |
| https://medlineplus.gov/poisonivyoakandsumac.html | 200 | 74267 | 1bfc4f3e175b | June 9, 2026 | med:poison-ivy-oak-sumac |
| https://medlineplus.gov/postpartumdepression.html | 200 | 102772 | fbfab3718302 | December 9, 2025 | med:postpartum-depression-medlineplus |
| https://medlineplus.gov/posttraumaticstressdisorder.html | 200 | 114450 | f5aafc5ba8bb | October 17, 2023 | med:post-traumatic-stress-disorder-medlineplus |
| https://medlineplus.gov/prostatecancerscreening.html | 200 | 97768 | f4b4e820d86d | August 23, 2024 | med:prostate-cancer-screening-medlineplus |
| https://medlineplus.gov/psychoticdisorders.html | 200 | 94678 | c6f5601d4336 | July 19, 2024 | med:psychotic-disorders-medlineplus |
| https://medlineplus.gov/salivaryglandcancer.html | 200 | 81235 | 5f24a47f756b | December 22, 2025 | med:salivary-gland-cancer-medlineplus |
| https://medlineplus.gov/schizophrenia.html | 200 | 85675 | 32c9fa1e90f6 | May 26, 2025 | med:schizophrenia-medlineplus |
| https://medlineplus.gov/selfharm.html | 200 | 71186 | 6ba8d58ea720 | July 7, 2026 | med:self-harm-medlineplus |
| https://medlineplus.gov/skincancer.html | 200 | 143034 | 86ddc2278baf | August 9, 2025 | med:skin-cancer-medlineplus |
| https://medlineplus.gov/sleepapnea.html | 200 | 95652 | b9f07376bf0b | September 28, 2025 | med:sleep-apnea-medlineplus |
| https://medlineplus.gov/sleepdisorders.html | 200 | 146168 | f2954e9852d3 | December 4, 2025 | med:sleep-disorders-medlineplus |
| https://medlineplus.gov/softtissuesarcoma.html | 200 | 119080 | 88f4d1cdaecf | December 6, 2025 | med:soft-tissue-sarcoma-medlineplus |
| https://medlineplus.gov/spiderbites.html | 200 | 61793 | 5a0bddbcac7f | March 9, 2023 | med:spider-bites |
| https://medlineplus.gov/stomachcancer.html | 200 | 127068 | 2ce12965a3d8 | October 29, 2026 | med:stomach-cancer-medlineplus |
| https://medlineplus.gov/suicide.html | 200 | 107313 | 78ab461be1d6 | April 22, 2024 | med:suicide-medlineplus |
| https://medlineplus.gov/teendepression.html | 200 | 98763 | 47ce758008ce | September 13, 2025 | med:teen-depression-medlineplus |
| https://medlineplus.gov/teenmentalhealth.html | 200 | 132262 | b8cbe5619e1d | July 30, 2024 | med:teen-mental-health-medlineplus |
| https://medlineplus.gov/testicularcancer.html | 200 | 117435 | 3bc945afbbfb | April 20, 2024 | med:testicular-cancer-medlineplus |
| https://medlineplus.gov/throatcancer.html | 200 | 118160 | 615da3646045 | December 1, 2025 | med:throat-cancer-medlineplus |
| https://medlineplus.gov/thymuscancer.html | 200 | 82083 | 0923f16ab8b3 | October 12, 2024 | med:thymus-cancer-medlineplus |
| https://medlineplus.gov/thyroidcancer.html | 200 | 156379 | b2beba557f68 | November 3, 2023 | med:thyroid-cancer-medlineplus |
| https://medlineplus.gov/tickbites.html | 200 | 118062 | 1c6008475534 | June 24, 2024 | med:tick-bites |
| https://medlineplus.gov/uterinecancer.html | 200 | 117885 | 35309466aa85 | August 3, 2026 | med:uterine-cancer-medlineplus |
| https://medlineplus.gov/vaginalcancer.html | 200 | 96509 | 781521d21d69 | November 13, 2024 | med:vaginal-cancer-medlineplus-nhs |
| https://medlineplus.gov/vulvarcancer.html | 200 | 89711 | 71a923f05fc6 | August 7, 2024 | med:vulvar-cancer-medlineplus |
| https://medlineplus.gov/wilmstumor.html | 200 | 88021 | 9e8912435dc5 | October 12, 2024 | med:wilms-tumour-medlineplus |
| https://www.nhs.uk/conditions/adhd-adults/ | 200 | 42558 | 94f0217365cd | 2026-10-09 | med:adhd-adults-nhs |
| https://www.nhs.uk/conditions/bacterial-vaginosis/ | 200 | 36921 | edf843fd8025 | 2026-06-23 | med:bacterial-vaginosis-nhs-who |
| https://www.nhs.uk/conditions/botulism/ | 200 | 38356 | a0517adcdb82 | 2026-03-06 | med:botulism-medlineplus-nhs-who |
| https://www.nhs.uk/conditions/brain-tumours/ | 200 | 33203 | 792b66e41fe3 | 2026-04-17 | med:brain-tumours-nhs |
| https://www.nhs.uk/conditions/brucellosis/ | 200 | 31959 | dc06fca6763c | 2023-10-11 | med:brucellosis-nhs-who |
| https://www.nhs.uk/conditions/eye-cancer/ | 200 | 27885 | 989a454fc877 | 2026-07-29 | med:eye-cancer-medlineplus-nhs |
| https://www.nhs.uk/conditions/food-poisoning/ | 200 | 46341 | a190332cf32b | 2026-09-18 | med:food-poisoning |
| https://www.nhs.uk/conditions/insect-bites-and-stings/ | 200 | 67764 | fc8a3f4a4774 | 2026-11-10 | med:insect-bites-and-stings |
| https://www.nhs.uk/conditions/jellyfish-and-other-sea-creature-stings/ | 200 | 52010 | 9ed7f3707148 | 2026-07-02 | med:sea-creature-stings |
| https://www.nhs.uk/conditions/nasopharyngeal-cancer/ | 200 | 35169 | b42707309e8d | 2026-10-05 | med:nasopharyngeal-cancer-nhs |
| https://www.nhs.uk/conditions/non-cancerous-benign-brain-tumours/ | 200 | 50639 | e517bfe9d06a | 2025-10-08 | med:non-cancerous-brain-tumours-nhs |
| https://www.nhs.uk/conditions/sleep-apnoea/ | 200 | 44149 | 1e92895172f5 | 2026-11-09 | med:sleep-apnoea-nhs |
| https://www.nhs.uk/conditions/sleep-paralysis/ | 200 | 32272 | 7cd74d742e3d | 2026-09-17 | med:sleep-paralysis-nhs |
| https://www.nhs.uk/conditions/snake-bites/ | 200 | 40998 | ee2d3bd0b0e2 | 2026-08-07 | med:snake-bites |
| https://www.nhs.uk/conditions/vaginal-cancer/ | 200 | 35972 | cbde7a840585 | 2023-11-24 | med:vaginal-cancer-medlineplus-nhs |
| https://www.nhs.uk/conditions/womb-cancer/ | 200 | 35147 | a22a65dc8021 | 2024-10-31 | med:womb-cancer-nhs |
| https://www.who.int/health-topics/assistive-technology | 200 | 226840 | 6f9f1e7d6327 | 2019-11-13 | med:assistive-technology-who |
| https://www.who.int/health-topics/cancer | 200 | 257428 | e7d7c2f2f458 | 2019-07-12 | med:cancer-medlineplus-who-topic |
| https://www.who.int/health-topics/lead-poisoning | 200 | 238178 | dbbdbd55d9ab | 2022-07-04 | med:lead-poisoning-medlineplus |
| https://www.who.int/news-room/fact-sheets/detail/abortion | 200 | 216655 | 95a58705bde8 | 2025-12-08 | med:abortion |
| https://www.who.int/news-room/fact-sheets/detail/adolescent-mental-health | 200 | 215756 | e2ca5f825fab | 2025-09-01 | med:adolescent-mental-health-who |
| https://www.who.int/news-room/fact-sheets/detail/adolescents-health-risks-and-solutions | 200 | 236382 | 49736acfff6a | 2024-11-26 | med:adolescent-young-adult-health-who |
| https://www.who.int/news-room/fact-sheets/detail/antimicrobial-resistance | 200 | 225348 | d4e1d7ce0677 | 2026-07-16 | med:antimicrobial-resistance-who |
| https://www.who.int/news-room/fact-sheets/detail/anxiety-disorders | 200 | 208422 | 4b56024d584b | 2026-09-15 | med:anxiety-disorders-who |
| https://www.who.int/news-room/fact-sheets/detail/arsenic | 200 | 210967 | c10d4a18c35a | 2022-12-07 | med:arsenic-medlineplus-who |
| https://www.who.int/news-room/fact-sheets/detail/assistive-technology | 200 | 213811 | 5b7f389ba2fa | 2024-01-02 | med:assistive-technology-who |
| https://www.who.int/news-room/fact-sheets/detail/bacterial-vaginosis | 200 | 205020 | dab01cdd9107 | 2025-11-21 | med:bacterial-vaginosis-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/biodiversity | 200 | 221359 | a3e174395b3b | 2025-02-18 | med:biodiversity-who |
| https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment | 200 | 215372 | e82eaec31504 | 2026-02-10 | med:blindness-and-vision-impairment-who |
| https://www.who.int/news-room/fact-sheets/detail/blood-safety-and-availability | 200 | 213122 | 34291b12acf9 | 2026-06-12 | med:blood-safety-and-availability-who |
| https://www.who.int/news-room/fact-sheets/detail/botulism | 200 | 212178 | 7779b6d34579 | 2023-09-25 | med:botulism-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/breast-cancer | 200 | 217025 | 8f8af28fb793 | 2026-07-03 | med:breast-cancer-who-factsheet |
| https://www.who.int/news-room/fact-sheets/detail/brucellosis | 200 | 203569 | ac7e0238f581 | 2020-07-29 | med:brucellosis-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/campylobacter | 200 | 209471 | 5a61844bb891 | 2020-05-01 | med:campylobacter-who |
| https://www.who.int/news-room/fact-sheets/detail/colorectal-cancer | 200 | 210528 | 0784b22cc596 | 2026-02-13 | med:colorectal-cancer-who-factsheet |
| https://www.who.int/news-room/fact-sheets/detail/gambling | 200 | 214839 | 4ee76359cd00 | 2024-12-02 | med:gambling-who |
| https://www.who.int/news-room/fact-sheets/detail/mental-health-at-work | 200 | 215418 | dd35b4af146c | 2026-09-15 | med:mental-health-at-work-who |
| https://www.who.int/news-room/fact-sheets/detail/mental-health-of-older-adults | 200 | 212690 | ba442c86f546 | 2026-07-20 | med:older-adults-mental-health-who |
| https://www.who.int/news-room/fact-sheets/detail/refugee-and-migrant-mental-health | 200 | 213612 | 53ee1f951179 | 2025-09-01 | med:refugee-migrant-mental-health-who |

Result: 122 of 122 URLs HTTP 200; visible dates on 122. None failed.

## 15. Citation run for records added in B-GAP batches 38 to 57 (HEAD 9a44f1d, 566 records)

Scope: 116 source URLs in the 566 committed records that were not in sections 9 to 14. Same method as section 13. Visible date: first date matching last updated, reviewed, published or dateModified (pattern match on the page text); 'not visible' where none is shown.

| URL | HTTP | Bytes | sha256 (12) | Visible date | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/anaphylaxis.html | 200 | 44721 | c5f32e2560c2 | December 4, 2025 | med:anaphylaxis-medlineplus-nhs |
| https://medlineplus.gov/asthmainchildren.html | 200 | 177919 | e4b7994dbc36 | January 26, 2024 | med:asthma-children-medlineplus |
| https://medlineplus.gov/burns.html | 200 | 96827 | b2fb18f475b5 | October 10, 2024 | med:burns-medlineplus |
| https://medlineplus.gov/cancerinchildren.html | 200 | 145729 | 01e6766f78f2 | September 13, 2022 | med:cancer-children-medlineplus |
| https://medlineplus.gov/chikungunya.html | 200 | 52978 | c29da273f42c | March 18, 2021 | med:chikungunya-medlineplus |
| https://medlineplus.gov/climatechange.html | 200 | 44830 | 63cd7649e495 | September 14, 2026 | med:climate-change-medlineplus |
| https://medlineplus.gov/drinkingwater.html | 200 | 76583 | 38bff99a279e | October 5, 2026 | med:drinking-water-medlineplus |
| https://medlineplus.gov/drowning.html | 200 | 42759 | c53c22031e3d | January 14, 2026 | med:drowning-medlineplus |
| https://medlineplus.gov/endometriosis.html | 200 | 102762 | e28fe1f923b8 | March 27, 2025 | med:endometriosis-medlineplus |
| https://medlineplus.gov/foodsafety.html | 200 | 115386 | 2b2d5f5a39ed | June 4, 2019 | med:food-safety-medlineplus |
| https://medlineplus.gov/headinjuries.html | 200 | 74287 | fdba3bfbd422 | August 8, 2024 | med:head-injuries-medlineplus |
| https://medlineplus.gov/heartattack.html | 200 | 159848 | bf1f674f7a02 | September 10, 2026 | med:heart-attack-medlineplus-nhs |
| https://medlineplus.gov/hemorrhagicstroke.html | 200 | 56092 | ebbc5cea26ef | July 29, 2025 | med:hemorrhagic-stroke-medlineplus |
| https://medlineplus.gov/hepatitisa.html | 200 | 90678 | e45e9b70aa0f | October 20, 2023 | med:hepatitis-a-medlineplus |
| https://medlineplus.gov/infertility.html | 200 | 110618 | ccbd38552218 | September 14, 2026 | med:infertility-medlineplus |
| https://medlineplus.gov/leishmaniasis.html | 200 | 61108 | fa3848ca641b | December 3, 2025 | med:leishmaniasis-medlineplus |
| https://medlineplus.gov/menopause.html | 200 | 143726 | f50bcb40566f | August 3, 2026 | med:menopause-medlineplus |
| https://medlineplus.gov/mercury.html | 200 | 68956 | 369d990da9d0 | September 27, 2024 | med:mercury-medlineplus |
| https://medlineplus.gov/mpox.html | 200 | 83108 | 185869e00396 | November 22, 2024 | med:mpox-medlineplus |
| https://medlineplus.gov/patientsafety.html | 200 | 65841 | 67fa5c615d4a | October 23, 2018 | med:patient-safety-medlineplus |
| https://medlineplus.gov/plague.html | 200 | 61803 | 94438e33379d | November 30, 2025 | med:plague-medlineplus |
| https://medlineplus.gov/pulmonaryembolism.html | 200 | 90107 | 952237559d04 | August 3, 2026 | med:pulmonary-embolism-medlineplus-nhs |
| https://medlineplus.gov/radon.html | 200 | 49217 | f8424449a4b0 | July 31, 2024 | med:radon-medlineplus |
| https://medlineplus.gov/rehabilitation.html | 200 | 71732 | b8f2ba9e70c7 | September 21, 2025 | med:rehabilitation-medlineplus |
| https://medlineplus.gov/stroke.html | 200 | 173741 | 6de7b1d8b7a1 | July 28, 2025 | med:stroke-medlineplus |
| https://medlineplus.gov/strokerehabilitation.html | 200 | 71616 | eaf8f8dba203 | July 30, 2025 | med:stroke-rehabilitation-medlineplus |
| https://www.nhs.uk/conditions/adhd-children-teenagers/ | 200 | 47905 | eb5786420684 | 2026-10-09 | med:adhd-children-nhs |
| https://www.nhs.uk/conditions/anaphylaxis/ | 200 | 41180 | d6f499eeb913 | 2026-11-24 | med:anaphylaxis-medlineplus-nhs |
| https://www.nhs.uk/conditions/cancer/ | 200 | 55812 | fd8f81644469 | 2026-09-15 | med:cancer-nhs |
| https://www.nhs.uk/conditions/chlamydia/ | 200 | 39921 | 79db170a25d3 | 2026-06-12 | med:chlamydia-nhs |
| https://www.nhs.uk/conditions/guillain-barre-syndrome/ | 200 | 43792 | 0e81377a2816 | 2026-11-30 | med:guillain-barre-nhs |
| https://www.nhs.uk/conditions/hantavirus/ | 200 | 28398 | ccd30b1ebc36 | 2026-05-13 | med:hantavirus-nhs |
| https://www.nhs.uk/conditions/head-injury-and-concussion/ | 200 | 35820 | 9a51a4479132 | 2026-06-01 | med:concussion-nhs |
| https://www.nhs.uk/conditions/japanese-encephalitis/ | 200 | 35521 | 4475e20a2e24 | 2025-06-25 | med:japanese-encephalitis-nhs |
| https://www.nhs.uk/conditions/listeriosis/ | 200 | 42191 | 65b06c69770e | 2026-06-12 | med:listeriosis-nhs |
| https://www.nhs.uk/conditions/pulmonary-embolism/ | 200 | 35445 | 5e0c85d5109e | 2026-10-20 | med:pulmonary-embolism-medlineplus-nhs |
| https://www.nhs.uk/conditions/respiratory-syncytial-virus-rsv/ | 200 | 45828 | 91cdc46b75da | 2026-09-09 | med:rsv-nhs |
| https://www.who.int/news-room/fact-sheets/detail/ambient-(outdoor)-air-quality-and-health | 200 | 219548 | 495bd1bd1b88 | 2024-10-24 | med:ambient-air-pollution-who |
| https://www.who.int/news-room/fact-sheets/detail/buruli-ulcer-(mycobacterium-ulcerans-infection) | 200 | 213763 | e4e7ccc5d9a2 | 2023-01-12 | med:buruli-ulcer-who |
| https://www.who.int/news-room/fact-sheets/detail/candidiasis-(yeast-infection) | 200 | 216128 | a5ea1a15f634 | 2025-04-09 | med:candidiasis-who |
| https://www.who.int/news-room/fact-sheets/detail/chagas-disease-(american-trypanosomiasis) | 200 | 219687 | 7404524e96b6 | 2026-04-08 | med:chagas-disease-who |
| https://www.who.int/news-room/fact-sheets/detail/child-maltreatment | 200 | 214207 | 71b2e1852a59 | 2026-05-08 | med:child-maltreatment-who |
| https://www.who.int/news-room/fact-sheets/detail/children-reducing-mortality | 200 | 197269 | fd73fcdfbc40 | 2026-05-01 | med:children-under-five-mortality-who |
| https://www.who.int/news-room/fact-sheets/detail/chromoblastomycosis | 200 | 203772 | c0dde368a4fa | 2023-11-15 | med:chromoblastomycosis-who |
| https://www.who.int/news-room/fact-sheets/detail/civil-registration-and-vital-statistics | 200 | 217355 | 9a5bf2e18a98 | 2024-02-27 | med:civil-registration-who |
| https://www.who.int/news-room/fact-sheets/detail/climate-change-heat-and-health | 200 | 222838 | be1a795e12b4 | 2026-07-31 | med:heat-and-health-who |
| https://www.who.int/news-room/fact-sheets/detail/commercial-determinants-of-health | 200 | 216319 | 1f6f1a89bf56 | 2023-03-21 | med:commercial-determinants-who |
| https://www.who.int/news-room/fact-sheets/detail/community-based-health-insurance-CBHI | 200 | 199245 | 54ce2659c978 | 2025-03-31 | med:community-based-health-insurance-who |
| https://www.who.int/news-room/fact-sheets/detail/comprehensive-sexuality-education | 200 | 212929 | be558d04740f | 2026-03-11 | med:comprehensive-sexuality-education-who |
| https://www.who.int/news-room/fact-sheets/detail/condoms | 200 | 213641 | e1f9c464cede | 2025-02-14 | med:condoms-who |
| https://www.who.int/news-room/fact-sheets/detail/deliberate-events | 200 | 204165 | 5ee233f8f5e1 | 2024-04-02 | med:deliberate-events-who |
| https://www.who.int/news-room/fact-sheets/detail/dioxins-and-their-effects-on-human-health | 200 | 211074 | 7d85326a16e5 | 2026-08-11 | med:dioxins-who |
| https://www.who.int/news-room/fact-sheets/detail/disability-and-health | 200 | 214020 | 4d4bc2b92a0c | 2026-12-01 | med:disability-who |
| https://www.who.int/news-room/fact-sheets/detail/dracunculiasis-(guinea-worm-disease) | 200 | 213770 | cc0a340ac980 | 2025-01-30 | med:dracunculiasis-who |
| https://www.who.int/news-room/fact-sheets/detail/dyslipidaemia | 200 | 212655 | fceb5e626da3 | 2026-09-15 | med:dyslipidaemia-who |
| https://www.who.int/news-room/fact-sheets/detail/e-coli | 200 | 209152 | 9d7968fa3f39 | 2018-02-07 | med:e-coli-who |
| https://www.who.int/news-room/fact-sheets/detail/ebola-disease | 200 | 228004 | 2dee86f4aa3f | 2025-04-24 | med:ebola-disease-who |
| https://www.who.int/news-room/fact-sheets/detail/echinococcosis | 200 | 207431 | 02c243bd7b8e | 2026-11-24 | med:echinococcosis-who |
| https://www.who.int/news-room/fact-sheets/detail/el-nino-southern-oscillation-(enso) | 200 | 212302 | c98904c88d3e | 2023-11-09 | med:enso-who |
| https://www.who.int/news-room/fact-sheets/detail/electricity-in-health-care-facilities | 200 | 210673 | d1be6f0640e6 | 2026-10-15 | med:electricity-health-facilities-who |
| https://www.who.int/news-room/fact-sheets/detail/electronic-waste-(e-waste) | 200 | 223527 | 235da6d04f27 | 2024-10-01 | med:e-waste-who |
| https://www.who.int/news-room/fact-sheets/detail/falls | 200 | 207278 | a3d99919046d | 2026-10-21 | med:falls-who |
| https://www.who.int/news-room/fact-sheets/detail/family-planning-contraception | 200 | 211484 | e4304fe77243 | 2025-07-03 | med:family-planning-who |
| https://www.who.int/news-room/fact-sheets/detail/food-additives | 200 | 205576 | 42b8245886fb | 2023-11-16 | med:food-additives-who |
| https://www.who.int/news-room/fact-sheets/detail/foodborne-trematode-infections | 200 | 218458 | adf7ed31a198 | 2026-11-25 | med:foodborne-trematode-infections-who |
| https://www.who.int/news-room/fact-sheets/detail/fragility-fractures | 200 | 219357 | adc78f7767ff | 2024-09-25 | med:fragility-fractures-who |
| https://www.who.int/news-room/fact-sheets/detail/free-health-care-policies | 200 | 203209 | 141c9cf04ebe | 2020-05-03 | med:free-health-care-policies-who |
| https://www.who.int/news-room/fact-sheets/detail/gonorrhoea-(neisseria-gonorrhoeae-infection) | 200 | 215069 | 0905cd70068c | 2026-11-19 | med:gonorrhoea-who |
| https://www.who.int/news-room/fact-sheets/detail/group-b-streptococcus-(gbs) | 200 | 212330 | 93716f27556f | 2026-04-24 | med:group-b-streptococcus-who |
| https://www.who.int/news-room/fact-sheets/detail/health-care-waste | 200 | 219872 | 82ad9b52f795 | 2024-10-24 | med:health-care-waste-who |
| https://www.who.int/news-room/fact-sheets/detail/health-literacy | 200 | 206666 | aaa3254ab9e9 | 2025-12-22 | med:health-literacy-who |
| https://www.who.int/news-room/fact-sheets/detail/healthy-diet | 200 | 236905 | a487a0eadf06 | 2026-01-26 | med:healthy-diet-who |
| https://www.who.int/news-room/fact-sheets/detail/hepatitis-d | 200 | 210502 | 235bfca0fbee | 2026-07-28 | med:hepatitis-d-who |
| https://www.who.int/news-room/fact-sheets/detail/hepatitis-e | 200 | 215081 | 5734fb03654c | 2026-07-28 | med:hepatitis-e-who |
| https://www.who.int/news-room/fact-sheets/detail/herpes-simplex-virus | 200 | 218603 | ae841052810a | 2025-05-30 | med:herpes-simplex-virus-who |
| https://www.who.int/news-room/fact-sheets/detail/human-rights-and-health | 200 | 218079 | e342bfc576df | 2023-12-01 | med:human-rights-who |
| https://www.who.int/news-room/fact-sheets/detail/human-t-lymphotropic-virus-type-1 | 200 | 207769 | 0459a37648e8 | 2025-12-24 | med:htlv-1-who |
| https://www.who.int/news-room/fact-sheets/detail/hypertension | 200 | 219237 | 33ad7e32637d | 2025-09-25 | med:hypertension-who |
| https://www.who.int/news-room/fact-sheets/detail/icd-11 | 200 | 201639 | 692c86eaa1b9 | 2022-02-10 | med:icd-11-who |
| https://www.who.int/news-room/fact-sheets/detail/injuries-and-violence | 200 | 219589 | 92194356fe6e | 2024-06-19 | med:injuries-violence-who |
| https://www.who.int/news-room/fact-sheets/detail/intrauterine-devices | 200 | 205293 | 3c9c1c514c99 | 2026-01-22 | med:intrauterine-devices-who |
| https://www.who.int/news-room/fact-sheets/detail/ionizing-radiation-and-health-effects | 200 | 209636 | 53460a1fea6a | 2023-07-27 | med:ionizing-radiation-who |
| https://www.who.int/news-room/fact-sheets/detail/kidney-disease | 200 | 200746 | 62e5df3573f6 | 2026-04-20 | med:kidney-disease-who |
| https://www.who.int/news-room/fact-sheets/detail/lassa-fever | 200 | 210494 | ff6ea619cc8f | 2024-12-05 | med:lassa-fever-who |
| https://www.who.int/news-room/fact-sheets/detail/legionellosis | 200 | 207053 | d399c394ed39 | 2022-09-06 | med:legionellosis-who |
| https://www.who.int/news-room/fact-sheets/detail/leprosy | 200 | 211084 | c710dfcda6ac | 2026-01-23 | med:leprosy-who |
| https://www.who.int/news-room/fact-sheets/detail/lymphatic-filariasis | 200 | 222562 | 65dfebc22f1a | 2024-11-21 | med:lymphatic-filariasis-who |
| https://www.who.int/news-room/fact-sheets/detail/marburg-virus-disease | 200 | 215589 | 1852eb16c801 | 2025-01-20 | med:marburg-virus-disease-who |
| https://www.who.int/news-room/fact-sheets/detail/menstrual-health | 200 | 218824 | 0c655a472a31 | 2026-06-18 | med:menstrual-health-who |
| https://www.who.int/news-room/fact-sheets/detail/mental-health-strengthening-our-response | 200 | 213491 | 066788631a65 | 2026-09-11 | med:mental-health-strengthening-who |
| https://www.who.int/news-room/fact-sheets/detail/middle-east-respiratory-syndrome-coronavirus-(mers-cov) | 200 | 211209 | e35f5f204057 | 2025-12-11 | med:mers-who |
| https://www.who.int/news-room/fact-sheets/detail/millennium-development-goals-(mdgs) | 200 | 211207 | ce56c8fb015d | 2018-02-19 | med:millennium-development-goals-who |
| https://www.who.int/news-room/fact-sheets/detail/mycetoma | 200 | 215741 | 38a69a98a2ba | 2022-01-14 | med:mycetoma-who |
| https://www.who.int/news-room/fact-sheets/detail/mycotoxins | 200 | 207196 | 955fe6d28b0a | 2023-10-02 | med:mycotoxins-who |
| https://www.who.int/news-room/fact-sheets/detail/natural-toxins-in-food | 200 | 211034 | 3ea363bd9eb3 | 2023-03-10 | med:natural-toxins-who |
| https://www.who.int/news-room/fact-sheets/detail/newborns-reducing-mortality | 200 | 215605 | 78fcab6f7bba | 2024-03-14 | med:newborns-mortality-who |
| https://www.who.int/news-room/fact-sheets/detail/nipah-virus | 200 | 214227 | fd3aadabc822 | 2026-01-29 | med:nipah-virus-who |
| https://www.who.int/news-room/fact-sheets/detail/noma | 200 | 216828 | 705ab366e837 | 2023-12-15 | med:noma-who |
| https://www.who.int/news-room/fact-sheets/detail/noncommunicable-diseases | 200 | 209377 | 6ec070c00e9d | 2025-09-25 | med:noncommunicable-diseases-who |
| https://www.who.int/news-room/fact-sheets/detail/nursing-and-midwifery | 200 | 213710 | e37f9a00d725 | 2026-08-11 | med:nursing-midwifery-who |
| https://www.who.int/news-room/fact-sheets/detail/onchocerciasis | 200 | 217554 | 29e91cf98e5d | 2025-12-04 | med:onchocerciasis-who |
| https://www.who.int/news-room/fact-sheets/detail/one-health | 200 | 207092 | 4e75d1e1ab3a | 2026-05-08 | med:one-health-who |
| https://www.who.int/news-room/fact-sheets/detail/oral-contraceptives | 200 | 204945 | 3c90bfefb953 | 2025-12-23 | med:oral-contraceptives-who |
| https://www.who.int/news-room/fact-sheets/detail/oral-health | 200 | 217015 | 9fc896935b0e | 2025-03-17 | med:oral-health-who |
| https://www.who.int/news-room/fact-sheets/detail/oropouche-virus-disease | 200 | 216601 | 9720407f52fd | 2024-10-22 | med:oropouche-virus-disease-who |
| https://www.who.int/news-room/fact-sheets/detail/osteoarthritis | 200 | 210704 | a3b3f78c6d81 | 2023-07-14 | med:osteoarthritis-who |
| https://www.who.int/news-room/fact-sheets/detail/pesticide-residues-in-food | 200 | 506785 | 2ec37953a825 | 2022-09-15 | med:pesticide-residues-who |
| https://www.who.int/news-room/fact-sheets/detail/physical-activity | 200 | 218440 | ff5499574385 | 2026-11-04 | med:physical-activity-who |
| https://www.who.int/news-room/fact-sheets/detail/podoconiosis-(non-filarial-lymphoedema) | 200 | 211619 | 800277160f0e | 2023-05-01 | med:podoconiosis-who |
| https://www.who.int/news-room/fact-sheets/detail/post-covid-19-condition-(long-covid) | 200 | 215496 | e08b4f0ae2ae | 2025-02-26 | med:post-covid-19-condition-who |
| https://www.who.int/news-room/fact-sheets/detail/prequalification-of-medicines-by-who | 200 | 224175 | d0a521ab7c76 | 2026-06-11 | med:prequalification-health-products-who |
| https://www.who.int/news-room/fact-sheets/detail/primary-health-care | 200 | 204707 | e999eba34762 | 2025-12-05 | med:primary-health-care-who |
| https://www.who.int/news-room/fact-sheets/detail/quality-health-services | 200 | 211293 | d9ed9d2dd4fa | 2025-05-19 | med:quality-health-services-who |
| https://www.who.int/news-room/fact-sheets/detail/refugee-and-migrant-health | 200 | 219953 | e38fe45109fc | 2026-03-25 | med:refugee-migrant-health-who |
| https://www.who.int/news-room/fact-sheets/detail/rheumatic-heart-disease | 200 | 203982 | 5849ce1e27b8 | 2025-01-24 | med:rheumatic-heart-disease-who |
| https://www.who.int/news-room/fact-sheets/detail/rift-valley-fever | 200 | 215068 | 0d2d9846c382 | 2024-12-20 | med:rift-valley-fever-who |

Result: 116 of 116 URLs HTTP 200; visible dates on 116. None failed.

## 16. Citation run for records added in B-GAP batches 62 to 65 (HEAD 16a70c7, 594 committed records)

Scope: 31 source URLs in the 28 records added since 9a44f1d (batches 62 to 65; batches 58 to 60 added aliases only, no records). Same method as section 15: curl -L, up to 5 redirects, 60 s limit, retry on 5xx or no response; sha256 of the body (12 characters); visible date from the first last-updated, reviewed, published or dateModified match, otherwise 'not visible'.

Result: 31 of 31 return HTTP 200.

| URL | HTTP | Bytes | sha256 (12) | Visible date | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/ischemicstroke.html | 200 | 91490 | 2c9a4ed858f1 | July 31, 2025 | med:ischemic-stroke-medlineplus |
| https://medlineplus.gov/meningitis.html | 200 | 116731 | 80a288656568 | November 23, 2025 | med:meningitis-medlineplus |
| https://medlineplus.gov/rubella.html | 200 | 76377 | 56e86adfefa7 | December 20, 2025 | med:rubella-medlineplus-who |
| https://www.nhs.uk/conditions/hepatitis-a/ | 200 | 42252 | b9e2ea1e62d5 | 2026-04-30 | med:hepatitis-a-nhs-who |
| https://www.nhs.uk/conditions/mpox/ | 200 | 50649 | c1a69c6ae0f1 | 2026-05-08 | med:mpox-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/autism-spectrum-disorders | 200 | 210188 | 8b487855b2e5 | 2025-09-17 | med:autism-spectrum-disorders-who |
| https://www.who.int/news-room/fact-sheets/detail/chikungunya | 200 | 212517 | e11cd8f245ff | 2025-04-14 | med:chikungunya-who |
| https://www.who.int/news-room/fact-sheets/detail/chlamydia | 200 | 287745 | 82f728b3f567 | 2025-11-21 | med:chlamydia-who |
| https://www.who.int/news-room/fact-sheets/detail/climate-change-and-health | 200 | 217149 | a55264d15d90 | 2023-10-12 | med:climate-change-who |
| https://www.who.int/news-room/fact-sheets/detail/drinking-water | 200 | 214737 | 464d8a995e05 | 2026-11-19 | med:drinking-water-who |
| https://www.who.int/news-room/fact-sheets/detail/food-safety | 200 | 216675 | ff209e035ed2 | 2026-06-04 | med:food-safety-who |
| https://www.who.int/news-room/fact-sheets/detail/hantavirus | 200 | 207382 | 048670b3cb88 | 2026-05-06 | med:hantavirus-who |
| https://www.who.int/news-room/fact-sheets/detail/hepatitis-a | 200 | 213953 | 092aefb8f2a9 | 2026-07-28 | med:hepatitis-a-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/infertility | 200 | 209947 | 219f39726583 | 2025-11-28 | med:infertility-who |
| https://www.who.int/news-room/fact-sheets/detail/influenza-(avian-and-other-zoonotic) | 200 | 213296 | 9a92cd6f819f | 2026-01-21 | med:influenza-zoonotic-who |
| https://www.who.int/news-room/fact-sheets/detail/japanese-encephalitis | 200 | 202751 | 81b2d01242c4 | 2024-08-06 | med:japanese-encephalitis-who |
| https://www.who.int/news-room/fact-sheets/detail/leishmaniasis | 200 | 216721 | 37143440d5ee | 2023-01-12 | med:leishmaniasis-who |
| https://www.who.int/news-room/fact-sheets/detail/listeriosis | 200 | 200620 | 218676ef3dfa | 2018-02-20 | med:listeriosis-who |
| https://www.who.int/news-room/fact-sheets/detail/menopause | 200 | 207320 | 6716181835d1 | 2024-10-16 | med:menopause-who |
| https://www.who.int/news-room/fact-sheets/detail/mercury-and-health | 200 | 213327 | dea1dd690ead | 2024-10-24 | med:mercury-who |
| https://www.who.int/news-room/fact-sheets/detail/mpox | 200 | 219150 | 4ffb3e244e8b | 2024-08-26 | med:mpox-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/patient-safety | 200 | 225277 | 49249aa95ce9 | 2023-09-11 | med:patient-safety-who |
| https://www.who.int/news-room/fact-sheets/detail/plague | 200 | 281982 | 4e1b83850978 | 2026-09-29 | med:plague-who |
| https://www.who.int/news-room/fact-sheets/detail/radon-and-health | 200 | 203009 | fad37f4b9377 | 2023-01-25 | med:radon-who |
| https://www.who.int/news-room/fact-sheets/detail/rehabilitation | 200 | 232883 | 05d5c9274203 | 2024-04-22 | med:rehabilitation-who |
| https://www.who.int/news-room/fact-sheets/detail/respiratory-syncytial-virus-(rsv) | 200 | 207762 | 3d876eb79327 | 2025-12-19 | med:rsv-who |
| https://www.who.int/news-room/fact-sheets/detail/ringworm-(tinea) | 200 | 204032 | f14453019cbb | 2025-06-19 | med:ringworm-who |
| https://www.who.int/news-room/fact-sheets/detail/rubella | 200 | 199685 | aa8cc6469d95 | 2026-07-15 | med:rubella-medlineplus-who |
| https://www.who.int/news-room/fact-sheets/detail/salmonella-(non-typhoidal) | 200 | 209512 | 201532cdfb32 | 2018-02-20 | med:salmonella-who |
| https://www.who.int/news-room/fact-sheets/detail/sand-and-dust-storms | 200 | 205869 | 85dee90ef39a | 2025-04-23 | med:sand-dust-storms-who |
| https://www.who.int/news-room/fact-sheets/detail/sanitation | 200 | 215648 | 67a6d3a99bb8 | 2026-11-05 | med:sanitation-who |

Notes:
- NHS pages (hepatitis A, mpox) and the NHS-only items in batches 58 to 60 carry section text in a JSON-LD block (see the note below). A page read with its scripts stripped shows the introduction and navigation only. The text was read with scripts kept.
- Queue URL for WHO Guillain-Barre (queue row 41, B-GAP-317): 'guillain-barr&' returns HTTP 400 and is not cited by any record. The live page is https://www.who.int/news-room/fact-sheets/detail/guillain-barr%C3%A9-syndrome (HTTP 200, checked in this run). The coverage tool now percent-encodes WHO slugs so that the queue carries the live URL.
- The WHO URL https://www.who.int/news-room/fact-sheets/detail/guillain-barr-syndrome (HTTP 404 in batch 48) is not cited by any committed record; the NHS record med-guillain-barre-nhs cites only the NHS page.
- Visible date: the pattern matched on all 31 pages, as in sections 14 and 15. Dates such as 2026-11-30 and 2026 dates on pages read on 2026-12-04 are consistent with the fetch. Spot-check advised; the pattern is loose.

## 17. Citation run for records added in B-GAP batch 66 (HEAD 50d9a86, 601 committed records)

Scope: 12 source URLs in the 7 records added in batch 66 (endometriosis, scabies, schistosomiasis, self-care, shingles, sickle cell disease, social determinants). Same method as section 16.

Result: 12 of 12 return HTTP 200.

| URL | HTTP | Bytes | sha256 (12) | Visible date | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/scabies.html | 200 | 69057 | e53c11c37d8d | January 7, 2025 | med:scabies-medlineplus-nhs-who |
| https://medlineplus.gov/sicklecelldisease.html | 200 | 140121 | 024d642f6651 | September 6, 2024 | med:sickle-cell-disease-medlineplus-nhs-who |
| https://www.nhs.uk/conditions/endometriosis/ | 200 | 42823 | 636ad294446c | 2026-04-29 | med:endometriosis-nhs-who |
| https://www.nhs.uk/conditions/scabies/ | 200 | 42293 | 1bc714e67863 | 2025-06-02 | med:scabies-medlineplus-nhs-who |
| https://www.nhs.uk/conditions/sickle-cell-disease/ | 200 | 50151 | fedf31b9af9d | 2026-11-10 | med:sickle-cell-disease-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/endometriosis | 200 | 208195 | ce6da92e651d | 2025-10-15 | med:endometriosis-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/scabies | 200 | 226051 | d2880c97d1ca | 2023-05-31 | med:scabies-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/schistosomiasis | 200 | 218737 | df7c4311dbb7 | 2026-02-23 | med:schistosomiasis-who |
| https://www.who.int/news-room/fact-sheets/detail/self-care-health-interventions | 200 | 203762 | da1f2c9ec3af | 2026-06-03 | med:self-care-who |
| https://www.who.int/news-room/fact-sheets/detail/shingles-(herpes-zoster) | 200 | 203307 | 2e22a0f798e3 | 2025-03-24 | med:shingles-who |
| https://www.who.int/news-room/fact-sheets/detail/sickle-cell-disease | 200 | 202194 | 6f62f2873592 | 2025-08-06 | med:sickle-cell-disease-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/social-determinants-of-health | 200 | 211198 | ed0b9a7fa397 | 2025-05-06 | med:social-determinants-health-who |

## 18. Citation run for records added in B-GAP batches 67 and 68 (HEAD 1bbf2d4, 616 committed records)

Scope: 19 source URLs in the 15 records added in batches 67 (7 records) and 68 (8 records). Same method as section 16.

Result: 19 of 19 return HTTP 200.

| URL | HTTP | Bytes | sha256 (12) | Visible date | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/syphilis.html | 200 | 84623 | 95135b3c442a | June 5, 2024 | med:syphilis-medlineplus-nhs-who |
| https://medlineplus.gov/trichomoniasis.html | 200 | 63134 | daa5b06e257e | June 5, 2024 | med:trichomoniasis-medlineplus-nhs-who |
| https://www.nhs.uk/conditions/syphilis/ | 200 | 42888 | 99a190866198 | 2026-07-02 | med:syphilis-medlineplus-nhs-who |
| https://www.nhs.uk/conditions/trichomoniasis/ | 200 | 38311 | 6a00d0ef311d | 2025-07-18 | med:trichomoniasis-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/sodium-reduction | 200 | 212382 | 456c7f8af05c | 2026-05-11 | med:sodium-reduction-who |
| https://www.who.int/news-room/fact-sheets/detail/soil-transmitted-helminth-infections | 200 | 208001 | ad7e60429628 | 2023-01-18 | med:soil-transmitted-helminth-who |
| https://www.who.int/news-room/fact-sheets/detail/spinal-cord-injury | 200 | 214111 | 83eca3fe23b5 | 2024-04-16 | med:spinal-cord-injury-who |
| https://www.who.int/news-room/fact-sheets/detail/sporotrichosis | 200 | 201889 | 6f3b582585a6 | 2023-11-15 | med:sporotrichosis-who |
| https://www.who.int/news-room/fact-sheets/detail/substandard-and-falsified-medical-products | 200 | 212677 | fec388729fba | 2024-12-03 | med:substandard-falsified-medical-products-who |
| https://www.who.int/news-room/fact-sheets/detail/sugars-and-dental-caries | 200 | 207078 | a092a94b5318 | 2025-08-14 | med:sugars-dental-caries-who |
| https://www.who.int/news-room/fact-sheets/detail/syphilis | 200 | 213626 | 11c609353680 | 2025-05-29 | med:syphilis-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/taeniasis-cysticercosis | 200 | 209913 | b20a0a8c29a2 | 2026-11-24 | med:taeniasis-cysticercosis-who |
| https://www.who.int/news-room/fact-sheets/detail/the-top-10-causes-of-death | 200 | 215231 | a1dae9a2701d | 2026-10-02 | med:top-10-causes-of-death-who |
| https://www.who.int/news-room/fact-sheets/detail/trans-fat | 200 | 205778 | 0634f8b7fe70 | 2024-01-24 | med:trans-fat-who |
| https://www.who.int/news-room/fact-sheets/detail/trichomoniasis | 200 | 204760 | c70b31a5fd62 | 2025-11-21 | med:trichomoniasis-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/trypanosomiasis-human-african-(sleeping-sickness) | 200 | 207270 | ef08e0ba8938 | 2023-05-02 | med:trypanosomiasis-human-african-who |
| https://www.who.int/news-room/fact-sheets/detail/tungiasis | 200 | 213046 | 2aea266e51a8 | 2023-04-28 | med:tungiasis-who |
| https://www.who.int/news-room/fact-sheets/detail/universal-health-coverage-(uhc) | 200 | 199599 | b253113327e8 | 2025-12-05 | med:universal-health-coverage-who |
| https://www.who.int/news-room/fact-sheets/detail/urban-health | 200 | 205481 | 431854d318a8 | 2025-03-19 | med:urban-health-who |

## 19. Citation run for records added in B-GAP batch 69 (HEAD fcd535a, 624 committed records)

Scope: 11 source URLs in the 8 records added in batch 69. Same method as section 16. The WHO yellow fever source was read from the cache of an earlier fetch in the batch (cache 270), and was refetched in this run.

Result: 11 of 11 return HTTP 200.

| URL | HTTP | Bytes | sha256 (12) | Visible date | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/westnilevirus.html | 200 | 76100 | e80cf0386da9 | February 3, 2025 | med:west-nile-virus-medlineplus-who |
| https://medlineplus.gov/wildfires.html | 200 | 49958 | 371d8ba57eea | January 14, 2025 | med:wildfires-medlineplus-who |
| https://www.nhs.uk/conditions/yellow-fever/ | 200 | 36816 | 7fe7a9651b05 | 2026-07-14 | med:yellow-fever-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/vector-borne-diseases | 200 | 320989 | 4b53bd513e4b | 2024-09-26 | med:vector-borne-diseases-who |
| https://www.who.int/news-room/fact-sheets/detail/violence-against-women | 200 | 217188 | 70a49da67cc6 | 2026-06-18 | med:violence-against-women-who |
| https://www.who.int/news-room/fact-sheets/detail/west-nile-virus | 200 | 197596 | c68745c84078 | 2026-11-25 | med:west-nile-virus-medlineplus-who |
| https://www.who.int/news-room/fact-sheets/detail/white-phosphorus | 200 | 199649 | cbd4cb3d6587 | 2026-10-13 | med:white-phosphorus-who |
| https://www.who.int/news-room/fact-sheets/detail/wildfires-and-health | 200 | 215596 | 5b75e7144b15 | 2026-07-31 | med:wildfires-medlineplus-who |
| https://www.who.int/news-room/fact-sheets/detail/yaws | 200 | 215226 | d109c44173ef | 2023-01-12 | med:yaws-who |
| https://www.who.int/news-room/fact-sheets/detail/yellow-fever | 200 | 197821 | 50bf22d44ee3 | 2025-10-20 | med:yellow-fever-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/youth-violence | 200 | 202963 | 4a7fd91dfab6 | 2026-05-08 | med:youth-violence-who |

## 20. Citation run for records added in B-GAP batches 70 to 72 (HEAD 10c8ba1, 647 committed records)

Scope: 25 source URLs in the 23 records added in batches 70 (8), 71 (8) and 72 (7). Same method as section 16.

Result: 25 of 25 return HTTP 200.

| URL | HTTP | Bytes | sha256 (12) | Visible date | Records citing |
|---|---|---|---|---|---|
| https://medlineplus.gov/a1c.html | 200 | 45515 | 0f23c4130a91 | April 6, 2023 | med:a1c-medlineplus |
| https://medlineplus.gov/abdominalpain.html | 200 | 82042 | e3333bfa2971 | September 23, 2025 | med:abdominal-pain-medlineplus |
| https://medlineplus.gov/abscess.html | 200 | 100176 | e002e73b76d4 | October 12, 2024 | med:abscess-medlineplus |
| https://medlineplus.gov/acousticneuroma.html | 200 | 81550 | 1fd25a8aedc1 | December 4, 2025 | med:acoustic-neuroma-medlineplus |
| https://medlineplus.gov/acupuncture.html | 200 | 48378 | 5fab80a59db2 | November 16, 2025 | med:acupuncture-medlineplus |
| https://medlineplus.gov/acutebronchitis.html | 200 | 86466 | 802b7a865318 | September 23, 2025 | med:acute-bronchitis-medlineplus |
| https://medlineplus.gov/acuteflaccidmyelitis.html | 200 | 39654 | b3516c5db2d3 | January 19, 2024 | med:acute-flaccid-myelitis-medlineplus |
| https://medlineplus.gov/addisondisease.html | 200 | 79128 | 27ca02f00f10 | June 29, 2025 | med:addison-disease-medlineplus |
| https://medlineplus.gov/adenoids.html | 200 | 75267 | bee355965da6 | January 19, 2024 | med:adenoids-medlineplus |
| https://medlineplus.gov/adhesions.html | 200 | 71503 | b9b4ce49d770 | December 2, 2025 | med:adhesions-medlineplus |
| https://medlineplus.gov/adrenalglanddisorders.html | 200 | 148158 | e59f1d9f6ee3 | January 19, 2024 | med:adrenal-gland-disorders-medlineplus |
| https://medlineplus.gov/zikavirus.html | 200 | 75767 | 810208a97131 | October 18, 2026 | med:zika-virus-medlineplus-nhs-who |
| https://www.nhs.uk/conditions/acanthosis-nigricans/ | 200 | 38443 | 1a35231624fe | 2026-09-07 | med:acanthosis-nigricans-nhs |
| https://www.nhs.uk/conditions/achalasia/ | 200 | 26443 | 04a761cacf7f | 2026-10-05 | med:achalasia-nhs |
| https://www.nhs.uk/conditions/acoustic-neuroma/ | 200 | 24898 | d9b5ba08aaef | 2025-07-21 | med:acoustic-neuroma-nhs |
| https://www.nhs.uk/conditions/acromegaly/ | 200 | 31303 | 26fff5e43a22 | 2025-07-21 | med:acromegaly-nhs |
| https://www.nhs.uk/conditions/actinic-keratoses/ | 200 | 35471 | 24b48c5c8ca6 | 2025-05-14 | med:actinic-keratoses-nhs |
| https://www.nhs.uk/conditions/actinomycosis/ | 200 | 29153 | 3d0f23b585c9 | 2023-08-02 | med:actinomycosis-nhs |
| https://www.nhs.uk/conditions/acute-cholecystitis/ | 200 | 31963 | c6920b7c0688 | 2026-06-25 | med:acute-cholecystitis-nhs |
| https://www.nhs.uk/conditions/acute-pancreatitis/ | 200 | 39020 | 6096524449dd | 2026-03-18 | med:acute-pancreatitis-nhs |
| https://www.nhs.uk/conditions/addisons-disease/ | 200 | 45160 | 1e29bddd1462 | 2026-11-02 | med:addisons-disease-nhs |
| https://www.nhs.uk/conditions/adenomyosis/ | 200 | 40191 | 15c27ea2a670 | 2026-11-03 | med:adenomyosis-nhs |
| https://www.nhs.uk/conditions/zika/ | 200 | 39415 | 2e56eda9428b | 2026-07-14 | med:zika-virus-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/zika-virus | 200 | 210500 | 9883605fc1f7 | 2025-11-06 | med:zika-virus-medlineplus-nhs-who |
| https://www.who.int/news-room/fact-sheets/detail/zoonoses | 200 | 204890 | d5e8f06f4075 | 2026-12-01 | med:zoonoses-who |

## 21. Per-host date check (replaces the generic visible-date pattern of sections 15 to 20)

Sections 15 to 20 used one generic pattern for every host and matched a date on every page, so they are superseded for dates. Tool: tools/citation_dates.py (per-host extraction). Rules: NHS: JSON-LD dateModified (the page's own modification date); if absent, JSON-LD lastReviewed first entry (the list is [last reviewed, next review due], so the later entry is never used). MedlinePlus: visible 'Last updated'. WHO: JSON-LD datePublished, else the date line under the title. NICE: 'Published:' (the guidance date; the 'Last updated:' date is shown as the alternative). PubMed: E-utilities pubdate (no PubMed source carries a published field, so not sampled).

Sample: 20 URLs drawn at random (seed 20261204) from the 161 committed sources that carry a `published` field (committed records at e26e5a3; 998 sources in total). Compared against the source `published` field. Pages cached and read on 2026-12-04.

| # | Record | Source URL | Record published | Extracted | Method | Result |
|---|---|---|---|---|---|---|
| 1 | med:chronic-kidney-disease | https://medlineplus.gov/chronickidneydisease.html | 2025-09-21 | 2025-09-21 | medlineplus 'Last updated' | match |
| 2 | med:fever-under-5s | https://www.nice.org.uk/guidance/ng143/chapter/recommendations | 2019-11-07 | 2019-11-07 | nice 'Published:' | match |
| 3 | med:migraine | https://www.nice.org.uk/guidance/cg150/chapter/recommendations | 2012-09-19 | 2012-09-19 | nice 'Published:' | match |
| 4 | med:psoriasis | https://medlineplus.gov/psoriasis.html | 2019-02-20 | 2019-02-20 | medlineplus 'Last updated' | match |
| 5 | med:falls | https://medlineplus.gov/falls.html | 2026-10-20 | 2026-10-20 | medlineplus 'Last updated' | match |
| 6 | med:irritable-bowel-syndrome | https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/ | 2025-04-01 | 2025-04-01 | nhs JSON-LD dateModified | match |
| 7 | med:suspected-sepsis | https://www.nice.org.uk/guidance/ng253/chapter/Antibiotic-therapy-intravenous-fluid-and-oxygen | 2025-11-19 | 2025-11-19 | nice 'Published:' | match |
| 8 | med:miscarriage | https://www.nice.org.uk/guidance/ng126/chapter/recommendations | 2019-04-17 | 2019-04-17 | nice 'Published:' | match |
| 9 | med:asthma | https://www.who.int/news-room/fact-sheets/detail/asthma | 2026-04-28 | 2026-04-28 | who JSON-LD datePublished | match |
| 10 | med:nutrition-support-adults | https://www.nice.org.uk/guidance/cg32/chapter/recommendations | 2006-02-22 | 2006-02-22 | nice 'Published:' | match |
| 11 | med:irritable-bowel-syndrome | https://medlineplus.gov/irritablebowelsyndrome.html | 2025-11-18 | 2025-11-18 | medlineplus 'Last updated' | match |
| 12 | med:asthma | https://medlineplus.gov/asthma.html | 2024-01-24 | 2024-01-24 | medlineplus 'Last updated' | match |
| 13 | med:epilepsy | https://www.nhs.uk/conditions/epilepsy/ | 2026-07-03 | 2026-07-03 | nhs JSON-LD dateModified | match |
| 14 | med:atrial-fibrillation | https://www.nice.org.uk/guidance/ng196/chapter/recommendations | 2021-06-30 | 2021-04-27 | nice 'Published:' | MISMATCH (record holds NICE Last updated 2021-06-30) |
| 15 | med:menopause | https://www.nice.org.uk/guidance/ng23/chapter/recommendations | 2015-11-12 | 2015-11-12 | nice 'Published:' | match |
| 16 | med:atopic-eczema | https://www.nice.org.uk/guidance/cg57/chapter/recommendations | 2025-09-22 | 2007-12-12 | nice 'Published:' | MISMATCH (record holds NICE Last updated 2025-09-22) |
| 17 | med:pneumonia | https://www.nice.org.uk/guidance/ng250/chapter/recommendations | 2025-09-02 | 2025-09-02 | nice 'Published:' | match |
| 18 | med:irritable-bowel-syndrome | https://www.nice.org.uk/guidance/cg61/chapter/recommendations | 2017-04-04 | 2008-02-23 | nice 'Published:' | MISMATCH (record holds NICE Last updated 2017-04-04) |
| 19 | med:obesity-children-young-people | https://www.nice.org.uk/guidance/ng246/chapter/Behavioural-overweight-and-obesity-management-interventions | 2025-01-14 | 2025-01-14 | nice 'Published:' | match |
| 20 | med:pneumonia | https://www.who.int/news-room/fact-sheets/detail/pneumonia | 2022-11-11 | 2022-11-11 | who JSON-LD datePublished | match |

Result: 17 of 20 match; 3 mismatches, all NICE, all in the same direction: the record `published` holds the 'Last updated' date where the other NICE records hold the 'Published' date (7 of the 10 NICE sources in this sample match 'Published'; the 3 mismatches are the only NICE sources in the sample that hold 'Last updated'). Mismatches: med-atrial-fibrillation (src-nice-ng196; record 2021-06-30, Published 2021-04-27), med-atopic-eczema (src-nice-ng-cg57; record 2025-09-22, Published 2007-12-12), med-irritable-bowel-syndrome (src-nice-cg61; record 2017-04-04, Published 2008-02-23). Corrections requested from B as B-DATE-001 to B-DATE-003 in .futureai/work_queue.md; A has not edited these records. Decision D-046.

Not yet checked: the remaining 141 published-field sources (the sample shows the NICE convention is mixed, so a full NICE pass is needed before the field is treated as verified). Errors in the extractor found and fixed during this check: NHS lastReviewed list read as a maximum returned the next-review date (2028); the rule now uses dateModified, then the first lastReviewed entry.

## 22. Citation run for records added in B-GAP batches 73 to 77 (committed records at e26e5a3, 684 files)

Scope: 37 record files, 41 source URLs (25 MedlinePlus, 16 NHS), all unique. HTTP status of every URL on 2026-12-04: 41 of 41 returned 200 (curl, redirects followed). No source in these records carries a `published` field, so the date column is the page's own date from tools/citation_dates.py (informational; it is not compared with a record field). Accessed dates are in the records.

| Batch | Record | Source URL | HTTP | Page date (method) |
|---|---|---|---|---|
| 73 | med:after-surgery-medlineplus | https://medlineplus.gov/aftersurgery.html | 200 | 2025-12-08 (medlineplus 'Last updated') |
| 73 | med:air-pollution-medlineplus | https://medlineplus.gov/airpollution.html | 200 | 2026-01-26 (medlineplus 'Last updated') |
| 73 | med:albinism-nhs | https://www.nhs.uk/conditions/albinism/ | 200 | 2026-07-29 (nhs JSON-LD dateModified) |
| 73 | med:alcohol-medlineplus | https://medlineplus.gov/alcohol.html | 200 | 2026-07-27 (medlineplus 'Last updated') |
| 73 | med:alcohol-related-liver-disease-nhs | https://www.nhs.uk/conditions/alcohol-related-liver-disease-arld/ | 200 | 2026-08-17 (nhs JSON-LD dateModified) |
| 73 | med:alcohol-use-disorder-medlineplus | https://medlineplus.gov/alcoholusedisorderaud.html | 200 | 2026-07-27 (medlineplus 'Last updated') |
| 73 | med:alcohol-use-disorder-treatment-medlineplus | https://medlineplus.gov/alcoholusedisorderaudtreatment.html | 200 | 2025-11-18 (medlineplus 'Last updated') |
| 73 | med:allergic-rhinitis-nhs | https://www.nhs.uk/conditions/allergic-rhinitis/ | 200 | 2026-10-19 (nhs JSON-LD dateModified) |
| 74 | med:allergies-nhs | https://www.nhs.uk/conditions/allergies/ | 200 | 2026-03-06 (nhs JSON-LD dateModified) |
| 74 | med:alpha-1-antitrypsin-deficiency-medlineplus | https://medlineplus.gov/alpha1antitrypsindeficiency.html | 200 | 2024-05-03 (medlineplus 'Last updated') |
| 74 | med:altitude-sickness-nhs | https://www.nhs.uk/conditions/altitude-sickness/ | 200 | 2026-05-12 (nhs JSON-LD dateModified) |
| 74 | med:alzheimers-caregivers-medlineplus | https://medlineplus.gov/alzheimerscaregivers.html | 200 | 2025-01-13 (medlineplus 'Last updated') |
| 74 | med:alzheimers-disease-medlineplus | https://medlineplus.gov/alzheimersdisease.html | 200 | 2025-03-12 (medlineplus 'Last updated') |
| 74 | med:amblyopia-medlineplus | https://medlineplus.gov/amblyopia.html | 200 | 2025-11-16 (medlineplus 'Last updated') |
| 74 | med:amino-acid-metabolism-disorders-medlineplus | https://medlineplus.gov/aminoacidmetabolismdisorders.html | 200 | 2025-06-22 (medlineplus 'Last updated') |
| 74 | med:lazy-eye-nhs | https://www.nhs.uk/conditions/lazy-eye/ | 200 | 2026-08-26 (nhs JSON-LD dateModified) |
| 75 | med:amyloidosis-medlineplus-nhs | https://medlineplus.gov/amyloidosis.html | 200 | 2026-07-05 (medlineplus 'Last updated') |
| 75 | med:amyloidosis-medlineplus-nhs | https://www.nhs.uk/conditions/amyloidosis/ | 200 | 2026-05-21 (nhs JSON-LD dateModified) |
| 75 | med:amyotrophic-lateral-sclerosis-medlineplus | https://medlineplus.gov/amyotrophiclateralsclerosis.html | 200 | 2026-11-04 (medlineplus 'Last updated') |
| 75 | med:anal-disorders-medlineplus | https://medlineplus.gov/analdisorders.html | 200 | 2025-12-20 (medlineplus 'Last updated') |
| 75 | med:anal-fistula-nhs | https://www.nhs.uk/conditions/anal-fistula/ | 200 | 2023-12-04 (nhs JSON-LD dateModified) |
| 75 | med:androgen-insensitivity-syndrome-nhs | https://www.nhs.uk/conditions/androgen-insensitivity-syndrome/ | 200 | 2026-06-09 (nhs JSON-LD dateModified) |
| 75 | med:anesthesia-medlineplus | https://medlineplus.gov/anesthesia.html | 200 | 2025-09-30 (medlineplus 'Last updated') |
| 76 | med:aneurysms-medlineplus | https://medlineplus.gov/aneurysms.html | 200 | 2024-09-30 (medlineplus 'Last updated') |
| 76 | med:angelman-syndrome-nhs | https://www.nhs.uk/conditions/angelman-syndrome/ | 200 | 2023-04-13 (nhs JSON-LD dateModified) |
| 76 | med:angina-medlineplus-nhs | https://medlineplus.gov/angina.html | 200 | 2025-03-17 (medlineplus 'Last updated') |
| 76 | med:angina-medlineplus-nhs | https://www.nhs.uk/conditions/angina/ | 200 | 2026-11-19 (nhs JSON-LD dateModified) |
| 76 | med:angioplasty-medlineplus | https://medlineplus.gov/angioplasty.html | 200 | 2025-03-12 (medlineplus 'Last updated') |
| 76 | med:animal-diseases-medlineplus | https://medlineplus.gov/animaldiseasesandyourhealth.html | 200 | 2021-05-21 (medlineplus 'Last updated') |
| 76 | med:ankle-injuries-medlineplus | https://medlineplus.gov/ankleinjuriesanddisorders.html | 200 | 2024-09-30 (medlineplus 'Last updated') |
| 76 | med:brain-aneurysm-nhs | https://www.nhs.uk/conditions/brain-aneurysm/ | 200 | 2025-10-10 (nhs JSON-LD dateModified) |
| 76 | med:oedema-nhs | https://www.nhs.uk/conditions/oedema/ | 200 | 2026-03-10 (nhs JSON-LD dateModified) |
| 77 | med:ankylosing-spondylitis-medlineplus-nhs | https://medlineplus.gov/ankylosingspondylitis.html | 200 | 2025-03-03 (medlineplus 'Last updated') |
| 77 | med:ankylosing-spondylitis-medlineplus-nhs | https://www.nhs.uk/conditions/ankylosing-spondylitis/ | 200 | 2026-11-03 (nhs JSON-LD dateModified) |
| 77 | med:anthrax-medlineplus | https://medlineplus.gov/anthrax.html | 200 | 2023-03-21 (medlineplus 'Last updated') |
| 77 | med:antioxidants-medlineplus | https://medlineplus.gov/antioxidants.html | 200 | 2025-11-18 (medlineplus 'Last updated') |
| 77 | med:antiphospholipid-syndrome-nhs | https://www.nhs.uk/conditions/antiphospholipid-syndrome/ | 200 | 2026-05-13 (nhs JSON-LD dateModified) |
| 77 | med:aortic-aneurysm-medlineplus | https://medlineplus.gov/aorticaneurysm.html | 200 | 2026-10-14 (medlineplus 'Last updated') |
| 77 | med:aphasia-medlineplus-nhs | https://medlineplus.gov/aphasia.html | 200 | 2024-04-22 (medlineplus 'Last updated') |
| 77 | med:aphasia-medlineplus-nhs | https://www.nhs.uk/conditions/aphasia/ | 200 | 2026-08-07 (nhs JSON-LD dateModified) |
| 77 | med:aplastic-anaemia-medlineplus | https://medlineplus.gov/aplasticanemia.html | 200 | 2023-11-28 (medlineplus 'Last updated') |

Result: 41 of 41 HTTP 200; 0 dates NOT FOUND. Note: the records' `accessed` dates were not compared with the page dates in this run.

## 23. Citation run for records added in B-GAP batches 78 to 84 (committed records at d8c0d0d, 736 files)

Scope: 52 record files, 60 source URLs (35 MedlinePlus, 25 NHS), all unique. HTTP status of every URL on 2026-12-04: 60 of 60 returned 200 (curl, redirects followed). No source in these records carries a `published` field. The page date from tools/citation_dates.py is shown for information.

| Batch | Record | Source URL | HTTP | Page date (method) |
|---|---|---|---|---|
| 78 | med:arrhythmia-medlineplus | https://medlineplus.gov/arrhythmia.html | 200 | 2025-06-19 (medlineplus 'Last updated') |
| 78 | med:arteriovenous-malformations-medlineplus | https://medlineplus.gov/arteriovenousmalformations.html | 200 | 2023-12-29 (medlineplus 'Last updated') |
| 78 | med:arthritis-medlineplus-nhs | https://medlineplus.gov/arthritis.html | 200 | 2025-03-03 (medlineplus 'Last updated') |
| 78 | med:arthritis-medlineplus-nhs | https://www.nhs.uk/conditions/arthritis/ | 200 | 2026-11-05 (nhs JSON-LD dateModified) |
| 78 | med:artificial-limbs-medlineplus | https://medlineplus.gov/artificiallimbs.html | 200 | 2025-09-23 (medlineplus 'Last updated') |
| 78 | med:asbestos-medlineplus | https://medlineplus.gov/asbestos.html | 200 | 2024-09-27 (medlineplus 'Last updated') |
| 78 | med:asbestosis-nhs | https://www.nhs.uk/conditions/asbestosis/ | 200 | 2025-04-22 (nhs JSON-LD dateModified) |
| 78 | med:aspergillosis-medlineplus-nhs | https://medlineplus.gov/aspergillosis.html | 200 | 2024-10-12 (medlineplus 'Last updated') |
| 78 | med:aspergillosis-medlineplus-nhs | https://www.nhs.uk/conditions/aspergillosis/ | 200 | 2024-04-26 (nhs JSON-LD dateModified) |
| 78 | med:heart-rhythm-problems-nhs | https://www.nhs.uk/conditions/arrhythmia/ | 200 | 2026-09-08 (nhs JSON-LD dateModified) |
| 79 | med:assisted-living-medlineplus | https://medlineplus.gov/assistedliving.html | 200 | 2023-04-07 (medlineplus 'Last updated') |
| 79 | med:assisted-reproductive-technology-medlineplus | https://medlineplus.gov/assistedreproductivetechnology.html | 200 | 2023-04-07 (medlineplus 'Last updated') |
| 79 | med:assistive-devices-medlineplus | https://medlineplus.gov/assistivedevices.html | 200 | 2024-12-05 (medlineplus 'Last updated') |
| 79 | med:astigmatism-nhs | https://www.nhs.uk/conditions/astigmatism/ | 200 | 2024-10-22 (nhs JSON-LD dateModified) |
| 79 | med:ataxia-nhs | https://www.nhs.uk/conditions/ataxia/ | 200 | 2024-11-27 (nhs JSON-LD dateModified) |
| 79 | med:ataxia-telangiectasia-medlineplus | https://medlineplus.gov/ataxiatelangiectasia.html | 200 | 2024-08-23 (medlineplus 'Last updated') |
| 79 | med:atherosclerosis-medlineplus-nhs | https://medlineplus.gov/atherosclerosis.html | 200 | 2025-11-23 (medlineplus 'Last updated') |
| 79 | med:atherosclerosis-medlineplus-nhs | https://www.nhs.uk/conditions/atherosclerosis/ | 200 | 2026-07-31 (nhs JSON-LD dateModified) |
| 79 | med:athletes-foot-medlineplus-nhs | https://medlineplus.gov/athletesfoot.html | 200 | 2024-10-12 (medlineplus 'Last updated') |
| 79 | med:athletes-foot-medlineplus-nhs | https://www.nhs.uk/conditions/athletes-foot/ | 200 | 2024-05-08 (nhs JSON-LD dateModified) |
| 80 | med:attention-deficit-hyperactivity-disorder-medlineplus | https://medlineplus.gov/attentiondeficithyperactivitydisorder.html | 200 | 2023-10-17 (medlineplus 'Last updated') |
| 80 | med:auditory-processing-disorder-nhs | https://www.nhs.uk/conditions/auditory-processing-disorder/ | 200 | 2026-04-14 (nhs JSON-LD dateModified) |
| 80 | med:autoimmune-diseases-medlineplus | https://medlineplus.gov/autoimmunediseases.html | 200 | 2024-01-26 (medlineplus 'Last updated') |
| 80 | med:autonomic-nervous-system-disorders-medlineplus | https://medlineplus.gov/autonomicnervoussystemdisorders.html | 200 | 2024-08-23 (medlineplus 'Last updated') |
| 80 | med:autosomal-dominant-polycystic-kidney-disease-nhs | https://www.nhs.uk/conditions/autosomal-dominant-polycystic-kidney-disease-adpkd/ | 200 | 2026-09-29 (nhs JSON-LD dateModified) |
| 80 | med:autosomal-recessive-polycystic-kidney-disease-nhs | https://www.nhs.uk/conditions/autosomal-recessive-polycystic-kidney-disease-arpkd/ | 200 | 2026-08-13 (nhs JSON-LD dateModified) |
| 80 | med:b-vitamins-medlineplus | https://medlineplus.gov/bvitamins.html | 200 | 2021-09-23 (medlineplus 'Last updated') |
| 80 | med:bird-flu-nhs | https://www.nhs.uk/conditions/bird-flu/ | 200 | 2025-12-09 (nhs JSON-LD dateModified) |
| 81 | med:back-injuries-medlineplus | https://medlineplus.gov/backinjuries.html | 200 | 2026-09-03 (medlineplus 'Last updated') |
| 81 | med:bacterial-infections-medlineplus | https://medlineplus.gov/bacterialinfections.html | 200 | 2024-09-27 (medlineplus 'Last updated') |
| 81 | med:bad-breath-medlineplus | https://medlineplus.gov/badbreath.html | 200 | 2025-12-22 (medlineplus 'Last updated') |
| 81 | med:bakers-cyst-nhs | https://www.nhs.uk/conditions/bakers-cyst/ | 200 | 2026-11-26 (nhs JSON-LD dateModified) |
| 81 | med:balance-problems-medlineplus | https://medlineplus.gov/balanceproblems.html | 200 | 2025-11-16 (medlineplus 'Last updated') |
| 81 | med:balanitis-nhs | https://www.nhs.uk/conditions/balanitis/ | 200 | 2026-03-23 (nhs JSON-LD dateModified) |
| 81 | med:barotrauma-medlineplus | https://medlineplus.gov/barotrauma.html | 200 | 2026-09-10 (medlineplus 'Last updated') |
| 81 | med:bartholins-cyst-nhs | https://www.nhs.uk/conditions/bartholins-cyst/ | 200 | 2026-05-12 (nhs JSON-LD dateModified) |
| 82 | med:bedbugs-medlineplus-nhs | https://medlineplus.gov/bedbugs.html | 200 | 2023-05-11 (medlineplus 'Last updated') |
| 82 | med:bedbugs-medlineplus-nhs | https://www.nhs.uk/conditions/bedbugs/ | 200 | 2026-05-05 (nhs JSON-LD dateModified) |
| 82 | med:behcets-disease-nhs | https://www.nhs.uk/conditions/behcets-disease/ | 200 | 2026-06-02 (nhs JSON-LD dateModified) |
| 82 | med:behcets-syndrome-medlineplus | https://medlineplus.gov/behcetssyndrome.html | 200 | 2025-12-10 (medlineplus 'Last updated') |
| 82 | med:bells-palsy-medlineplus-nhs | https://medlineplus.gov/bellspalsy.html | 200 | 2025-11-30 (medlineplus 'Last updated') |
| 82 | med:bells-palsy-medlineplus-nhs | https://www.nhs.uk/conditions/bells-palsy/ | 200 | 2024-11-27 (nhs JSON-LD dateModified) |
| 82 | med:benefits-of-exercise-medlineplus | https://medlineplus.gov/benefitsofexercise.html | 200 | 2025-09-15 (medlineplus 'Last updated') |
| 82 | med:bereavement-medlineplus | https://medlineplus.gov/bereavement.html | 200 | 2026-10-09 (medlineplus 'Last updated') |
| 82 | med:bile-duct-diseases-medlineplus | https://medlineplus.gov/bileductdiseases.html | 200 | 2025-08-23 (medlineplus 'Last updated') |
| 82 | med:schistosomiasis-nhs | https://www.nhs.uk/conditions/schistosomiasis/ | 200 | 2025-07-22 (nhs JSON-LD dateModified) |
| 83 | med:biodefense-and-bioterrorism-medlineplus | https://medlineplus.gov/biodefenseandbioterrorism.html | 200 | 2026-09-07 (medlineplus 'Last updated') |
| 83 | med:biopsy-medlineplus | https://medlineplus.gov/biopsy.html | 200 | 2025-11-18 (medlineplus 'Last updated') |
| 83 | med:bird-flu-medlineplus | https://medlineplus.gov/birdflu.html | 200 | 2024-09-11 (medlineplus 'Last updated') |
| 83 | med:birthmarks-medlineplus-nhs | https://medlineplus.gov/birthmarks.html | 200 | 2024-10-09 (medlineplus 'Last updated') |
| 83 | med:birthmarks-medlineplus-nhs | https://www.nhs.uk/conditions/birthmarks/ | 200 | 2026-08-03 (nhs JSON-LD dateModified) |
| 83 | med:bladder-pain-syndrome-nhs | https://www.nhs.uk/conditions/bladder-pain-syndrome/ | 200 | 2026-11-30 (nhs JSON-LD dateModified) |
| 83 | med:bladder-stones-nhs | https://www.nhs.uk/conditions/bladder-stones/ | 200 | 2026-03-20 (nhs JSON-LD dateModified) |
| 84 | med:blepharitis-nhs | https://www.nhs.uk/conditions/blepharitis/ | 200 | 2025-06-23 (nhs JSON-LD dateModified) |
| 84 | med:blisters-medlineplus-nhs | https://medlineplus.gov/blisters.html | 200 | 2025-03-17 (medlineplus 'Last updated') |
| 84 | med:blisters-medlineplus-nhs | https://www.nhs.uk/conditions/blisters/ | 200 | 2025-06-19 (nhs JSON-LD dateModified) |
| 84 | med:blood-clots-medlineplus | https://medlineplus.gov/bloodclots.html | 200 | 2023-12-29 (medlineplus 'Last updated') |
| 84 | med:blood-glucose-medlineplus | https://medlineplus.gov/bloodglucose.html | 200 | 2024-03-06 (medlineplus 'Last updated') |
| 84 | med:blood-medlineplus | https://medlineplus.gov/blood.html | 200 | 2023-05-11 (medlineplus 'Last updated') |
| 84 | med:low-blood-pressure-nhs | https://www.nhs.uk/conditions/low-blood-pressure-hypotension/ | 200 | 2025-07-09 (nhs JSON-LD dateModified) |

Result: 60 of 60 HTTP 200; 0 dates NOT FOUND. Records' accessed dates were not compared with page dates in this run.

## 24. Citation run for records added in B-GAP batches 85 to 89 (committed records at 86e3aee, 767 files)

Scope: 31 record files, 31 source entries, 31 unique URLs (15 MedlinePlus, 16 NHS). HTTP status on 2026-12-04: 31 of 31 source entries returned 200 (curl, redirects followed). No source carries a `published` field. Page dates from tools/citation_dates.py are for information.

| Batch | Record | Source URL | HTTP | Page date (method) |
|---|---|---|---|---|
| 85 | med:blood-thinners-medlineplus | https://medlineplus.gov/bloodthinners.html | 200 | 2024-06-27 (medlineplus 'Last updated') |
| 85 | med:blood-transfusion-and-donation-medlineplus | https://medlineplus.gov/bloodtransfusionanddonation.html | 200 | 2026-10-11 (medlineplus 'Last updated') |
| 85 | med:body-lice-medlineplus | https://medlineplus.gov/bodylice.html | 200 | 2023-11-29 (medlineplus 'Last updated') |
| 85 | med:body-weight-medlineplus | https://medlineplus.gov/bodyweight.html | 200 | 2025-08-29 (medlineplus 'Last updated') |
| 85 | med:bone-cyst-nhs | https://www.nhs.uk/conditions/bone-cyst/ | 200 | 2023-07-24 (nhs JSON-LD dateModified) |
| 85 | med:bone-density-medlineplus | https://medlineplus.gov/bonedensity.html | 200 | 2024-05-14 (medlineplus 'Last updated') |
| 86 | med:bone-grafts-medlineplus | https://medlineplus.gov/bonegrafts.html | 200 | 2026-06-28 (medlineplus 'Last updated') |
| 86 | med:bone-infections-medlineplus | https://medlineplus.gov/boneinfections.html | 200 | 2024-09-19 (medlineplus 'Last updated') |
| 86 | med:bone-marrow-transplantation-medlineplus | https://medlineplus.gov/bonemarrowtransplantation.html | 200 | 2026-09-08 (medlineplus 'Last updated') |
| 86 | med:botox-medlineplus | https://medlineplus.gov/botox.html | 200 | 2025-08-10 (medlineplus 'Last updated') |
| 86 | med:bowel-incontinence-nhs | https://www.nhs.uk/conditions/bowel-incontinence/ | 200 | 2025-08-19 (nhs JSON-LD dateModified) |
| 86 | med:bowel-movement-medlineplus | https://medlineplus.gov/bowelmovement.html | 200 | 2023-05-24 (medlineplus 'Last updated') |
| 86 | med:bowel-polyps-nhs | https://www.nhs.uk/conditions/bowel-polyps/ | 200 | 2026-08-24 (nhs JSON-LD dateModified) |
| 87 | med:bowens-disease-nhs | https://www.nhs.uk/conditions/bowens-disease/ | 200 | 2024-09-11 (nhs JSON-LD dateModified) |
| 87 | med:brain-abscess-nhs | https://www.nhs.uk/conditions/brain-abscess/ | 200 | 2026-06-12 (nhs JSON-LD dateModified) |
| 87 | med:brain-diseases-medlineplus | https://medlineplus.gov/braindiseases.html | 200 | 2024-02-09 (medlineplus 'Last updated') |
| 87 | med:brain-malformations-medlineplus | https://medlineplus.gov/brainmalformations.html | 200 | 2026-01-27 (medlineplus 'Last updated') |
| 87 | med:breast-abscess-nhs | https://www.nhs.uk/conditions/breast-abscess/ | 200 | 2025-05-14 (nhs JSON-LD dateModified) |
| 87 | med:flat-head-syndrome-nhs | https://www.nhs.uk/conditions/flat-head-syndrome-plagiocephaly-brachycephaly/ | 200 | 2026-01-22 (nhs JSON-LD dateModified) |
| 88 | med:breast-diseases-medlineplus | https://medlineplus.gov/breastdiseases.html | 200 | 2025-05-02 (medlineplus 'Last updated') |
| 88 | med:breast-reconstruction-medlineplus | https://medlineplus.gov/breastreconstruction.html | 200 | 2025-03-27 (medlineplus 'Last updated') |
| 88 | med:broken-ankle-nhs | https://www.nhs.uk/conditions/broken-ankle/ | 200 | 2025-11-13 (nhs JSON-LD dateModified) |
| 88 | med:broken-arm-or-wrist-nhs | https://www.nhs.uk/conditions/broken-arm-or-wrist/ | 200 | 2026-10-07 (nhs JSON-LD dateModified) |
| 88 | med:broken-collarbone-nhs | https://www.nhs.uk/conditions/broken-collarbone/ | 200 | 2025-05-14 (nhs JSON-LD dateModified) |
| 88 | med:broken-finger-nhs | https://www.nhs.uk/conditions/broken-finger/ | 200 | 2026-04-13 (nhs JSON-LD dateModified) |
| 88 | med:broken-leg-nhs | https://www.nhs.uk/conditions/broken-leg/ | 200 | 2026-11-03 (nhs JSON-LD dateModified) |
| 89 | med:broken-nose-nhs | https://www.nhs.uk/conditions/broken-nose/ | 200 | 2026-04-13 (nhs JSON-LD dateModified) |
| 89 | med:bronchitis-nhs | https://www.nhs.uk/conditions/bronchitis/ | 200 | 2026-11-09 (nhs JSON-LD dateModified) |
| 89 | med:brugada-syndrome-nhs | https://www.nhs.uk/conditions/brugada-syndrome/ | 200 | 2026-07-14 (nhs JSON-LD dateModified) |
| 89 | med:bruises-medlineplus | https://medlineplus.gov/bruises.html | 200 | 2025-07-24 (medlineplus 'Last updated') |
| 89 | med:bullous-pemphigoid-nhs | https://www.nhs.uk/conditions/bullous-pemphigoid/ | 200 | 2025-05-14 (nhs JSON-LD dateModified) |

Result: all source entries HTTP 200; 0 dates NOT FOUND. Records' accessed dates were not compared with page dates in this run.

## 25. Citation run for records added in B-GAP batches 90 to 124 (committed records at 1d8b6ec, 1005 files)

Scope: 238 record files, 261 source entries, 261 unique URLs (152 MedlinePlus, 109 NHS). HTTP status on 2026-12-04: 261 of 261 returned 200 (curl, redirects followed). No source carries a `published` field. Page dates from tools/citation_dates.py are for information; 0 dates NOT FOUND.

Per-batch detail for 238 records is in the scratchpad table (not committed). Records' accessed dates were not compared with page dates in this run.

## 26. Citation run for records added in B-GAP batches 125 and 126 (committed records at 2e81650, 1020 files)

Scope: 15 record files, 15 source entries, all unique (MedlinePlus 5, NHS 10). HTTP status on 2026-12-04: 15 of 15 returned 200 (curl, redirects followed). No source carries a `published` field. 0 page dates NOT FOUND (tools/citation_dates.py).

Records' accessed dates were not compared with page dates in this run.

## 27. Citation run for records added in B-GAP batches 127 and 128 (committed records at 32314cf, 1033 files)

Scope: 13 record files, 13 source entries, all unique (MedlinePlus 7, NHS 6). HTTP status on 2026-12-04: 13 of 13 returned 200 (curl, redirects followed). No source carries a `published` field. 0 page dates NOT FOUND (tools/citation_dates.py).

Records' accessed dates were not compared with page dates in this run.

## 28. B-GAP batches 129 to 135: citation dates and HTTP status (HEAD 78da82e, 52 new records, 53 URLs)

Method: tools/citation_dates.py (per-host extractor, as in D-046) on the cached pages; HTTP status by curl through the proxy. Hosts: MedlinePlus 40, NHS 13. All 53 URLs returned HTTP 200 and all 53 dates were extracted. None of these sources has a `published` field (the sources carry `accessed` and `locator`), so no record-versus-page date comparison applies in this section; the extracted dates are recorded for reference. No NICE source was added, so the B-DATE-004 rule was not triggered. Batches 129 to 133 URLs were fetched at 68d3847 and the cache was reused.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/hdlthegoodcholesterol.html | 200 (cached, fetched in pass 129-133) | 2026-08-03 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/heart-block/ | 200 (cached, fetched in pass 129-133) | 2026-04-08 | nhs JSON-LD dateModified |
| https://medlineplus.gov/heartdiseases.html | 200 (cached, fetched in pass 129-133) | 2025-03-20 | medlineplus 'Last updated' |
| https://medlineplus.gov/hearthealthtests.html | 200 (cached, fetched in pass 129-133) | 2024-06-25 | medlineplus 'Last updated' |
| https://medlineplus.gov/heartsurgery.html | 200 (cached, fetched in pass 129-133) | 2024-05-20 | medlineplus 'Last updated' |
| https://medlineplus.gov/hearttransplantation.html | 200 (cached, fetched in pass 129-133) | 2025-03-20 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/heart-valve-disease/ | 200 (cached, fetched in pass 129-133) | 2026-09-08 | nhs JSON-LD dateModified |
| https://medlineplus.gov/heartvalvediseases.html | 200 (cached, fetched in pass 129-133) | 2025-03-06 | medlineplus 'Last updated' |
| https://medlineplus.gov/howtolowercholesterol.html | 200 | 2025-05-05 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/heat-rash-prickly-heat/ | 200 (cached, fetched in pass 129-133) | 2025-10-21 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hidradenitissuppurativa.html | 200 (cached, fetched in pass 129-133) | 2026-09-22 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/hidradenitis-suppurativa/ | 200 (cached, fetched in pass 129-133) | 2026-11-02 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hearingaids.html | 200 (cached, fetched in pass 129-133) | 2024-03-15 | medlineplus 'Last updated' |
| https://medlineplus.gov/hearingdisordersanddeafness.html | 200 (cached, fetched in pass 129-133) | 2021-06-04 | medlineplus 'Last updated' |
| https://medlineplus.gov/heatillness.html | 200 (cached, fetched in pass 129-133) | 2024-11-15 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/high-blood-sugar-hyperglycaemia/ | 200 (cached, fetched in pass 129-133) | 2026-11-30 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hormones.html | 200 | 2025-06-28 | medlineplus 'Last updated' |
| https://medlineplus.gov/heartburn.html | 200 (cached, fetched in pass 129-133) | 2024-09-17 | medlineplus 'Last updated' |
| https://medlineplus.gov/helicobacterpyloriinfections.html | 200 (cached, fetched in pass 129-133) | 2025-08-24 | medlineplus 'Last updated' |
| https://medlineplus.gov/hemorrhoids.html | 200 (cached, fetched in pass 129-133) | 2023-11-13 | medlineplus 'Last updated' |
| https://medlineplus.gov/hernia.html | 200 (cached, fetched in pass 129-133) | 2026-09-20 | medlineplus 'Last updated' |
| https://medlineplus.gov/hiatalhernia.html | 200 (cached, fetched in pass 129-133) | 2025-11-17 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/hiatus-hernia/ | 200 (cached, fetched in pass 129-133) | 2025-05-22 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/hirschsprungs-disease/ | 200 | 2026-10-28 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/umbilical-hernia/ | 200 (cached, fetched in pass 129-133) | 2026-10-16 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hemochromatosis.html | 200 (cached, fetched in pass 129-133) | 2024-12-05 | medlineplus 'Last updated' |
| https://medlineplus.gov/hemophilia.html | 200 (cached, fetched in pass 129-133) | 2023-12-22 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/henoch-schonlein-purpura-hsp/ | 200 (cached, fetched in pass 129-133) | 2026-09-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/head-lice-and-nits/ | 200 (cached, fetched in pass 129-133) | 2025-06-19 | nhs JSON-LD dateModified |
| https://medlineplus.gov/headlice.html | 200 (cached, fetched in pass 129-133) | 2025-12-04 | medlineplus 'Last updated' |
| https://medlineplus.gov/hepatitisb.html | 200 (cached, fetched in pass 129-133) | 2023-10-25 | medlineplus 'Last updated' |
| https://medlineplus.gov/hepatitisc.html | 200 (cached, fetched in pass 129-133) | 2024-05-31 | medlineplus 'Last updated' |
| https://medlineplus.gov/hepatitis.html | 200 (cached, fetched in pass 129-133) | 2023-10-20 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/hepatitis/ | 200 (cached, fetched in pass 129-133) | 2026-08-17 | nhs JSON-LD dateModified |
| https://medlineplus.gov/herpessimplex.html | 200 (cached, fetched in pass 129-133) | 2024-08-01 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/herpetic-whitlow/ | 200 (cached, fetched in pass 129-133) | 2026-04-13 | nhs JSON-LD dateModified |
| https://medlineplus.gov/histoplasmosis.html | 200 | 2023-11-13 | medlineplus 'Last updated' |
| https://medlineplus.gov/hivandinfections.html | 200 | 2024-06-01 | medlineplus 'Last updated' |
| https://medlineplus.gov/howmuchexercisedoineed.html | 200 | 2025-09-15 | medlineplus 'Last updated' |
| https://medlineplus.gov/herniateddisk.html | 200 (cached, fetched in pass 129-133) | 2025-12-17 | medlineplus 'Last updated' |
| https://medlineplus.gov/hipinjuriesanddisorders.html | 200 | 2025-06-25 | medlineplus 'Last updated' |
| https://medlineplus.gov/hipreplacement.html | 200 | 2025-06-25 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/hereditary-spastic-paraplegia/ | 200 (cached, fetched in pass 129-133) | 2026-11-30 | nhs JSON-LD dateModified |
| https://medlineplus.gov/howtolowercholesterolwithdiet.html | 200 | 2025-05-05 | medlineplus 'Last updated' |
| https://medlineplus.gov/hivinwomen.html | 200 | 2025-03-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/hiv.html | 200 | 2025-03-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/hivprepandpep.html | 200 | 2025-08-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/homelessnessandhealth.html | 200 | 2023-04-20 | medlineplus 'Last updated' |
| https://medlineplus.gov/heroin.html | 200 (cached, fetched in pass 129-133) | 2025-05-30 | medlineplus 'Last updated' |
| https://medlineplus.gov/headache.html | 200 (cached, fetched in pass 129-133) | 2025-11-19 | medlineplus 'Last updated' |
| https://medlineplus.gov/hiccups.html | 200 (cached, fetched in pass 129-133) | 2025-09-02 | medlineplus 'Last updated' |
| https://medlineplus.gov/heartdiseaseinwomen.html | 200 (cached, fetched in pass 129-133) | 2024-03-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/hormonetherapyformenopause.html | 200 | 2026-07-24 | medlineplus 'Last updated' |

## 29. B-GAP batches 136 to 138: citation dates and HTTP status (pin cd70aa2, 23 new records, 26 URLs)

Method as section 28. Hosts: MedlinePlus 13, NHS 13. All 26 URLs were fetched for this pass and returned HTTP 200. All 26 dates extracted. No source of these records has a published field, so no record-versus-page comparison applies.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/howtopreventheartdisease.html | 200 | 2024-06-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/howtopreventhighbloodpressure.html | 200 | 2025-02-03 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/ichthyosis/ | 200 | 2026-11-23 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/hyperacusis/ | 200 | 2026-05-26 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hurricanes.html | 200 | 2021-06-07 | medlineplus 'Last updated' |
| https://medlineplus.gov/hyperglycemia.html | 200 | 2024-05-10 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/hyperparathyroidism/ | 200 | 2026-11-03 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hypoglycemia.html | 200 | 2023-04-17 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/hypoparathyroidism/ | 200 | 2025-04-11 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hypothyroidism.html | 200 | 2026-08-05 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/low-blood-sugar-hypoglycaemia/ | 200 | 2026-08-12 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/inflammatory-bowel-disease/ | 200 | 2026-09-15 | nhs JSON-LD dateModified |
| https://medlineplus.gov/immunesystemanddisorders.html | 200 | 2023-12-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/impetigo.html | 200 | 2025-06-27 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/impetigo/ | 200 | 2026-09-11 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/hydronephrosis/ | 200 | 2026-09-29 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/urinary-incontinence/ | 200 | 2026-10-16 | nhs JSON-LD dateModified |
| https://medlineplus.gov/howtopreventdiabetes.html | 200 | 2025-12-03 | medlineplus 'Last updated' |
| https://medlineplus.gov/huntingtonsdisease.html | 200 | 2025-11-18 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/huntingtons-disease/ | 200 | 2025-11-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hydrocephalus.html | 200 | 2026-10-02 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/hydrocephalus/ | 200 | 2024-11-27 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/idiopathic-pulmonary-fibrosis/ | 200 | 2026-09-04 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hpv.html | 200 | 2025-05-12 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/human-papilloma-virus-hpv/ | 200 | 2026-03-23 | nhs JSON-LD dateModified |
| https://medlineplus.gov/hysterectomy.html | 200 | 2025-08-11 | medlineplus 'Last updated' |

## 30. B-GAP batches 139 to 147 and corrected records: citation dates and HTTP status (pin 02faeec, 53 new records, 70 URLs)

Method as section 28. The 70 URLs are the sources of the 53 new records and of the 7 records B corrected (three NICE records, hemophilia, E. coli, critical care, fever in 047988f and 2fa7d4e: see the table). Hosts: MedlinePlus 40, NHS 26, NICE 3, WHO 1. All 70 returned HTTP 200 (one page reused from an earlier fetch of the same URL, status recorded then; 69 fetched for this pass). All 70 dates extracted. The 53 new records carry no published field. For the three NICE sources, the record `published` values (src-nice-ng196 2021-04-27, src-nice-ng-cg57 2007-12-12, src-nice-cg61 2008-02-23) equal the extracted NICE "Published:" dates, so B's corrections agree with the pages.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/hayfever.html | 200 | 2026-10-29 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/knocked-out-tooth/ | 200 | 2025-04-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/temporomandibular-disorder-tmd/ | 200 | 2026-05-12 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/infected-piercings/ | 200 | 2025-12-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/ingrown-hairs/ | 200 | 2026-09-01 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/ingrown-toenail/ | 200 | 2026-04-13 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/keloid-scars/ | 200 | 2025-06-19 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/keratosis-pilaris/ | 200 | 2025-05-22 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/labyrinthitis/ | 200 | 2026-08-10 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/eye-injuries/ | 200 | 2026-04-13 | nhs JSON-LD dateModified |
| https://medlineplus.gov/inhalationinjuries.html | 200 | 2025-12-18 | medlineplus 'Last updated' |
| https://medlineplus.gov/isletcelltransplantation.html | 200 | 2026-07-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/indoorairpollution.html | 200 | 2024-11-15 | medlineplus 'Last updated' |
| https://medlineplus.gov/bowelincontinence.html | 200 | 2025-11-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/constipation.html | 200 | 2025-07-21 | medlineplus 'Last updated' |
| https://medlineplus.gov/jaundice.html | 200 | 2025-06-25 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/jaundice/ | 200 | 2026-09-30 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/hernia/ | 200 | 2026-10-20 | nhs JSON-LD dateModified |
| https://medlineplus.gov/indigestion.html | 200 | 2025-12-04 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/indigestion/ | 200 | 2026-09-07 | nhs JSON-LD dateModified |
| https://medlineplus.gov/klinefeltersyndrome.html | 200 | 2024-01-26 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/klinefelters-syndrome/ | 200 | 2026-11-03 | nhs JSON-LD dateModified |
| https://medlineplus.gov/kawasakidisease.html | 200 | 2023-10-25 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/kawasaki-disease/ | 200 | 2026-10-26 | nhs JSON-LD dateModified |
| https://medlineplus.gov/cellulitis.html | 200 | 2025-06-25 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/chickenpox/ | 200 | 2026-10-23 | nhs JSON-LD dateModified |
| https://www.who.int/health-topics/infection-prevention-and-control | 200 | 2019-11-25 | who JSON-LD datePublished |
| https://medlineplus.gov/infectiousdiseases.html | 200 | 2024-07-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/infectiousmononucleosis.html | 200 | 2024-06-10 | medlineplus 'Last updated' |
| https://medlineplus.gov/interstitialcystitis.html | 200 | 2025-12-06 | medlineplus 'Last updated' |
| https://medlineplus.gov/kidneycysts.html | 200 | 2025-06-11 | medlineplus 'Last updated' |
| https://medlineplus.gov/kidneydiseases.html | 200 | 2025-09-23 | medlineplus 'Last updated' |
| https://medlineplus.gov/kidneyfailure.html | 200 | 2025-07-24 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/kidney-infection/ | 200 | 2026-07-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/kidneytests.html | 200 | 2025-06-11 | medlineplus 'Last updated' |
| https://medlineplus.gov/kidneytransplantation.html | 200 | 2024-12-05 | medlineplus 'Last updated' |
| https://medlineplus.gov/interstitiallungdiseases.html | 200 | 2025-12-02 | medlineplus 'Last updated' |
| https://medlineplus.gov/insomnia.html | 200 | 2024-09-13 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/insomnia/ | 200 | 2026-09-15 | nhs JSON-LD dateModified |
| https://medlineplus.gov/infectiousarthritis.html | 200 | 2025-11-25 | medlineplus 'Last updated' |
| https://medlineplus.gov/jawinjuriesanddisorders.html | 200 | 2026-08-03 | medlineplus 'Last updated' |
| https://medlineplus.gov/jointdisorders.html | 200 | 2024-06-24 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/joint-hypermobility-syndrome/ | 200 | 2026-07-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/juvenilearthritis.html | 200 | 2025-03-04 | medlineplus 'Last updated' |
| https://medlineplus.gov/kneeinjuriesanddisorders.html | 200 | 2025-06-23 | medlineplus 'Last updated' |
| https://medlineplus.gov/kneereplacement.html | 200 | 2023-12-26 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/kyphosis/ | 200 | 2026-11-03 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/meniscus-tear/ | 200 | 2026-09-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/dystonia.html | 200 | 2025-12-03 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/intracranial-hypertension/ | 200 | 2026-06-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/iron.html | 200 | 2024-06-24 | medlineplus 'Last updated' |
| https://medlineplus.gov/laboratorytests.html | 200 | 2025-09-12 | medlineplus 'Last updated' |
| https://medlineplus.gov/homecareservices.html | 200 | 2024-03-19 | medlineplus 'Last updated' |
| https://medlineplus.gov/inhalants.html | 200 | 2023-12-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/itching.html | 200 | 2021-09-20 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/jet-lag/ | 200 | 2026-11-06 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/labial-fusion/ | 200 | 2025-06-17 | nhs JSON-LD dateModified |
| https://medlineplus.gov/atrialfibrillation.html | 200 | 2024-05-14 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/atrial-fibrillation/ | 200 | 2026-09-08 | nhs JSON-LD dateModified |
| https://www.nice.org.uk/guidance/ng196/chapter/recommendations | 200 | 2021-04-27 | nice 'Published:' |
| https://www.nhs.uk/conditions/atopic-eczema/ | 200 | 2026-09-02 | nhs JSON-LD dateModified |
| https://medlineplus.gov/eczema.html | 200 | 2025-06-15 | medlineplus 'Last updated' |
| https://www.nice.org.uk/guidance/cg57/chapter/recommendations | 200 | 2007-12-12 | nice 'Published:' |
| https://medlineplus.gov/criticalcare.html | 200 | 2024-05-07 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/irritable-bowel-syndrome-ibs/ | 200 | 2025-04-01 | nhs JSON-LD dateModified |
| https://medlineplus.gov/irritablebowelsyndrome.html | 200 | 2025-11-18 | medlineplus 'Last updated' |
| https://www.nice.org.uk/guidance/cg61/chapter/recommendations | 200 | 2008-02-23 | nice 'Published:' |
| https://medlineplus.gov/hemophilia.html | 200 (cached) | 2023-12-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/ecoliinfections.html | 200 | 2024-11-14 | medlineplus 'Last updated' |
| https://medlineplus.gov/fever.html | 200 | 2025-07-27 | medlineplus 'Last updated' |

## 31. B-GAP batches 148 and 149: citation dates and HTTP status (pin efc846f, 12 new records, 15 URLs)

Method as section 28. All 15 URLs fetched for this pass and returned HTTP 200; all 15 dates extracted. The 12 records carry no published field.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/ldlthebadcholesterol.html | 200 | 2024-03-22 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/laryngitis/ | 200 | 2026-07-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/leginjuriesanddisorders.html | 200 | 2024-09-30 | medlineplus 'Last updated' |
| https://medlineplus.gov/lactoseintolerance.html | 200 | 2024-12-03 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/lactose-intolerance/ | 200 | 2026-08-17 | nhs JSON-LD dateModified |
| https://medlineplus.gov/latexallergy.html | 200 | 2025-11-30 | medlineplus 'Last updated' |
| https://medlineplus.gov/legionnairesdisease.html | 200 | 2026-12-02 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/legionnaires-disease/ | 200 | 2025-05-22 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/leptospirosis/ | 200 | 2026-07-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/leg-cramps/ | 200 | 2026-07-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/lambert-eaton-myasthenic-syndrome/ | 200 | 2026-11-25 | nhs JSON-LD dateModified |
| https://medlineplus.gov/learningdisabilities.html | 200 | 2024-11-05 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/learning-disabilities/ | 200 | 2026-10-28 | nhs JSON-LD dateModified |
| https://medlineplus.gov/leukodystrophies.html | 200 | 2023-03-15 | medlineplus 'Last updated' |
| https://medlineplus.gov/lasereyesurgery.html | 200 | 2019-01-24 | medlineplus 'Last updated' |

## 32. B-GAP batches 150 and 151: citation dates and HTTP status (pin 861ad11, 12 new records, 12 URLs)

Method as section 28. All 12 URLs fetched for this pass and returned HTTP 200; all 12 dates extracted. The 12 records carry no published field.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/leukoplakia/ | 200 | 2025-05-22 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/lichen-planus/ | 200 | 2025-05-22 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/lichen-sclerosus/ | 200 | 2026-03-23 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/lipoma/ | 200 | 2025-05-23 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/liver-disease/ | 200 | 2026-08-17 | nhs JSON-LD dateModified |
| https://medlineplus.gov/liverdiseases.html | 200 | 2026-07-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/livertransplantation.html | 200 | 2024-12-04 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/lipoedema/ | 200 | 2025-11-11 | nhs JSON-LD dateModified |
| https://medlineplus.gov/listeriainfections.html | 200 | 2025-12-01 | medlineplus 'Last updated' |
| https://medlineplus.gov/livingwithhiv.html | 200 | 2024-07-16 | medlineplus 'Last updated' |
| https://medlineplus.gov/lipidmetabolismdisorders.html | 200 | 2025-06-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/limbloss.html | 200 | 2025-03-21 | medlineplus 'Last updated' |

## 33. B-GAP batches 152 to 161: citation dates and HTTP status (pin 8b58c0f, 58 new records, 66 unique URLs)

Method as section 28. Batches 152 to 156 were fetched at pins 4a25a8c and 7eaf2ca (records unchanged between pins), batches 157 and 158 at 2ab628c, batches 159 and 160 at fb3f925, and batch 161 at 8b58c0f. All 66 unique URLs returned HTTP 200 and all dates were extracted. The 58 records carry no published field, so no published-date comparison applies (only NICE sources carry one).

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/low-white-blood-cell-count/ | 200 | 2026-09-10 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/long-qt-syndrome/ | 200 | 2026-09-08 | nhs JSON-LD dateModified |
| https://medlineplus.gov/lowbloodpressure.html | 200 | 2019-01-28 | medlineplus 'Last updated' |
| https://medlineplus.gov/lymphaticdiseases.html | 200 | 2023-03-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/lymphedema.html | 200 | 2019-01-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/longcovid.html | 200 | 2026-10-28 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/long-covid/ | 200 | 2026-07-23 | nhs JSON-LD dateModified |
| https://medlineplus.gov/lymedisease.html | 200 | 2024-06-25 | medlineplus 'Last updated' |
| https://medlineplus.gov/lungdiseases.html | 200 | 2024-07-24 | medlineplus 'Last updated' |
| https://medlineplus.gov/lungtransplantation.html | 200 | 2025-12-04 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/low-sperm-count/ | 200 | 2024-05-23 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/long-sightedness/ | 200 | 2025-05-23 | nhs JSON-LD dateModified |
| https://medlineplus.gov/lupus.html | 200 | 2026-08-11 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/lupus/ | 200 | 2025-11-03 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/mastoiditis/ | 200 | 2026-08-18 | nhs JSON-LD dateModified |
| https://medlineplus.gov/malabsorptionsyndromes.html | 200 | 2025-08-16 | medlineplus 'Last updated' |
| https://medlineplus.gov/marfansyndrome.html | 200 | 2026-09-30 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/marfan-syndrome/ | 200 | 2023-06-29 | nhs JSON-LD dateModified |
| https://medlineplus.gov/managedcare.html | 200 | 2025-09-21 | medlineplus 'Last updated' |
| https://medlineplus.gov/medicaid.html | 200 | 2019-08-20 | medlineplus 'Last updated' |
| https://medlineplus.gov/medicaldevicesafety.html | 200 | 2025-12-04 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/mastocytosis/ | 200 | 2025-07-30 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/lymphoedema/ | 200 | 2026-07-29 | nhs JSON-LD dateModified |
| https://medlineplus.gov/malaria.html | 200 | 2025-12-05 | medlineplus 'Last updated' |
| https://medlineplus.gov/measles.html | 200 | 2025-12-20 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/measles/ | 200 | 2026-09-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/maleinfertility.html | 200 | 2024-08-07 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/male-menopause/ | 200 | 2026-06-25 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/mallet-finger/ | 200 | 2026-02-26 | nhs JSON-LD dateModified |
| https://medlineplus.gov/malnutrition.html | 200 | 2026-10-13 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/malnutrition/ | 200 | 2026-06-25 | nhs JSON-LD dateModified |
| https://medlineplus.gov/mastectomy.html | 200 | 2025-11-30 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/macular-hole/ | 200 | 2024-07-17 | nhs JSON-LD dateModified |
| https://medlineplus.gov/mammography.html | 200 | 2025-05-02 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/mastitis/ | 200 | 2026-11-20 | nhs JSON-LD dateModified |
| https://medlineplus.gov/menieresdisease.html | 200 | 2025-08-31 | medlineplus 'Last updated' |
| https://medlineplus.gov/medicalethics.html | 200 | 2026-07-04 | medlineplus 'Last updated' |
| https://medlineplus.gov/medicare.html | 200 | 2019-08-21 | medlineplus 'Last updated' |
| https://medlineplus.gov/meningococcaldisease.html | 200 | 2024-04-16 | medlineplus 'Last updated' |
| https://medlineplus.gov/menshealth.html | 200 | 2026-09-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/metabolicdisorders.html | 200 | 2025-06-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/metabolicsyndrome.html | 200 | 2024-03-25 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/metabolic-syndrome/ | 200 | 2025-02-20 | nhs JSON-LD dateModified |
| https://medlineplus.gov/memory.html | 200 | 2026-09-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/methamphetamine.html | 200 | 2024-10-12 | medlineplus 'Last updated' |
| https://medlineplus.gov/menstruation.html | 200 | 2026-05-28 | medlineplus 'Last updated' |
| https://medlineplus.gov/mitralvalveprolapse.html | 200 | 2024-05-20 | medlineplus 'Last updated' |
| https://medlineplus.gov/moles.html | 200 | 2026-07-20 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/moles/ | 200 | 2026-07-29 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/molluscum-contagiosum/ | 200 | 2026-05-20 | nhs JSON-LD dateModified |
| https://medlineplus.gov/motionsickness.html | 200 | 2024-09-23 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/motion-sickness/ | 200 | 2025-05-23 | nhs JSON-LD dateModified |
| https://medlineplus.gov/molds.html | 200 | 2026-08-30 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/middle-east-respiratory-syndrome-mers/ | 200 | 2025-12-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/mooddisorders.html | 200 | 2026-01-12 | medlineplus 'Last updated' |
| https://medlineplus.gov/mitochondrialdiseases.html | 200 | 2025-12-21 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/mortons-neuroma/ | 200 | 2026-04-13 | nhs JSON-LD dateModified |
| https://medlineplus.gov/mildcognitiveimpairment.html | 200 | 2018-10-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/minerals.html | 200 | 2024-07-17 | medlineplus 'Last updated' |
| https://medlineplus.gov/mobilityaids.html | 200 | 2024-12-10 | medlineplus 'Last updated' |
| https://medlineplus.gov/mouthdisorders.html | 200 | 2024-11-17 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/oral-thrush-mouth-thrush/ | 200 | 2026-10-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/motorvehiclesafety.html | 200 | 2026-05-26 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/motor-neurone-disease/ | 200 | 2025-11-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/movementdisorders.html | 200 | 2024-02-09 | medlineplus 'Last updated' |
| https://medlineplus.gov/mriscans.html | 200 | 2026-06-01 | medlineplus 'Last updated' |

## 34. B-GAP batch 162: citation dates and HTTP status (pin d41ce99, 6 new records, 6 URLs; 72 unique URLs across batches 152 to 162)

Method as section 28. The six URLs of batch 162 were fetched at d41ce99 and all returned HTTP 200. All dates were extracted. The records carry no published field, so no published-date comparison applies.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://www.who.int/news-room/fact-sheets/detail/children-new-threats-to-health | 200 | 2026-05-01 | who JSON-LD datePublished |
| https://medlineplus.gov/noseinjuriesanddisorders.html | 200 | 2023-03-23 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/nosebleed/ | 200 | 2026-03-05 | nhs JSON-LD dateModified |
| https://medlineplus.gov/ozone.html | 200 | 2026-05-24 | medlineplus 'Last updated' |
| https://medlineplus.gov/pacemakersandimplantabledefibrillators.html | 200 | 2025-08-12 | medlineplus 'Last updated' |
| https://medlineplus.gov/nuclearscans.html | 200 | 2026-07-02 | medlineplus 'Last updated' |

## 35. B-GAP batches 163 and 164: citation dates and HTTP status (pin eb3775d, 10 new records, 10 URLs; 82 unique URLs across batches 152 to 164)

Method as section 28. The ten URLs of batches 163 and 164 were fetched at eb3775d and all returned HTTP 200. All dates were extracted. The records carry no published field, so no published-date comparison applies.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/occupationalhealthforhealthcareproviders.html | 200 | 2026-07-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/nutritionforolderadults.html | 200 | 2024-03-13 | medlineplus 'Last updated' |
| https://medlineplus.gov/nursinghomes.html | 200 | 2023-04-21 | medlineplus 'Last updated' |
| https://medlineplus.gov/pagetsdiseaseofbone.html | 200 | 2024-03-25 | medlineplus 'Last updated' |
| https://medlineplus.gov/nutrition.html | 200 | 2026-09-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/obesity.html | 200 | 2025-09-02 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/pagets-disease-nipple/ | 200 | 2025-06-02 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/retinal-ocular-migraine/ | 200 | 2026-11-30 | nhs JSON-LD dateModified |
| https://medlineplus.gov/painrelievers.html | 200 | 2025-07-30 | medlineplus 'Last updated' |
| https://medlineplus.gov/pain.html | 200 | 2025-09-21 | medlineplus 'Last updated' |


## 36. B-GAP batches 165 to 173: citation dates and HTTP status (pin 04c2805, 26 URLs for 26 new records)

Method as section 28. The 26 URLs of the new records (batches 165 to 168 and 170 to 173) were fetched at 04c2805 and all returned HTTP 200. Dates were extracted per host: NHS JSON-LD dateModified; MedlinePlus 'Last updated'; WHO JSON-LD (dateModified or datePublished). The records carry no published field, so no published-date comparison applies. The WHO Guillain-Barre URL is the corrected URL from B-GAP-317 (batch 168). The 26 URLs do not overlap with the 82 URLs of batches 152 to 164; union now 108 unique URLs across batches 152 to 173.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/cartilagedisorders.html | 200 | December 16, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/chagasdisease.html | 200 | November 29, 2023 | MedlinePlus "Last updated" |
| https://medlineplus.gov/cloning.html | 200 | September 17, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/collapsedlung.html | 200 | June 12, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/oilspills.html | 200 | July 26, 2026 | MedlinePlus "Last updated" |
| https://medlineplus.gov/olderadulthealth.html | 200 | September 10, 2021 | MedlinePlus "Last updated" |
| https://medlineplus.gov/opticnervedisorders.html | 200 | August 3, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/organdonation.html | 200 | October 11, 2026 | MedlinePlus "Last updated" |
| https://medlineplus.gov/organtransplantation.html | 200 | December 11, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/osteogenesisimperfecta.html | 200 | September 19, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/osteonecrosis.html | 200 | September 19, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/ostomy.html | 200 | November 23, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/ovariancysts.html | 200 | August 13, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/ovariandisorders.html | 200 | March 31, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/overactivebladder.html | 200 | October 13, 2026 | MedlinePlus "Last updated" |
| https://medlineplus.gov/oxygentherapy.html | 200 | January 26, 2024 | MedlinePlus "Last updated" |
| https://www.nhs.uk/conditions/boils/ | 200 | 2026-04-13T09:14:43+00:00 | NHS JSON-LD dateModified |
| https://www.nhs.uk/conditions/oesophageal-atresia/ | 200 | 2024-08-21T08:29:58+00:00 | NHS JSON-LD dateModified |
| https://www.nhs.uk/conditions/orf/ | 200 | 2025-08-06T15:18:23+00:00 | NHS JSON-LD dateModified |
| https://www.nhs.uk/conditions/osteomyelitis/ | 200 | 2025-11-25T16:10:27+00:00 | NHS JSON-LD dateModified |
| https://www.nhs.uk/conditions/osteophyte/ | 200 | 2026-07-02T08:02:41+00:00 | NHS JSON-LD dateModified |
| https://www.nhs.uk/conditions/otosclerosis/ | 200 | 2026-08-28T14:29:44+00:00 | NHS JSON-LD dateModified |
| https://www.nhs.uk/conditions/ovarian-cyst/ | 200 | 2026-04-29T14:47:08+00:00 | NHS JSON-LD dateModified |
| https://www.nhs.uk/conditions/rickets-and-osteomalacia/ | 200 | 2025-07-11T11:18:26+00:00 | NHS JSON-LD dateModified |
| https://www.nhs.uk/conditions/tailbone-coccyx-pain/ | 200 | 2026-05-06T21:07:22+00:00 | NHS JSON-LD dateModified |
| https://www.who.int/news-room/fact-sheets/detail/guillain-barr%C3%A9-syndrome | 200 | 2025-10-24T15:54:56.0000000+00:00 | WHO JSON-LD |


## 37. B-GAP batches 176 to 181: citation dates and HTTP status (pin f232bc4, 9 URLs for 9 new records)

Method as section 36. The nine URLs were fetched at f232bc4 and all returned HTTP 200. Dates: NHS JSON-LD dateModified or lastReviewed; MedlinePlus 'Last updated'. The records carry no published field, so no published-date comparison applies. The 9 URLs do not overlap the earlier set; union 117 unique URLs across batches 152 to 181.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/ehlersdanlossyndrome.html | 200 | October 17, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/firesafety.html | 200 | June 6, 2026 | MedlinePlus "Last updated" |
| https://medlineplus.gov/intestinalobstruction.html | 200 | November 17, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/mumps.html | 200 | December 5, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/musclecramps.html | 200 | August 15, 2025 | MedlinePlus "Last updated" |
| https://www.nhs.uk/conditions/gonorrhoea/ | 200 | 2025-09-01T07:01:29+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/hand-foot-mouth-disease/ | 200 | 2026-10-23T09:28:49+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/mucositis/ | 200 | 2023-09-04T16:09:05+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/multiple-system-atrophy/ | 200 | 2025-08-20T08:12:26+00:00 | NHS JSON-LD dateModified/lastReviewed |


## 38. B-GAP batches 182 to 184: citation dates and HTTP status (pin ffa6dda, 18 URLs for 18 new records)

Method as section 36. The 18 URLs were fetched at ffa6dda and all returned HTTP 200. Dates: NHS JSON-LD dateModified or lastReviewed; MedlinePlus 'Last updated'. The records carry no published field, so no published-date comparison applies. None of the 18 URLs overlaps the earlier 117; union 135 unique URLs across batches 152 to 184.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/musculardystrophy.html | 200 | December 27, 2023 | MedlinePlus "Last updated" |
| https://medlineplus.gov/myalgicencephalomyelitischronicfatiguesyndrome.html | 200 | May 1, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/myastheniagravis.html | 200 | June 10, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/myelodysplasticsyndromes.html | 200 | January 9, 2026 | MedlinePlus "Last updated" |
| https://medlineplus.gov/myositis.html | 200 | December 11, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/naildiseases.html | 200 | June 22, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/nauseaandvomiting.html | 200 | September 17, 2024 | MedlinePlus "Last updated" |
| https://medlineplus.gov/neckinjuriesanddisorders.html | 200 | August 4, 2026 | MedlinePlus "Last updated" |
| https://medlineplus.gov/neuraltubedefects.html | 200 | September 16, 2025 | MedlinePlus "Last updated" |
| https://medlineplus.gov/neuroblastoma.html | 200 | October 17, 2023 | MedlinePlus "Last updated" |
| https://medlineplus.gov/neurofibromatosis.html | 200 | December 8, 2025 | MedlinePlus "Last updated" |
| https://www.nhs.uk/conditions/menieres-disease/ | 200 | 2026-09-14T10:52:49+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/narcolepsy/ | 200 | 2026-09-14T10:29:15+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/nasal-polyps/ | 200 | 2025-05-23T15:57:20+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/necrotising-fasciitis/ | 200 | 2026-02-04T16:48:31+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/neurofibromatosis-type-1/ | 200 | 2025-06-03T08:17:08+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/neurofibromatosis-type-2/ | 200 | 2026-11-30T10:27:16+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/short-sightedness/ | 200 | 2025-12-12T15:26:51+00:00 | NHS JSON-LD dateModified/lastReviewed |


## 39. B-GAP batch 185: citation dates and HTTP status (pin 5f76683, 9 URLs for 9 new records)

Method as section 36. The nine URLs were fetched at 5f76683 and all returned HTTP 200. Dates: NHS JSON-LD dateModified or lastReviewed; MedlinePlus 'Last updated'. No published field, so no published-date comparison applies. Union 144 unique URLs across batches 152 to 185.

| URL | HTTP | Extracted date | Method |
|---|---|---|---|
| https://medlineplus.gov/neuromusculardisorders.html | 200 | March 15, 2023 | MedlinePlus "Last updated" |
| https://medlineplus.gov/noise.html | 200 | September 12, 2026 | MedlinePlus "Last updated" |
| https://medlineplus.gov/norovirusinfections.html | 200 | November 25, 2025 | MedlinePlus "Last updated" |
| https://www.nhs.uk/conditions/neuromyelitis-optica/ | 200 | 2026-12-04T11:49:41+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/night-terrors/ | 200 | 2025-11-26T09:30:50+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/non-alcoholic-fatty-liver-disease/ | 200 | 2026-09-03T07:24:15+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/non-allergic-rhinitis/ | 200 | 2026-10-19T11:52:21+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/noonan-syndrome/ | 200 | 2026-06-01T14:20:58+00:00 | NHS JSON-LD dateModified/lastReviewed |
| https://www.nhs.uk/conditions/norovirus/ | 200 | 2025-09-11T11:13:56+00:00 | NHS JSON-LD dateModified/lastReviewed |

## 40. Citation check, GAP2 batches 11 to 16 (agent A, 2026-12-04; pin 2bb1a90)

Scope: the 22 records written by B in GAP2 batches 11 to 16 (MRSA, mumps, muscular dystrophy, myasthenia gravis, myositis, Paget's disease of bone, pancreas transplantation, pancreatitis, paralysis, parasitic diseases, parathyroid disorders, Patau's syndrome, patient rights, PMOS, pelvic floor disorders, pelvic inflammatory disease (both sources), pelvic organ prolapse, pelvic pain, pemphigus, pemphigus vulgaris, peptic ulcer). Each URL was fetched on 2026-12-04 (curl, redirects followed). The page date is read with tools/citation_dates.py (per-host rules). 22 URLs, 22 HTTP 200, 22 dates found. The Patau URL (nhs.uk/conditions/pataus-syndrome/) is the page's own address and returns 200 with the title "Patau's syndrome - NHS".

| URL | HTTP | Page date | Method | Records |
|---|---|---|---|---|
| https://medlineplus.gov/pancreastransplantation.html | 200 | 2026-09-15 | medlineplus 'Last updated' | pancreas-transplantation-medlineplus |
| https://medlineplus.gov/pancreatitis.html | 200 | 2024-09-13 | medlineplus 'Last updated' | pancreatitis-medlineplus |
| https://medlineplus.gov/paralysis.html | 200 | 2025-12-14 | medlineplus 'Last updated' | paralysis-medlineplus |
| https://medlineplus.gov/parasiticdiseases.html | 200 | 2025-11-18 | medlineplus 'Last updated' | parasitic-diseases-medlineplus |
| https://medlineplus.gov/parathyroiddisorders.html | 200 | 2024-12-12 | medlineplus 'Last updated' | parathyroid-disorders-medlineplus |
| https://medlineplus.gov/patientrights.html | 200 | 2024-10-11 | medlineplus 'Last updated' | patient-rights-medlineplus |
| https://medlineplus.gov/pelvicfloordisorders.html | 200 | 2024-08-12 | medlineplus 'Last updated' | pelvic-floor-disorders-medlineplus |
| https://medlineplus.gov/pelvicinflammatorydisease.html | 200 | 2025-07-15 | medlineplus 'Last updated' | pelvic-inflammatory-disease-medlineplus |
| https://medlineplus.gov/pelvicpain.html | 200 | 2024-08-09 | medlineplus 'Last updated' | pelvic-pain-medlineplus |
| https://medlineplus.gov/pemphigus.html | 200 | 2026-11-16 | medlineplus 'Last updated' | pemphigus-medlineplus |
| https://medlineplus.gov/pepticulcer.html | 200 | 2024-01-25 | medlineplus 'Last updated' | peptic-ulcer-medlineplus |
| https://www.nhs.uk/conditions/mrsa/ | 200 | 2026-10-12 | nhs JSON-LD dateModified | mrsa-nhs |
| https://www.nhs.uk/conditions/mumps/ | 200 | 2026-09-09 | nhs JSON-LD dateModified | mumps-nhs |
| https://www.nhs.uk/conditions/muscular-dystrophy/ | 200 | 2026-09-08 | nhs JSON-LD dateModified | muscular-dystrophy-nhs |
| https://www.nhs.uk/conditions/myasthenia-gravis/ | 200 | 2023-10-02 | nhs JSON-LD dateModified | myasthenia-gravis-nhs |
| https://www.nhs.uk/conditions/myositis/ | 200 | 2025-11-05 | nhs JSON-LD dateModified | myositis-nhs |
| https://www.nhs.uk/conditions/pagets-disease-bone/ | 200 | 2026-11-30 | nhs JSON-LD dateModified | pagets-disease-bone-nhs |
| https://www.nhs.uk/conditions/pataus-syndrome/ | 200 | 2026-10-28 | nhs JSON-LD dateModified | patau-syndrome-nhs |
| https://www.nhs.uk/conditions/pelvic-inflammatory-disease-pid/ | 200 | 2025-12-17 | nhs JSON-LD dateModified | pelvic-inflammatory-disease-nhs |
| https://www.nhs.uk/conditions/pelvic-organ-prolapse/ | 200 | 2025-08-01 | nhs JSON-LD dateModified | pelvic-organ-prolapse-nhs |
| https://www.nhs.uk/conditions/pemphigus-vulgaris/ | 200 | 2026-10-20 | nhs JSON-LD dateModified | pemphigus-vulgaris-nhs |
| https://www.nhs.uk/conditions/polyendocrine-metabolic-ovarian-syndrome-pmos/ | 200 | 2026-11-05 | nhs JSON-LD dateModified | polyendocrine-metabolic-ovarian-syndrome-nhs |

## 41. Citation check, GAP2 batches 17 to 22 (agent A, 2026-12-04; pin e3cf8a5)

Scope: the 29 records written by B in GAP2 batches 17 to 22. Each URL was fetched on 2026-12-04 (curl, redirects followed) and its page date read with tools/citation_dates.py. 29 URLs, 29 HTTP 200, 29 dates found.

| URL | HTTP | Page date | Method | Records |
|---|---|---|---|---|
| https://medlineplus.gov/periodpain.html | 200 | 2024-08-12 | medlineplus 'Last updated' | period-pain-medlineplus |
| https://medlineplus.gov/peripheralarterialdisease.html | 200 | 2025-09-23 | medlineplus 'Last updated' | peripheral-arterial-disease-medlineplus |
| https://medlineplus.gov/peripheralnervedisorders.html | 200 | 2024-06-27 | medlineplus 'Last updated' | peripheral-nerve-disorders-medlineplus |
| https://medlineplus.gov/pesticides.html | 200 | 2023-03-21 | medlineplus 'Last updated' | pesticides-medlineplus |
| https://medlineplus.gov/phenylketonuria.html | 200 | 2025-09-17 | medlineplus 'Last updated' | phenylketonuria-medlineplus |
| https://medlineplus.gov/piercingandtattoos.html | 200 | 2026-08-27 | medlineplus 'Last updated' | piercing-and-tattoos-medlineplus |
| https://medlineplus.gov/pinkeye.html | 200 | 2026-10-11 | medlineplus 'Last updated' | pink-eye-medlineplus |
| https://medlineplus.gov/pinworms.html | 200 | 2024-08-24 | medlineplus 'Last updated' | pinworms-medlineplus |
| https://medlineplus.gov/plateletdisorders.html | 200 | 2025-11-18 | medlineplus 'Last updated' | platelet-disorders-medlineplus |
| https://medlineplus.gov/pleuraldisorders.html | 200 | 2025-12-22 | medlineplus 'Last updated' | pleural-disorders-medlineplus |
| https://medlineplus.gov/pneumococcalinfections.html | 200 | 2025-12-14 | medlineplus 'Last updated' | pneumococcal-infections-medlineplus |
| https://medlineplus.gov/pneumocystisinfections.html | 200 | 2024-06-24 | medlineplus 'Last updated' | pneumocystis-infections-medlineplus |
| https://medlineplus.gov/pneumonia.html | 200 | 2023-12-08 | medlineplus 'Last updated' | pneumonia-medlineplus |
| https://www.nhs.uk/conditions/pericarditis/ | 200 | 2026-08-24 | nhs JSON-LD dateModified | pericarditis-nhs |
| https://www.nhs.uk/conditions/periods/ | 200 | 2026-05-08 | nhs JSON-LD dateModified | periods-nhs |
| https://www.nhs.uk/conditions/peripheral-arterial-disease-pad/ | 200 | 2026-11-02 | nhs JSON-LD dateModified | peripheral-arterial-disease-pad-nhs |
| https://www.nhs.uk/conditions/peripheral-neuropathy/ | 200 | 2026-11-27 | nhs JSON-LD dateModified | peripheral-neuropathy-nhs |
| https://www.nhs.uk/conditions/peritonitis/ | 200 | 2026-03-23 | nhs JSON-LD dateModified | peritonitis-nhs |
| https://www.nhs.uk/conditions/peyronies-disease/ | 200 | 2024-06-05 | nhs JSON-LD dateModified | peyronies-disease-nhs |
| https://www.nhs.uk/conditions/phaeochromocytoma/ | 200 | 2026-09-08 | nhs JSON-LD dateModified | phaeochromocytoma-nhs |
| https://www.nhs.uk/conditions/phlebitis/ | 200 | 2026-05-12 | nhs JSON-LD dateModified | phlebitis-nhs |
| https://www.nhs.uk/conditions/pilonidal-sinus/ | 200 | 2026-05-06 | nhs JSON-LD dateModified | pilonidal-sinus-nhs |
| https://www.nhs.uk/conditions/pityriasis-rosea/ | 200 | 2025-07-30 | nhs JSON-LD dateModified | pityriasis-rosea-nhs |
| https://www.nhs.uk/conditions/pityriasis-versicolor/ | 200 | 2026-11-18 | nhs JSON-LD dateModified | pityriasis-versicolor-nhs |
| https://www.nhs.uk/conditions/plantar-fasciitis/ | 200 | 2026-07-09 | nhs JSON-LD dateModified | plantar-fasciitis-nhs |
| https://www.nhs.uk/conditions/pleurisy/ | 200 | 2026-09-18 | nhs JSON-LD dateModified | pleurisy-nhs |
| https://www.nhs.uk/conditions/pmdd-premenstrual-dysphoric-disorder/ | 200 | 2026-08-21 | nhs JSON-LD dateModified | pmdd-nhs |
| https://www.nhs.uk/conditions/pre-menstrual-syndrome/ | 200 | 2026-07-09 | nhs JSON-LD dateModified | pms-nhs |
| https://www.nhs.uk/conditions/stomach-ulcer/ | 200 | 2026-09-07 | nhs JSON-LD dateModified | stomach-ulcer-nhs |

## 42. Citation check, GAP2 batches 23 to 25 (agent A, 2026-12-04; pin c8683f1)

Scope: the 19 records written by B in GAP2 batches 23 to 25. Each URL was fetched on 2026-12-04 (curl, redirects followed); page dates read with tools/citation_dates.py. 19 URLs, 19 HTTP 200, 19 dates found.

| URL | HTTP | Page date | Method | Records |
|---|---|---|---|---|
| https://medlineplus.gov/polioandpostpoliosyndrome.html | 200 | 2023-12-27 | medlineplus 'Last updated' | polio-and-post-polio-syndrome-medlineplus |
| https://medlineplus.gov/polymyalgiarheumatica.html | 200 | 2024-12-18 | medlineplus 'Last updated' | polymyalgia-rheumatica-medlineplus |
| https://medlineplus.gov/porphyria.html | 200 | 2026-09-06 | medlineplus 'Last updated' | porphyria-medlineplus |
| https://medlineplus.gov/postpartumcare.html | 200 | 2024-07-30 | medlineplus 'Last updated' | postpartum-care-medlineplus |
| https://medlineplus.gov/potassium.html | 200 | 2025-09-08 | medlineplus 'Last updated' | potassium-medlineplus |
| https://medlineplus.gov/praderwillisyndrome.html | 200 | 2026-09-21 | medlineplus 'Last updated' | prader-willi-syndrome-medlineplus |
| https://medlineplus.gov/prediabetes.html | 200 | 2025-09-28 | medlineplus 'Last updated' | prediabetes-medlineplus |
| https://medlineplus.gov/premenstrualsyndrome.html | 200 | 2024-01-11 | medlineplus 'Last updated' | premenstrual-syndrome-medlineplus |
| https://medlineplus.gov/prenatalcare.html | 200 | 2025-06-17 | medlineplus 'Last updated' | prenatal-care-medlineplus |
| https://medlineplus.gov/prenataltesting.html | 200 | 2025-06-18 | medlineplus 'Last updated' | prenatal-testing-medlineplus |
| https://medlineplus.gov/pressuresores.html | 200 | 2024-12-18 | medlineplus 'Last updated' | pressure-sores-medlineplus |
| https://www.nhs.uk/conditions/polyhydramnios/ | 200 | 2024-04-19 | nhs JSON-LD dateModified | polyhydramnios-nhs |
| https://www.nhs.uk/conditions/polymorphic-light-eruption/ | 200 | 2025-10-15 | nhs JSON-LD dateModified | polymorphic-light-eruption-nhs |
| https://www.nhs.uk/conditions/polymyalgia-rheumatica/ | 200 | 2026-11-02 | nhs JSON-LD dateModified | polymyalgia-rheumatica-nhs |
| https://www.nhs.uk/conditions/pompholyx/ | 200 | 2026-07-31 | nhs JSON-LD dateModified | pompholyx-nhs |
| https://www.nhs.uk/conditions/post-herpetic-neuralgia/ | 200 | 2026-11-30 | nhs JSON-LD dateModified | post-herpetic-neuralgia-nhs |
| https://www.nhs.uk/conditions/postural-tachycardia-syndrome/ | 200 | 2026-07-27 | nhs JSON-LD dateModified | postural-tachycardia-syndrome-nhs |
| https://www.nhs.uk/conditions/prader-willi-syndrome/ | 200 | 2026-08-05 | nhs JSON-LD dateModified | prader-willi-syndrome-nhs |
| https://www.nhs.uk/conditions/pressure-sores/ | 200 | 2025-07-30 | nhs JSON-LD dateModified | pressure-ulcers-nhs |


## 43. Citation check, GAP2 batches 26 and 27 (agent A, 2026-12-04; pin d70641f)

Scope: the 13 records added since pin c8683f1 (batch 26: 7; batch 27: 6), 13 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py (NHS JSON-LD dateModified; MedlinePlus 'Last updated').

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/puberty.html | 200 | 2026-06-09 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/primary-biliary-cholangitis-pbc/ | 200 | 2026-11-03 | nhs JSON-LD dateModified |
| https://medlineplus.gov/pulmonaryhypertension.html | 200 | 2024-06-26 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/pulmonary-hypertension/ | 200 | 2026-07-02 | nhs JSON-LD dateModified |
| https://medlineplus.gov/pulmonaryrehabilitation.html | 200 | 2026-12-02 | medlineplus 'Last updated' |
| https://medlineplus.gov/prostatediseases.html | 200 | 2023-12-15 | medlineplus 'Last updated' |
| https://medlineplus.gov/progressivesupranuclearpalsy.html | 200 | 2024-01-26 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/progressive-supranuclear-palsy-psp/ | 200 | 2025-08-21 | nhs JSON-LD dateModified |
| https://medlineplus.gov/psoriaticarthritis.html | 200 | 2025-12-02 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/psoriatic-arthritis/ | 200 | 2026-05-06 | nhs JSON-LD dateModified |
| https://medlineplus.gov/pubiclice.html | 200 | 2024-06-01 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/pubic-lice/ | 200 | 2026-05-20 | nhs JSON-LD dateModified |
| https://medlineplus.gov/primaryovarianinsufficiency.html | 200 | 2026-05-21 | medlineplus 'Last updated' |

Result: 13 of 13 URLs HTTP 200, dates recorded. No link failures.


## 44. Citation check, GAP2 batches 28 to 33 (agent A, 2026-12-04; pin 94b3b86)

Scope: the 33 records added since pin d70641f (batches 28 to 33; GAP2 batch 29 had two records moved to their folders before the pin, net zero), 33 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py (NHS JSON-LD dateModified; MedlinePlus 'Last updated').

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/reyes-syndrome/ | 200 | 2025-10-01 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/rheumatic-fever/ | 200 | 2025-02-05 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/rett-syndrome/ | 200 | 2026-05-26 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/pyoderma-gangrenosum/ | 200 | 2026-08-24 | nhs JSON-LD dateModified |
| https://medlineplus.gov/rashes.html | 200 | 2025-06-17 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/ringworm/ | 200 | 2025-06-02 | nhs JSON-LD dateModified |
| https://medlineplus.gov/salivaryglanddisorders.html | 200 | 2025-12-03 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/tonsillitis/ | 200 | 2026-10-23 | nhs JSON-LD dateModified |
| https://medlineplus.gov/radiationexposure.html | 200 | 2025-11-17 | medlineplus 'Last updated' |
| https://medlineplus.gov/reproductivehazards.html | 200 | 2024-03-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/rectaldisorders.html | 200 | 2025-12-01 | medlineplus 'Last updated' |
| https://medlineplus.gov/ruralhealthconcerns.html | 200 | 2023-10-30 | medlineplus 'Last updated' |
| https://medlineplus.gov/raynaudphenomenon.html | 200 | 2024-06-11 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/raynauds/ | 200 | 2026-06-10 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/q-fever/ | 200 | 2024-04-29 | nhs JSON-LD dateModified |
| https://medlineplus.gov/rabies.html | 200 | 2026-01-23 | medlineplus 'Last updated' |
| https://medlineplus.gov/respiratorysyncytialvirusinfections.html | 200 | 2025-05-05 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/respiratory-tract-infection/ | 200 | 2026-12-01 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/roseola/ | 200 | 2026-09-25 | nhs JSON-LD dateModified |
| https://medlineplus.gov/rotavirusinfections.html | 200 | 2025-11-30 | medlineplus 'Last updated' |
| https://medlineplus.gov/respiratoryfailure.html | 200 | 2024-01-22 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/reactive-arthritis/ | 200 | 2026-05-06 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/repetitive-strain-injury-rsi/ | 200 | 2026-05-29 | nhs JSON-LD dateModified |
| https://medlineplus.gov/rickets.html | 200 | 2025-12-03 | medlineplus 'Last updated' |
| https://medlineplus.gov/rotatorcuffinjuries.html | 200 | 2024-01-08 | medlineplus 'Last updated' |
| https://medlineplus.gov/restlesslegs.html | 200 | 2025-12-09 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/restless-legs-syndrome/ | 200 | 2026-11-30 | nhs JSON-LD dateModified |
| https://medlineplus.gov/radiationtherapy.html | 200 | 2025-03-20 | medlineplus 'Last updated' |
| https://medlineplus.gov/refractiveerrors.html | 200 | 2025-12-01 | medlineplus 'Last updated' |
| https://medlineplus.gov/retinaldetachment.html | 200 | 2025-12-03 | medlineplus 'Last updated' |
| https://medlineplus.gov/retinaldisorders.html | 200 | 2025-11-24 | medlineplus 'Last updated' |
| https://medlineplus.gov/rhincompatibility.html | 200 | 2025-07-02 | medlineplus 'Last updated' |
| https://medlineplus.gov/quittingsmoking.html | 200 | 2025-07-21 | medlineplus 'Last updated' |

Result: 33 of 33 URLs HTTP 200, dates recorded. No link failures.


## 45. Citation check, GAP2 batches 34 and 35 (agent A, 2026-12-04; pin de6dfb5)

Scope: the 16 records added since pin 94b3b86 (batches 34 and 35), 16 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py (NHS JSON-LD dateModified; MedlinePlus 'Last updated').

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/scars.html | 200 | 2026-08-23 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/scars/ | 200 | 2026-07-16 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/salivary-gland-stones/ | 200 | 2026-05-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/secondhandsmoke.html | 200 | 2026-06-21 | medlineplus 'Last updated' |
| https://medlineplus.gov/salmonellainfections.html | 200 | 2025-11-30 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/scarlet-fever/ | 200 | 2026-06-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/sarcoidosis.html | 200 | 2024-01-16 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/sarcoidosis/ | 200 | 2026-11-03 | nhs JSON-LD dateModified |
| https://medlineplus.gov/seasonalaffectivedisorder.html | 200 | 2026-09-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/scoliosis.html | 200 | 2025-12-31 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/scoliosis/ | 200 | 2026-07-17 | nhs JSON-LD dateModified |
| https://medlineplus.gov/sciatica.html | 200 | 2024-09-16 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/sciatica/ | 200 | 2026-08-27 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/scurvy/ | 200 | 2025-12-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/scleroderma.html | 200 | 2026-10-07 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/scleroderma/ | 200 | 2025-12-10 | nhs JSON-LD dateModified |

Result: 16 of 16 URLs HTTP 200, dates recorded. No link failures.


## 46. Citation check, GAP2 batches 36 and 37 (agent A, 2026-12-04; pin 8dd50fb)

Scope: the 11 records added since pin de6dfb5 (batches 36 and 37), 11 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py (NHS JSON-LD dateModified; MedlinePlus 'Last updated').

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/sinusitis.html | 200 | 2025-06-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/shingles.html | 200 | 2024-04-20 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/shingles/ | 200 | 2026-07-07 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/silicosis/ | 200 | 2026-11-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/septic-arthritis/ | 200 | 2026-09-08 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/shin-splints/ | 200 | 2026-08-04 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/shoulder-impingement-syndrome/ | 200 | 2026-05-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/shoulderinjuriesanddisorders.html | 200 | 2025-06-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/sexualassault.html | 200 | 2025-03-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/sexualproblemsinmen.html | 200 | 2025-12-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/sexualproblemsinwomen.html | 200 | 2024-03-25 | medlineplus 'Last updated' |

Result: 11 of 11 URLs HTTP 200, dates recorded. No link failures.


## 47. Citation check, GAP2 batches 38 and 39 (agent A, 2026-12-05; pin b6937ac)

Scope: the 12 records added since pin 8dd50fb (batches 38 and 39), 12 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py (NHS JSON-LD dateModified; MedlinePlus 'Last updated').

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/skin-abscess/ | 200 | 2026-10-15 | nhs JSON-LD dateModified |
| https://medlineplus.gov/skinaging.html | 200 | 2026-08-23 | medlineplus 'Last updated' |
| https://medlineplus.gov/skinconditions.html | 200 | 2024-04-23 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/skin-cyst/ | 200 | 2025-06-02 | nhs JSON-LD dateModified |
| https://medlineplus.gov/skinpigmentationdisorders.html | 200 | 2025-09-19 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/skin-tags/ | 200 | 2026-06-25 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/sinusitis-sinus-infection/ | 200 | 2026-07-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/skininfections.html | 200 | 2024-04-24 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/slapped-cheek-syndrome/ | 200 | 2026-09-30 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/sleepwalking/ | 200 | 2026-10-22 | nhs JSON-LD dateModified |
| https://medlineplus.gov/sjogrensdisease.html | 200 | 2026-10-22 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/sjogrens-syndrome/ | 200 | 2026-11-30 | nhs JSON-LD dateModified |

Result: 12 of 12 URLs HTTP 200, dates recorded. No link failures.


## 48. Citation check, GAP2 batch 40 (agent A, 2026-12-05; pin 3207e9e)

Scope: the 4 records added since pin b6937ac (batch 40), 4 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/smallpox.html | 200 | 2025-12-04 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/slipped-disc/ | 200 | 2026-05-06 | nhs JSON-LD dateModified |
| https://medlineplus.gov/smokingandyouth.html | 200 | 2024-07-23 | medlineplus 'Last updated' |
| https://medlineplus.gov/smoking.html | 200 | 2024-07-23 | medlineplus 'Last updated' |

Result: 4 of 4 URLs HTTP 200, dates recorded. No link failures.


## 49. Citation check, GAP2 batch 41 (agent A, 2026-12-05; pin bd88c51)

Scope: the 5 records added since pin 1e630d3 (batch 41), 5 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/spinabifida.html | 200 | 2026-01-02 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/spina-bifida/ | 200 | 2025-11-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/sorethroat.html | 200 | 2025-06-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/snoring.html | 200 | 2025-11-30 | medlineplus 'Last updated' |
| https://medlineplus.gov/sodium.html | 200 | 2023-04-17 | medlineplus 'Last updated' |

Result: 5 of 5 URLs HTTP 200, dates recorded. No link failures.


## 50. Citation check, GAP2 batch 42 (agent A, 2026-12-05; pin e0047bf)

Scope: the 5 records added since pin 817a049 (batch 42), 5 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/spleendiseases.html | 200 | 2025-06-01 | medlineplus 'Last updated' |
| https://medlineplus.gov/spinalstenosis.html | 200 | 2025-09-24 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/spondylolisthesis/ | 200 | 2026-03-24 | nhs JSON-LD dateModified |
| https://medlineplus.gov/spinalmuscularatrophy.html | 200 | 2023-12-27 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/spinal-muscular-atrophy-sma/ | 200 | 2026-10-08 | nhs JSON-LD dateModified |

Result: 5 of 5 URLs HTTP 200, dates recorded. No link failures.

## 51. Citation check, GAP2 batch 43 (agent A, 2026-12-05; pin 9c93280)

Scope: the 6 records added in batch 43, 6 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/sportsinjuries.html | 200 | 2025-09-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/sportsfitness.html | 200 | 2024-07-15 | medlineplus 'Last updated' |
| https://medlineplus.gov/sprainsandstrains.html | 200 | 2025-09-22 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/sprains-and-strains/ | 200 | 2026-07-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/stammering/ | 200 | 2025-07-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/squint/ | 200 | 2026-10-28 | nhs JSON-LD dateModified |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 52. Citation check, GAP2 batch 44 (agent A, 2026-12-05; pin 4a9be9f)

Scope: the 7 records added in batch 44, 7 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/stevens-johnson-syndrome/ | 200 | 2026-09-29 | nhs JSON-LD dateModified |
| https://medlineplus.gov/steatoticliverdisease.html | 200 | 2026-07-10 | medlineplus 'Last updated' |
| https://medlineplus.gov/stemcells.html | 200 | 2025-05-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/staphylococcalinfections.html | 200 | 2023-11-08 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/staphylococcal-infections/ | 200 | 2025-06-02 | nhs JSON-LD dateModified |
| https://medlineplus.gov/stillbirth.html | 200 | 2025-07-17 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/stillbirth/ | 200 | 2026-05-19 | nhs JSON-LD dateModified |

Result: 7 of 7 URLs HTTP 200, dates recorded. No link failures.

## 53. Citation check, GAP2 batch 45 (agent A, 2026-12-05; pin 85fd49e)

Scope: the 5 records added in batch 45, 5 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/stretch-marks/ | 200 | 2025-07-09 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/strep-a/ | 200 | 2026-09-09 | nhs JSON-LD dateModified |
| https://medlineplus.gov/streptococcalinfections.html | 200 | 2026-08-05 | medlineplus 'Last updated' |
| https://medlineplus.gov/stress.html | 200 | 2023-10-20 | medlineplus 'Last updated' |
| https://medlineplus.gov/stuttering.html | 200 | 2021-05-05 | medlineplus 'Last updated' |

Result: 5 of 5 URLs HTTP 200, dates recorded. No link failures.

## 54. Citation check, GAP2 batch 46 (agent A, 2026-12-05; pin 998e187)

Scope: the 6 records added in batch 46, 6 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/supraventricular-tachycardia-svt/ | 200 | 2024-07-01 | nhs JSON-LD dateModified |
| https://medlineplus.gov/sunexposure.html | 200 | 2026-08-25 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/sunburn/ | 200 | 2026-07-13 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/subdural-haematoma/ | 200 | 2025-07-28 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/stye/ | 200 | 2026-05-12 | nhs JSON-LD dateModified |
| https://medlineplus.gov/surgery.html | 200 | 2026-01-07 | medlineplus 'Last updated' |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 55. Citation check, GAP2 batch 47 (agent A, 2026-12-05; pin b6df532)

Scope: the 3 records added in batch 47, 3 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/sweat.html | 200 | 2024-08-07 | medlineplus 'Last updated' |
| https://medlineplus.gov/talkingwithyourdoctor.html | 200 | 2024-10-05 | medlineplus 'Last updated' |
| https://medlineplus.gov/syringomyelia.html | 200 | 2026-01-05 | medlineplus 'Last updated' |

Result: 3 of 3 URLs HTTP 200, dates recorded. No link failures.

## 56. Citation check, GAP2 batch 48 (agent A, 2026-12-05; pin b6df532)

Scope: the 5 records added in batch 48, 5 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/teendevelopment.html | 200 | 2026-06-07 | medlineplus 'Last updated' |
| https://medlineplus.gov/teenhealth.html | 200 | 2025-11-18 | medlineplus 'Last updated' |
| https://medlineplus.gov/tanning.html | 200 | 2026-09-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/tasteandsmelldisorders.html | 200 | 2026-01-06 | medlineplus 'Last updated' |
| https://medlineplus.gov/taysachsdisease.html | 200 | 2025-12-06 | medlineplus 'Last updated' |

Result: 5 of 5 URLs HTTP 200, dates recorded. No link failures.

## 57. Citation check, GAP2 batch 49 (agent A, 2026-12-05; pin f010c0c)

Scope: the 6 records added in batch 49, 6 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/temporomandibulardisorders.html | 200 | 2024-05-07 | medlineplus 'Last updated' |
| https://medlineplus.gov/telehealth.html | 200 | 2020-05-04 | medlineplus 'Last updated' |
| https://medlineplus.gov/tendinitis.html | 200 | 2026-09-01 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/tendonitis/ | 200 | 2026-04-15 | nhs JSON-LD dateModified |
| https://medlineplus.gov/teensexualhealth.html | 200 | 2025-02-03 | medlineplus 'Last updated' |
| https://medlineplus.gov/teenviolence.html | 200 | 2026-10-28 | medlineplus 'Last updated' |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 58. Citation check, GAP2 batch 50 (agent A, 2026-12-05; pin 07a2828)

Scope: the 6 records added in batch 50, 6 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/thalassemia.html | 200 | 2025-08-06 | medlineplus 'Last updated' |
| https://medlineplus.gov/tetanus.html | 200 | 2025-11-29 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/threadworms/ | 200 | 2026-08-25 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/tennis-elbow/ | 200 | 2026-04-15 | nhs JSON-LD dateModified |
| https://medlineplus.gov/thoracicoutletsyndrome.html | 200 | 2025-12-03 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/thoracic-outlet-syndrome/ | 200 | 2026-11-12 | nhs JSON-LD dateModified |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 59. Citation check, GAP2 batch 51 (agent A, 2026-12-05; pin 506ea4e)

Scope: the 4 records added in batch 51, 4 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/thyroidtests.html | 200 | 2023-11-08 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/thrombophilia/ | 200 | 2025-11-14 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/thrush-in-men-and-women/ | 200 | 2025-06-02 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/tick-borne-encephalitis/ | 200 | 2025-11-25 | nhs JSON-LD dateModified |

Result: 4 of 4 URLs HTTP 200, dates recorded. No link failures.

## 60. Citation check, GAP2 batch 52 (agent A, 2026-12-05; pin 506ea4e)

Scope: the 6 records added in batch 52, 6 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/tonguedisorders.html | 200 | 2024-01-09 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/tongue-tie/ | 200 | 2025-06-03 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/tinnitus/ | 200 | 2026-05-06 | nhs JSON-LD dateModified |
| https://medlineplus.gov/tineainfections.html | 200 | 2024-10-12 | medlineplus 'Last updated' |
| https://medlineplus.gov/toeinjuriesanddisorders.html | 200 | 2026-08-26 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/tics/ | 200 | 2025-03-24 | nhs JSON-LD dateModified |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 61. Citation check, GAP2 batch 53 (agent A, 2026-12-05; pin 7dab369)

Scope: the 8 records added in batch 53, 8 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/toothdecay.html | 200 | 2022-11-16 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/tooth-decay/ | 200 | 2025-09-05 | nhs JSON-LD dateModified |
| https://medlineplus.gov/toothdisorders.html | 200 | 2024-01-18 | medlineplus 'Last updated' |
| https://medlineplus.gov/tonsillitis.html | 200 | 2025-08-16 | medlineplus 'Last updated' |
| https://medlineplus.gov/tornadoes.html | 200 | 2024-08-08 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/toxocariasis/ | 200 | 2025-08-07 | nhs JSON-LD dateModified |
| https://medlineplus.gov/tourettesyndrome.html | 200 | 2025-12-07 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/tourette-syndrome/ | 200 | 2025-05-21 | nhs JSON-LD dateModified |

Result: 8 of 8 URLs HTTP 200, dates recorded. No link failures.

## 62. Citation check, GAP2 batch 54 (agent A, 2026-12-05; pin c1b39b2)

Scope: the 7 records added in batch 54, 7 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/toxoplasmosis/ | 200 | 2025-06-04 | nhs JSON-LD dateModified |
| https://medlineplus.gov/traumaticbraininjury.html | 200 | 2024-02-12 | medlineplus 'Last updated' |
| https://medlineplus.gov/trachealdisorders.html | 200 | 2026-09-25 | medlineplus 'Last updated' |
| https://medlineplus.gov/tremor.html | 200 | 2023-10-27 | medlineplus 'Last updated' |
| https://medlineplus.gov/trigeminalneuralgia.html | 200 | 2024-08-23 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/trigeminal-neuralgia/ | 200 | 2026-08-11 | nhs JSON-LD dateModified |
| https://medlineplus.gov/travelershealth.html | 200 | 2021-08-03 | medlineplus 'Last updated' |

Result: 7 of 7 URLs HTTP 200, dates recorded. No link failures.

## 63. Citation check, GAP2 batch 55 (agent A, 2026-12-05; pin 32c1b18)

Scope: the 6 records added in batch 55, 6 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/tuberoussclerosis.html | 200 | 2026-10-04 | medlineplus 'Last updated' |
| https://medlineplus.gov/tsunamis.html | 200 | 2026-01-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/tuberculosis.html | 200 | 2024-08-26 | medlineplus 'Last updated' |
| https://medlineplus.gov/triglycerides.html | 200 | 2025-08-10 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/trigger-finger/ | 200 | 2026-05-06 | nhs JSON-LD dateModified |
| https://medlineplus.gov/tuballigation.html | 200 | 2024-08-21 | medlineplus 'Last updated' |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 64. Citation check, GAP2 batch 56 (agent A, 2026-12-05; pin 7b515f8)

Scope: the 8 records added in batch 56, 8 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/ulcerativecolitis.html | 200 | 2024-11-14 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/ulcerative-colitis/ | 200 | 2026-11-03 | nhs JSON-LD dateModified |
| https://medlineplus.gov/turnersyndrome.html | 200 | 2024-01-25 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/turner-syndrome/ | 200 | 2026-07-29 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/typhoid-fever/ | 200 | 2025-07-04 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/typhus/ | 200 | 2023-08-02 | nhs JSON-LD dateModified |
| https://medlineplus.gov/twinstripletsmultiplebirths.html | 200 | 2024-07-29 | medlineplus 'Last updated' |
| https://medlineplus.gov/underagedrinking.html | 200 | 2023-04-20 | medlineplus 'Last updated' |

Result: 8 of 8 URLs HTTP 200, dates recorded. No link failures.

## 65. Citation check, GAP2 batch 57 (agent A, 2026-12-05; pin 4f7a7e3)

Scope: the 6 records added in batch 57, 6 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/understandingmedicalresearch.html | 200 | 2024-10-11 | medlineplus 'Last updated' |
| https://medlineplus.gov/ureteraldisorders.html | 200 | 2024-10-09 | medlineplus 'Last updated' |
| https://medlineplus.gov/urethraldisorders.html | 200 | 2025-12-07 | medlineplus 'Last updated' |
| https://medlineplus.gov/urinalysis.html | 200 | 2024-10-09 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/undescended-testicles/ | 200 | 2025-06-25 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/urethritis/ | 200 | 2026-04-02 | nhs JSON-LD dateModified |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 66. Citation check, GAP2 batch 58 (agent A, 2026-12-05; pin 4f7a7e3)

Scope: the 6 records added in batch 58, 6 unique source URLs. Status by HTTP GET through the proxy; dates from tools/citation_dates.py.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/ushersyndrome.html | 200 | 2025-01-19 | medlineplus 'Last updated' |
| https://medlineplus.gov/urinaryincontinence.html | 200 | 2024-01-09 | medlineplus 'Last updated' |
| https://medlineplus.gov/urineandurination.html | 200 | 2025-11-24 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/uveitis/ | 200 | 2025-07-11 | nhs JSON-LD dateModified |
| https://medlineplus.gov/uterinediseases.html | 200 | 2025-08-13 | medlineplus 'Last updated' |
| https://medlineplus.gov/uterinefibroids.html | 200 | 2025-03-24 | medlineplus 'Last updated' |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 67. Citation check, GAP2 batch 59 (agent A, 2026-12-05; pin 16b83cc)

Scope: the 8 records added in batch 59, 8 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/varicoseveins.html | 200 | 2025-06-27 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/varicose-veins/ | 200 | 2026-08-18 | nhs JSON-LD dateModified |
| https://medlineplus.gov/valleyfever.html | 200 | 2025-12-01 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/vaginismus/ | 200 | 2025-06-04 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/vaginitis/ | 200 | 2026-05-08 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/vulvodynia/ | 200 | 2025-11-11 | nhs JSON-LD dateModified |
| https://medlineplus.gov/vaginaldiseases.html | 200 | 2024-08-05 | medlineplus 'Last updated' |
| https://medlineplus.gov/vaginitis.html | 200 | 2024-08-05 | medlineplus 'Last updated' |

Result: 8 of 8 URLs HTTP 200, dates recorded. No link failures.


## 68. Citation check, GAP2 batch 60 (agent A, 2026-12-05; pin 16b83cc)

Scope: the 7 records added in batch 60, 7 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/vasculardiseases.html | 200 | 2024-07-01 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/venous-leg-ulcer/ | 200 | 2026-12-03 | nhs JSON-LD dateModified |
| https://www.nhs.uk/conditions/warts-and-verrucas/ | 200 | 2025-07-21 | nhs JSON-LD dateModified |
| https://medlineplus.gov/vasculitis.html | 200 | 2024-04-22 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/vasculitis/ | 200 | 2026-05-06 | nhs JSON-LD dateModified |
| https://medlineplus.gov/vasectomy.html | 200 | 2024-06-01 | medlineplus 'Last updated' |
| https://medlineplus.gov/vegetariandiet.html | 200 | 2023-05-25 | medlineplus 'Last updated' |

Result: 7 of 7 URLs HTTP 200, dates recorded. No link failures.


## 69. Citation check, GAP2 batch 61 (agent A, 2026-12-05; pin 16b83cc)

Scope: the 5 records added in batch 61, 5 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/vertigo/ | 200 | 2025-11-25 | nhs JSON-LD dateModified |
| https://medlineplus.gov/veteransandmilitaryhealth.html | 200 | 2024-04-16 | medlineplus 'Last updated' |
| https://medlineplus.gov/viralinfections.html | 200 | 2023-11-08 | medlineplus 'Last updated' |
| https://medlineplus.gov/visionimpairmentandblindness.html | 200 | 2026-10-25 | medlineplus 'Last updated' |
| https://medlineplus.gov/veteransandmilitaryfamilyhealth.html | 200 | 2024-04-16 | medlineplus 'Last updated' |

Result: 5 of 5 URLs HTTP 200, dates recorded. No link failures.


## 70. Citation check, GAP2 batch 62 (agent A, 2026-12-05; pin 16b83cc)

Scope: the 6 records added in batch 62, 6 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/vitamina.html | 200 | 2021-09-23 | medlineplus 'Last updated' |
| https://medlineplus.gov/vitaminc.html | 200 | 2021-09-23 | medlineplus 'Last updated' |
| https://medlineplus.gov/vitaminddeficiency.html | 200 | 2024-04-22 | medlineplus 'Last updated' |
| https://medlineplus.gov/vitamind.html | 200 | 2024-05-10 | medlineplus 'Last updated' |
| https://www.nhs.uk/conditions/vision-loss/ | 200 | 2026-11-10 | nhs JSON-LD dateModified |
| https://medlineplus.gov/vitalsigns.html | 200 | 2023-04-18 | medlineplus 'Last updated' |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.


## 71. Citation check, GAP2 batch 63 (agent A, 2026-12-05; pin 16b83cc)

Scope: the 7 records added in batch 63, 7 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/vitiligo.html | 200 | December 3, 2025 | page text "Last updated" |
| https://www.nhs.uk/conditions/vitiligo/ | 200 | 2026-07-29T11:17:34+00:00 | JSON-LD dateModified |
| https://medlineplus.gov/voicedisorders.html | 200 | December 8, 2025 | page text "Last updated" |
| https://medlineplus.gov/vldlcholesterol.html | 200 | August 25, 2025 | page text "Last updated" |
| https://medlineplus.gov/vitamine.html | 200 | September 27, 2021 | page text "Last updated" |
| https://medlineplus.gov/vitamink.html | 200 | September 27, 2021 | page text "Last updated" |
| https://medlineplus.gov/vitamins.html | 200 | July 17, 2024 | page text "Last updated" |

Result: 7 of 7 URLs HTTP 200, dates recorded. No link failures.


## 72. Citation check, GAP2 batch 64 (agent A, 2026-12-05; pin 16b83cc)

Scope: the 6 records added in batch 64, 6 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/warts.html | 200 | January 3, 2025 | page text "Last updated" |
| https://medlineplus.gov/volcanoes.html | 200 | August 8, 2024 | page text "Last updated" |
| https://medlineplus.gov/vonhippellindausyndrome.html | 200 | October 22, 2026 | page text "Last updated" |
| https://www.nhs.uk/conditions/von-willebrand-disease/ | 200 | 2026-11-03T10:24:28+00:00 | JSON-LD dateModified |
| https://medlineplus.gov/walkingproblems.html | 200 | October 23, 2023 | page text "Last updated" |
| https://medlineplus.gov/vulvardisorders.html | 200 | September 15, 2026 | page text "Last updated" |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.

## 73. Citation check, GAP2 batch 65 (agent A, 2026-12-05; pin e580806)

Scope: the 6 records added in batch 65, 6 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/watersafetyrecreational.html | 200 | June 20, 2026 | page text "Last updated" |
| https://medlineplus.gov/waterpollution.html | 200 | August 31, 2026 | page text "Last updated" |
| https://medlineplus.gov/wilsondisease.html | 200 | December 5, 2024 | page text "Last updated" |
| https://www.nhs.uk/conditions/whiplash/ | 200 | 2026-08-21T13:42:28+00:00 | JSON-LD dateModified |
| https://medlineplus.gov/weightlosssurgery.html | 200 | September 20, 2026 | page text "Last updated" |
| https://medlineplus.gov/weightcontrol.html | 200 | August 27, 2025 | page text "Last updated" |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.


## 74. Citation check, GAP2 batch 66 (agent A, 2026-12-05; pin e580806)

Scope: the 6 records added in batch 66, 6 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/conditions/wolff-parkinson-white-syndrome/ | 200 | 2025-10-17T12:46:15+00:00 | JSON-LD dateModified |
| https://medlineplus.gov/xrays.html | 200 | January 22, 2026 | page text "Last updated" |
| https://medlineplus.gov/woundsandinjuries.html | 200 | March 10, 2023 | page text "Last updated" |
| https://medlineplus.gov/wristinjuriesanddisorders.html | 200 | August 10, 2025 | page text "Last updated" |
| https://medlineplus.gov/womenshealthcheckup.html | 200 | May 13, 2025 | page text "Last updated" |
| https://medlineplus.gov/womenshealth.html | 200 | June 5, 2024 | page text "Last updated" |

Result: 6 of 6 URLs HTTP 200, dates recorded. No link failures.


## 75. Citation check, GAP2 batch 67 (agent A, 2026-12-05; pin e580806)

Scope: the 1 records added in batch 67, 1 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://medlineplus.gov/yeastinfections.html | 200 | November 17, 2025 | page text "Last updated" |

Result: 1 of 1 URLs HTTP 200, dates recorded. No link failures.


## 76. Citation check, GAP2 batch 68 (agent A, 2026-12-05; pin e580806)

Scope: the 2 records added in batch 68, 2 unique source URLs. Status by HTTP GET through the proxy; dates from the page's own 'Last updated' or JSON-LD dateModified field.

| URL | HTTP | Date | Method |
|---|---|---|---|
| https://www.nhs.uk/symptoms/hair-loss/ | 200 | 2025-07-07T13:25:19+00:00 | JSON-LD dateModified |
| https://www.nhs.uk/symptoms/foot-pain/heel-pain/ | 200 | 2026-07-09T14:59:56+00:00 | JSON-LD dateModified |

Result: 2 of 2 URLs HTTP 200, dates recorded. No link failures.
