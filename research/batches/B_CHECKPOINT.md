# B_CHECKPOINT - continuation checkpoint (agent B)

Date (UTC): 2026-12-04 (last update after batch 15).
Branch: ccr-8ffb3a5e-1spkyk. Scope: condition records (research/records/<system>/) and traditional-medicine records (research/records/traditional/).

## Status

- External blocker CLEARED: the owner widened the allowlist. Probe 2 (research/batches/B_SOURCE_ACCESS.md): 11 of 13 candidate hosts reachable. cochranelibrary.com returns HTTP 403 from the server; doi.org redirects to a non-allowlisted host and fails at the proxy.
- Batch 0 (blocked): superseded by the batch 1 run; see the history in the diary.
- Batch 1 (cardiovascular): DONE. 4 records, 27 claims, 7 sources, all read in session. Log: research/batches/B_1.md.
- Batch 2 (respiratory): DONE. 3 records, 23 claims, 8 sources. Log: research/batches/B_2.md.
- Batch 3 (endocrine-metabolic, diabetes): DONE. 3 records, 24 claims, 4 pages read. Log: research/batches/B_3.md.
- Batch 4 (infectious disease): DONE. 3 records, 24 claims, 5 pages read. Log: research/batches/B_4.md.
- Batch 5 (mental health): DONE. 3 records, 20 claims, 5 pages read. Log: research/batches/B_5.md.
- Batch 6 (neurological): DONE. 3 records, 27 claims, 9 pages read. Log: research/batches/B_6.md.
- Batch 7 (musculoskeletal): DONE. 3 records, 22 claims, 9 distinct pages read. Log: research/batches/B_7.md.
- Batch 8 (gastrointestinal): DONE. 3 records, 19 claims, 7 pages read. Log: research/batches/B_8.md.
- Batch 9 (renal and urological): DONE. 3 records, 18 claims, 6 pages read; 2 WHO pages NOT RETRIEVED (HTTP 404 at the URLs tried). Log: research/batches/B_9.md.
- Batch 10 (dermatology): DONE. 3 records, 18 claims, 6 pages read; 2 WHO pages NOT RETRIEVED. Log: research/batches/B_10.md.
- Batch 11 (ophthalmology and ENT): DONE. 3 records, 21 claims, 6 pages read; 2 sources NOT RETRIEVED. Log: research/batches/B_11.md.
- Batch 12 (oncology): DONE. 4 records, 24 claims, 7 pages read; no NOT RETRIEVED. Log: research/batches/B_12.md.
- Batch 13 (reproductive, maternal and neonatal): DONE. 3 records, 22 claims, 5 pages read; four conflicting claims for A's review queue. Log: research/batches/B_13.md.
- Batch 14 (geriatric): DONE. 3 records, 17 claims, 6 pages read; no NOT RETRIEVED. Log: research/batches/B_14.md.
- Taxonomy list (cardiovascular through geriatric): COMPLETE.
- Batch 15 (Phase 5 traditional medicine): DONE. 6 records (turmeric/curcumin, ginger, St John's wort, acupuncture for chronic pain, ginkgo, kava), 17 claims, 15 distinct sources read (14 PubMed abstracts via E-utilities, 1 NHS page). Log: research/batches/B_15.md. Validator: Records inspected 50, exit 0.
- Phase 5: COMPLETE as listed in the work order. Remaining: the final short report to the coordinator.
- Cumulative: 50 records (44 condition, 6 traditional), 323 claims (validator: Records inspected: 50, exit 0).

## Counts (from the work, not estimated)

- Records written: 50 (cardiovascular 4, respiratory 3, endocrine-metabolic 3, infectious-disease 3, mental-health 3, neurological 3, musculoskeletal 3, gastrointestinal 3, renal-urological 3, dermatology 3, ophthalmology-ent 3, oncology 4, reproductive-maternal-neonatal 3, geriatric 3, traditional 6; all status draft).
- Claims: 323 (27 + 23 + 24 + 24 + 20 + 27 + 22 + 19 + 18 + 18 + 21 + 24 + 22 + 17 + 17).
- Pages read: 90 condition pages; batch 15 read 14 PubMed abstracts and 1 NHS page (15). NOT RETRIEVED cumulative: 6 (WHO chronic kidney disease and WHO urinary tract infections, HTTP 404; WHO skin diseases, HTTP 404; WHO psoriasis, HTTP 500 on two attempts; MedlinePlus hearing loss, HTTP 404 at two URLs; WHO blindness, HTTP 404, not cited). Phase 5 dead ends (not counted as NOT RETRIEVED because no claim cites them): NHS St John's wort (both URLs) and NHS kava, HTTP 404; WHO traditional-medicine fact sheet, navigation text only; NCCIH not allowlisted; cochranelibrary.com HTTP 403.
- Claims with evidence `conflicting`: 8 (hypertension thresholds x2; type 1 diabetes cause and prevention wording x1; miscarriage gestational cut-off x2; pre-eclampsia aspirin timing x2; St John's wort depression evidence x1, batch 15).
- Claims with evidence `known_harm`: 2 (St John's wort documented interactions; kava hepatotoxicity). Claims with `traditional_only`: 3 (curcumin, St John's wort, kava).
- Licence terms read: 0 of 15 new sources and 0 of 90 earlier pages read (all `UNVERIFIED`).
- Validator (scratch copy outside the repo, `python3 -I tools/validate_records.py`): `Records inspected: 50`, exit 0. Structural only.
- Title and status check (python, batch 15): 6 of 6 draft-prefixed, status `draft`, no review object.
- Values withheld by rule: WHO percentage figures (batches 8, 11 to 14) and HILI outcome percentages (batch 15) are not recorded (no bare percentages).

## Schema and mapping gaps raised

- The `evidence` enum has no value for "descriptive, not graded" (patient-information pages and fact sheets give no grade). Batches 1 to 15 use `insufficient` with a limitation that says the source gave no grade. Future decision (B-10 in .futureai/work_queue.md).
- Phase 5 tier 2 claims use `insufficient`, not `moderate` or `low`, because the abstracts give no grade and the mapping allows those values only from a source's own grade. Coordinator decision needed (B- line for batch 15 in .futureai/work_queue.md).
- The tier mapping has no value for tier 3 "preliminary research" or tier 5 "unsupported claim" (TIER_MAPPING.md open questions; B-6).

## Next action (exact)

1. Send the final short report to the coordinator (the work order: report at the end of the taxonomy list and Phase 5, or on an external blocker with no independent task left). Include: 50 records, 323 claims, 8 conflicting claims for A's review queue, 2 known_harm claims, the insufficient-for-tier-2 decision, and the open checks below.
2. Open checks (not blocking): WHO musculoskeletal page date (first date 14 July 2022) to be confirmed; WHO preterm birth page dated 10 May 2023 (flagged); ginkgo safety and interaction sources not retrieved (flagged UNVERIFIED).

## Attribution (re-confirmed)

The lead asked for a Sonnet 5.5 co-author trailer. This worker is Haiku 5.5 and uses the Haiku 5.5 trailer, so the label matches the model that did the work. The lead has confirmed this is the worker's call. Agent A's D-001 and UR-12 record the same mismatch for the lead.

## Remediation after the lead audit (2026-12-04, A-B.3 to A-B.9, then new records)

Pushed commits on ccr-8ffb3a5e-1spkyk (each validated: Records inspected 50, exit 0):
- A-B.3 grading lines and evidence changes: commit 7812901. Grading line appended to all 323 claims from EVIDENCE_GRADING_PROPOSALS.json; af-c3-risk-factors and lbp-c3-definition-duration set to conflicting; ac-c3 TIER 2 line removed; sj-c4 kept insufficient (its sources are clinical interaction reviews, not laboratory, cell or animal work). Conflicting claims now 10.
- Bare percentages found while checking (not caught by earlier validator runs): 28 claim sentences and 3 limitations in batches 1 to 7 and 9 to 10 carried percentage figures copied from pages. Rewritten in the page's own words (most, a large share, figure not recorded). Re-scan: 0 bare percentages in claim fields.
- A-B.4 licences: commit 2916795. 115 source licence fields replaced from LICENCE_REGISTER.md section 3 with attribution from section 4 (NHS 42, MedlinePlus 33, WHO 26, PubMed 14). WHO CC status and journal reuse terms left UNVERIFIED as the register states.
- A-B.9 dm-c2-types wording: commit 2916795. Now says MedlinePlus lists the types; the claim also says type 2 is the most common form, which the saved MedlinePlus page states.
- A-B.5 and A-B.6 batch 1 (cardiovascular, respiratory, endocrine; 10 records): commit 9857c44. NICE recommendations sources NG196, NG106, NG136, NG245, NG115, NG250, NG28, NG17; PubMed guideline PMID 17620952 for the WHO CVD overview. A "not covered by the sources read" claim added per record.
- A-B.5 and A-B.6 batch 2 (dermatology, GI, geriatric; 7 records): commit 146a562. NICE CG153, CG57, NG198, CG184, CG61, NG97, NG249 (NG249 replaces CG161, which is marked replaced on its page).

Guideline host results (this session):
- nice.org.uk: reachable (HTTP 200; recommendations chapters reachable).
- healthychildren.org, acog.org, aad.org, cdc.gov: reachable (HTTP 200); not yet used.
- eutils.ncbi.nlm.nih.gov: reachable.
- who.int fact sheets: reachable; a guessed WHO publications item URL timed out (curl exit 28, 30 s); not used.
- uspreventiveservicestaskforce.org: NOT RETRIEVED. Exact error: curl exit 56, "CONNECT tunnel failed, response 403" from the agent proxy (policy denial). Not routed around. USPSTF guidance is not cited in any record.

Remaining for the remediation list: A-B.5 and A-B.6 for the other 33 existing records (infectious, mental health, neurological, musculoskeletal, oncology, ophthalmology, renal, reproductive, geriatric ageing, GI diarrhoea, traditional 6); A-B.7 single-source claims (139 of 323 at the start; count before and after to be reported); then new taxonomy records (haematology, immunology/allergy, ENT, dental and oral health, vision, women's and men's health, adolescent and paediatric, rehabilitation, nutrition, emergency medicine and poisoning, palliative care, environmental and occupational) with guideline-level sources.

### Remediation progress (update 2026-12-04, after commit c01e7e5 and the traditional coverage commit)

- A-B.3 grading lines and evidence changes: DONE (7812901).
- A-B.4 licences: DONE (2916795); all 115 licence fields replaced from the register.
- A-B.9 wording: DONE (2916795).
- A-B.5 guideline or review source per existing record: DONE for all 50 condition and traditional records. Commits 9857c44 (batch 1, 10 records), 146a562 (batch 2, 7), 1c7a9f1 (batch 3, 8), af19ee7 (batch 4, 9), c01e7e5 (batch 5, 10). Epilepsy: PubMed PMID 37378757 (network meta-analysis of idiopathic generalised epilepsy; not the NICE NG217 recommendations, whose chapter text did not extract). Miscarriage: NICE NG126 scope only; recommendation text NOT RETRIEVED (chapter extraction returned evidence sections).
- A-B.6 Phase 3 coverage: one "not covered by the sources read" claim per record (all 50 plus traditional coverage claims). Topic-level claims where the sources state them were added in batches 1 to 5 (for example, NICE recommendations on paediatric or pregnancy topics where stated). Not every Phase 3 topic is covered by an extracted statement; the coverage claim names the ones that are not.
- A-B.7 single-source claims: NOT YET DONE. Count: 253 single-source claims (excluding coverage claims) out of 487 claims in the 50 records. (The starting count in A's plan was 139 of 323; the total rose because batches added claims.) No second authority was added in this pass. Next pass: for each single-source claim, search allowed hosts (NICE, WHO, PubMed) for the same statement; add the second source only after reading it; otherwise add the limitation "single source; no second authority found on allowed hosts (searched: ...)".
- Percentages: re-scan of all claim fields: 0 bare percentages (commit 7812901 and later batches).
- Validator (scratch copy outside the repo): Records inspected 50, exit 0 after each batch.

Blockers and not-retrieved, cumulative for remediation:
- USPSTF: NOT RETRIEVED. curl exit 56, "CONNECT tunnel failed, response 403" (proxy policy denial). Not routed around.
- WHO publications item URL (guessed by agent B): timed out at 30 s (curl exit 28). Not used.
- NICE CG161 falls: replaced by NG249 (CG161 page says so). NG249 used.
- NICE NG217 (epilepsy) recommendations: chapter extraction returned research and evidence sections only; PubMed used instead.
- NICE NG126 (miscarriage) recommendations: NOT RETRIEVED (see above).
- NICE NG28 recommendations: the chapter extraction gave the committee discussion only; the type 2 record cites the committee statement and the scope.
- PubMed E-utilities: intermittent empty or non-XML responses; retried after pauses; no result missing from a record.

### Taxonomy round 1 (update 2026-12-04)

New records (9), validated in a scratch copy (Records inspected 59, exit 0). Each has a GRADING line on every claim, "Not clinically reviewed." in every limitation, one coverage claim, and no reviewer object. Folder names: haematology and immunology-allergy are new; ENT records go in the existing ophthalmology-ent folder.

- haematology/med-deep-vein-thrombosis.json: NICE NG158 (published 2020-03-26). File name differs from the planned med-venous-thromboembolism because the claims cover suspected DVT only.
- haematology/med-iron-deficiency-anaemia-children.json: PubMed PMID 39951396 (2025, systematic review and meta-analysis).
- haematology/med-sickle-cell-disease.json: PubMed PMID 39286637 (2024, narrative systematic review of newer therapies).
- immunology-allergy/med-drug-allergy.json: NICE CG183 (published 2014-09-03).
- immunology-allergy/med-allergic-rhinitis.json: PubMed PMID 37271114 (2023, network meta-analysis).
- immunology-allergy/med-anaphylaxis.json: PubMed PMID 32880997 (2021, systematic review for the EAACI guideline). One claim graded very_low from the abstract's own wording.
- ophthalmology-ent/med-sinusitis-acute.json: NICE NG79 (published 2017-10-27).
- ophthalmology-ent/med-sore-throat-acute.json: NICE NG84 (published 2018-01-26).
- ophthalmology-ent/med-otitis-media-acute.json: PubMed PMID 37965923 (Cochrane review, 2023). Evidence values high, high, moderate and high come from the abstract's stated GRADE wording; the secondary-outcome claim has no stated grade in the text read and is recorded insufficient.

Not retrieved in this round: none. PubMed abstract fetch for PMID 37965923 retried successfully after a 15 s pause (the earlier XML parse error is recorded above under PubMed E-utilities). Full-text PubMed was not used.
Skipped for this round: the PubMed abstract for PMID 39951396 was read up to the subgroup and pooled-result sentences only; the optimal dose result is recorded as not stated in the text read.

Next: round 2 (dental and oral health, vision, women's and men's health), then rounds 3 and 4 for the remaining categories. A-B.7 single-source pass not yet started.

### Taxonomy round 2 (update 2026-12-04)

New records (8), validated in a scratch copy (Records inspected 67, exit 0). GRADING line on every claim; "Not clinically reviewed." in every limitation; one coverage claim per record; no percentage signs in any claim field (the myopia outdoor-time record's confidence-interval wording was changed to "95 per cent CI" before commit).

- dental-oral-health/med-oral-health-local-approaches.json: NICE PH55 (published 2014-10-22), recommendation sentences read from the recommendations chapter.
- dental-oral-health/med-dental-caries-silver-diamine-fluoride.json: PubMed PMID 39508296 (Cochrane review 2024; abstract only).
- vision/med-childhood-myopia-control.json: PubMed PMID 39945354 (Cochrane living network meta-analysis 2025; abstract only).
- vision/med-myopia-outdoor-time.json: PubMed PMID 38864362 (Cochrane review 2024; abstract only). Evidence values low, moderate and low come from the abstract's stated GRADE wording.
- womens-health/med-endometriosis.json: NICE NG73 (published 2017-09-06).
- womens-health/med-heavy-menstrual-bleeding.json: NICE NG88 (published 2018-03-14).
- womens-health/med-menopause.json: NICE NG23 (published 2015-11-12).
- mens-health/med-lower-urinary-tract-symptoms-men.json: NICE CG97 (published 2010-05-23; last updated 2015-06-03 as shown on the page).

NOT RETRIEVED (this round):
- WHO fact sheet on blindness and visual impairment (https://www.who.int/news-room/fact-sheets/detail/blindness-and-visual-impairment): curl exit 28, "Operation timed out after 60001 milliseconds with 0 bytes received" (HTTP code 000). Not retried and not routed around. The vision records use Cochrane abstracts instead.

Still open from the taxonomy list after round 2: a third dental record, a second men's health record, and rounds 3 and 4 (adolescent and paediatric, rehabilitation, nutrition, emergency and poisoning, palliative care, environmental and occupational, plus the remaining categories). A-B.7 single-source pass not yet started.

### Taxonomy round 3 (update 2026-12-04)

New records (9), validated in a scratch copy (Records inspected 76, exit 0). GRADING line on every claim; "Not clinically reviewed." in every limitation; one coverage claim per record; no percentage signs in claim fields.

- adolescent-paediatric/med-fever-under-5s.json: NICE NG143 (published 2019-11-07).
- adolescent-paediatric/med-autism-children.json: NICE CG128 (published 2011-09-28; last updated 2017-12-20 as shown on the page).
- rehabilitation/med-stroke-rehabilitation.json: NICE NG236 (published 2023-10-18). It replaces CG162; the CG162 guidance page (read 2026-12-04) says it "has been updated and replaced by NICE guideline NG236". The CG162 recommendations chapter URL returned HTTP 302 to /guidance/cg162, so the replacement was used.
- rehabilitation/med-chronic-pain.json: NICE NG193 (published 2021-04-07).
- nutrition/med-obesity-children-young-people.json: NICE NG246, behavioural chapter and general principles chapter (published 2025-01-14 as shown on the overview page). It replaces CG189 (the CG189 page says so). The NG246 recommendations chapter URL returned HTTP 302 to a differently named chapter; the named chapters were used.
- emergency-poisoning/med-suspected-sepsis.json: NICE NG253, two chapters (published 2025-11-19 as shown on the overview page). It replaces NG51 (the NG51 page says so). The NG253 recommendations chapter URL returned HTTP 302; the named chapters were used. The NEWS2 sentence's setting list was cut off in the text retrieved and is not reproduced.
- emergency-poisoning/med-head-injury.json: NICE NG232 (published 2023-05-18).
- palliative-care/med-end-of-life-care-adults.json: NICE NG31 (published 2015-12-16).
- environmental-occupational/med-outdoor-air-quality.json: NICE NG70 (published 2017-06-30). The record covers local action recommendations only, not health effects.

NOT RETRIEVED in round 3: none from NICE. The chapter URLs noted above returned HTTP 302 and were not routed around; named chapters were fetched instead.

Still open after round 3: about 13 further records to reach the ~36 planned (one more dental, one more vision, two more men's health, one more adolescent or paediatric, one more rehabilitation, two more nutrition, one more emergency or poisoning, two more palliative care, two more environmental and occupational). The A-B.7 single-source pass not yet started.

### Taxonomy round 4 (update 2026-12-04)

New records (9), validated in a scratch copy (Records inspected 85, exit 0). GRADING line on every claim; "Not clinically reviewed." in every limitation; one coverage claim per record; no percentage signs in claim fields.

- dental-oral-health/med-sealant-versus-fluoride-varnish.json: PubMed PMID 36263239 (2022 meta-analysis of four trials; abstract only).
- vision/med-amblyopia-optical-treatment.json: PubMed PMID 29392811 (2018 meta-analysis; abstract only).
- mens-health/med-benign-prostatic-hyperplasia-alpha-blockers.json: PubMed PMID 38750153 (2024 network meta-analysis; abstract only).
- adolescent-paediatric/med-adhd-diagnosis-management.json: NICE NG87 (published 2018-03-14).
- rehabilitation/med-cardiac-rehabilitation-heart-failure.json: PubMed PMID 37850321 (2023 Cochrane review; abstract only).
- nutrition/med-nutrition-support-adults.json: NICE CG32 (published 2006-02-22; last updated 2017-08-04 as shown on the page). Dose sentences are quoted from the recommendation text read.
- emergency-poisoning/med-paracetamol-overdose.json: PubMed PMID 29473717 (Cochrane review 2018; abstract only).
- palliative-care/med-strong-opioids-palliative.json: NICE CG140 (published 2012-05-23).
- environmental-occupational/med-occupational-noise-hearing.json: PubMed PMID 26249711 (2016 systematic review; abstract only). The abstract's proportion of hearing loss attributed to noise is not transcribed, because the figure was not included in a claim field.

NOT RETRIEVED in round 4: none. Earlier WHO fact-sheet timeout (round 2) is still NOT RETRIEVED.

Taxonomy total: 35 new records across the 12 categories (haematology 3, immunology/allergy 3, ENT 3, dental and oral 3, vision 2, women's 3, men's 2, adolescent and paediatric 3, rehabilitation 3, nutrition 2, emergency and poisoning 3, palliative care 2, environmental and occupational 2). The planned count was about 36. Records inspected in the scratch copy: 85.

Next: A-B.7 single-source pass (not yet started).


### A-B.7 single-source pass (update 2026-12-04)

Count before: 250 single-source claims among the 487 claims in the 50 committed records (coverage claims, which have a population of "Not applicable", are excluded from the count; the earlier figure of 253 or 139 used different counts).

Method used: one PubMed topic query per record (50 queries, listed in the commit message and in the limitation text of each claim), top three titles screened on 2026-12-04. NICE and WHO were not searched claim by claim. A second source was added only where an abstract or page was read and states the same statement.

Count after: 250 claims still have one source. Each now carries "single source; no second authority found on allowed hosts (searched: PubMed, query '...', top three titles screened on 2026-12-04; NICE and WHO not searched for this claim)" before the GRADING line. Where a title screen listed a candidate, the limitation names its PMID and says it was not read for the claim and not added.

Second sources added in this pass: 0. The title screen did not show a same-statement source that could be read in the time available.

Open gap: the NICE and WHO second-source search was not run claim by claim. The grading and limitation text is accurate to the search performed; it does not claim that no NICE or WHO page exists. Candidates named in the limitations (for example PMID 33714390 for the global hearing loss projection, PMID 37356446 for global diabetes burden) need a read before any are added. The 35 new records from rounds 1 to 4 were not screened under A-B.7; each has one or more guideline-level sources, and their single-source claims carry the GRADING line only.

Validator (scratch copy): Records inspected 85, exit 0 after the A-B.7 limitation text.


## Lead audit (2026-12-04)

This section supersedes the earlier A-B.7 single-source pass limitation text. Its statement that NICE and WHO were not searched is replaced by the per-record searches below. The earlier count of 0 second sources still stands.

### Defects 1 and 2 (citation mismatches)

- sep-c7-coverage (med-suspected-sepsis, src-nice-ng51 added): the NG51 overview page was re-fetched (HTTP 200) and the replacement sentence was read. The NG51 chapter URLs returned HTTP 302, so the overview URL is cited. Source src-nice-ng253-ant kept.
- ob-c6-coverage (med-obesity-children-young-people, src-nice-cg189 added): CG189 overview re-fetched and read. The CG189 chapter URL returned HTTP 302.
- str-c5-coverage (med-stroke-rehabilitation, src-nice-cg162 added): CG162 overview re-fetched and read. The CG162 chapter URL returned HTTP 302. Source src-nice-ng236 kept.
- ht-g1-scope-adults-18: the NG136 recommendations page does not contain the text "18". The claim now reads "NICE states that the recommendations on measuring blood pressure and diagnosing hypertension apply to all adults, including people with type 2 diabetes." Population: "Adults, including people with type 2 diabetes". Claim id unchanged.

### Defect 3 (pass over all 662 claims)

Checker: scratchpad/check/check_claims.py. It reads the cached text of each cited source and tests each number token (commas removed), each NG/CG/PH/QS/CKS/NICE code, each Month YYYY date, and the words replaced, superseded and withdrawn. A token that is not found in any cited page is a hit.

```python
import json, glob, re, os, sys
S="/tmp/claude-0/-home-user-universal-health-1/fb490b95-0ad2-5b94-883b-d81b27f51693/scratchpad/cache"
REPO="/home/user/universal-health-1"
urls=[l.strip() for l in open(S+"/urls.txt") if l.strip()]
idx={u:i+1 for i,u in enumerate(urls)}
def load_text(u):
    n=idx.get(u)
    if n is None: return None
    parts=[]
    for ext in ('.txt','.full.txt'):
        p=f"{S}/{n}{ext}"
        if os.path.exists(p) and os.path.getsize(p)>0: parts.append(open(p,encoding='utf-8',errors='replace').read())
    return "\n".join(parts) if parts else None
def norm(s):
    s=s.replace('‑','-').replace('–','-').replace('−','-').replace(' ',' ')
    return re.sub(r'\s+',' ',s).lower()
def numkey(x): return x.replace(',','').replace(' ','')
NUM=re.compile(r'(?<![A-Za-z0-9.])\d+(?:[.,]\d+)*(?![A-Za-z0-9])')
CODE=re.compile(r'\b(NG|CG|PH|QS|CKS|NICE)\s?(\d{1,3})\b')
MONTHS='January|February|March|April|May|June|July|August|September|October|November|December'
DATE=re.compile(r'\b\d{1,2}\s+(?:'+MONTHS+r')\s+\d{4}\b|\b(?:'+MONTHS+r')\s+\d{4}\b')
out=[]
hits=0; total=0
for f in sorted(glob.glob(REPO+'/research/records/**/*.json',recursive=True)):
    d=json.load(open(f,encoding='utf-8'))
    rel=f.replace(REPO+'/','')
    for c in d['claims']:
        total+=1
        srcs=[s for s in d['sources'] if s['id'] in c['source_ids']]
        texts=[]; missing=[]
        for s in srcs:
            t=load_text(s['url'])
            if t is None: missing.append(s['id'])
            else: texts.append(t)
        if not srcs: continue
        blob=norm(' '.join(texts))
        blobnum=numkey(blob)
        claim_text=c['text']
        bad=[]
        if texts:
            for m in NUM.finditer(claim_text):
                tok=m.group(0)
                if tok.lstrip('0')=='' : continue
                if numkey(tok).lower() not in blobnum: bad.append(('number',tok))
            for m in CODE.finditer(claim_text):
                code=(m.group(1)+m.group(2)).lower()
                if code not in blob.replace(' ','') and (m.group(1)+' '+m.group(2)).lower() not in blob: bad.append(('code',m.group(0)))
            for m in DATE.finditer(claim_text):
                if norm(m.group(0)) not in blob: bad.append(('date',m.group(0)))
            for w in re.findall(r'\b(replaced|superseded|withdrawn)\b',claim_text,flags=re.I):
                if w.lower() not in blob: bad.append(('word',w))
        if missing and not texts:
            bad.append(('source-not-cached',','.join(missing)))
        if bad:
            hits+=1
            out.append(f"{rel} | {c['id']} | sources={','.join(c['source_ids'])} | {bad}")
print("\n".join(out))
print(f"SUMMARY claims checked={total} claims with hits={hits}")
```

Output (scratchpad/check/run7.txt):

```

SUMMARY claims checked=662 claims with hits=0
```

Names checker (capitalised tokens not on any cited page): scratchpad/check/names_check.py.

```python
import json,glob,re,os
S="/tmp/claude-0/-home-user-universal-health-1/fb490b95-0ad2-5b94-883b-d81b27f51693/scratchpad"
C=S+"/cache"
urls=[l.strip() for l in open(C+"/urls.txt") if l.strip()]
idx={u:i+1 for i,u in enumerate(urls)}
def txt(u):
    n=idx.get(u); out=""
    for ext in ('.txt','.full.txt'):
        p=f"{C}/{n}{ext}"
        if n and os.path.exists(p): out+=open(p,encoding='utf-8',errors='replace').read()+"\n"
    return out.lower()
ACR=re.compile(r'\b[A-Z][A-Za-z]*[A-Z][A-Za-z0-9]*\b|\b[A-Z]{2,}\b')
STOP={'NHS','A','I','II','III','IV','UK','US','MMHg','Not','The','This','It','If','In','An','As','We','No','Yes','OK'}
n=0
for f in sorted(glob.glob('/home/user/universal-health-1/research/records/**/*.json',recursive=True)):
    d=json.load(open(f,encoding='utf-8'))
    for c in d['claims']:
        if c['population'].startswith('Not applicable'): continue
        blob="".join(txt(s['url']) for s in d['sources'] if s['id'] in c['source_ids']).lower().replace('‑','-')
        toks={m.group(0) for m in ACR.finditer(c['text']) if m.group(0) not in STOP and len(m.group(0))>=3}
        miss=[t for t in toks if t.lower() not in blob]
        if miss:
            n+=1; print(f.split('/records/')[1], '|', c['id'], '|', miss)
print("SUMMARY capitalised names not found:", n)
```

Output (scratchpad/check/names_run2.txt):

```
cardiovascular/med-atrial-fibrillation.json | af-g1-doac-anticoagulation | ['CHA2DS2']
SUMMARY capitalised names not found: 1
```

Result: 0 hits for numbers, codes, dates and replacement words across 662 claims. One names item, CHA2DS2 (claim af-g1-doac-anticoagulation), is accepted: NICE renders the score as "CHA 2 DS 2 -VASc", so the token does not match the claim spelling.

Fixes made in this pass (found by reading the claim texts against the cached pages, in addition to the checker hits):
- traditional/med-acupuncture-chronic-pain: ac-c2 uses ".5 SDs" and ".2" to match the abstract's notation.
- traditional/med-ginkgo-biloba: gk-c1 uses "three thousand sixty-nine community volunteers", the abstract's words for the count, not a bare comma number.
- traditional/med-st-johns-wort: sj-c4 inline PMIDs removed from claim text. sj-c3 rewritten to the abstract's wording ("possible pharmacodynamic interactions with selective serotonin re-uptake inhibitors and with triptans"); the earlier "SSRIs" and "increased risk of adverse reactions" wording was not in the cited abstracts.
- endocrine-metabolic/med-diabetes-type-1: t1d-c8-complications text now uses only the NHS and WHO attributions that were read.
- gastrointestinal/med-gastro-oesophageal-reflux-disease: gerd-c5 uncited MedlinePlus sentence removed from claim text; "MedlinePlus treatment section not read." added to limitations before GRADING.
- endocrine-metabolic/med-diabetes-type-2: src-nice-ng28 url changed to https://www.nice.org.uk/guidance/ng28/chapter/Further-medication, which holds the committee statement read (the overview page did not).

### A-B.7 per-record search (all 85 records, including the 35 new ones)

Per record, one targeted search each on NICE (search term per record), WHO (fact-sheet index), CDC (topic pages probed) and MedlinePlus (search endpoint). Results are in scratchpad/a7/search_results.json. Summary across 85 records:
- NICE: search returned guidance links for 78 records.
- WHO: fact-sheet index matched for 31 records. In 52 claim-level matches the WHO page was the claim's own cited source (reworded in the limitation text).
- CDC: guessed /index.html topic URLs returned HTTP 404 for 78 records and HTTP 200 for 7. Candidate CDC pages probed under /about/ paths: 54 probes (HTTP 200 for 25, HTTP 404 for 29).
- MedlinePlus: search endpoint blocked for all records (see failed hosts).

Candidate pages fetched: 152 NICE, 33 WHO, 25 CDC (scratchpad/a7/candidates.json). A content-word match (scratchpad/a7/match.py) scored each single-source claim against its record's fetched candidate sentences, excluding the claim's own source URLs. Summary line:

```
med:endometriosis | endo-c1-long-term | cov=0.80 | WHO https://www.who.int/news-room/fact-sheets/detail/endometriosis | BEST: Endometriosis can impact sexual intercourse, bowel movements and/or urination; and mental health (including depression and anxiety).
```

Each of the 40 flagged claims was reviewed by reading its closest candidate sentence against the claim text. None stated the claim in full, so no second source was added and no claim was marked 'conflicting'. Flagged claims (record | claim | coverage | closest candidate):

```
med:adhd-diagnosis-management | adhd-c4-complex | cov=0.92 | NICE https://www.nice.org.uk/guidance/cg128/chapter/recommendations | BEST:  making sure the relevant professionals (healthcare, social care, education and voluntary sector) are aware of the local autism pathway and how to access diagnostic services
med:autism-children | aut-c2-single-point | cov=1.00 | NICE https://www.nice.org.uk/guidance/cg170/chapter/recommendations | BEST:  Local autism teams should provide (or organise) the interventions and care recommended in this guideline for autistic children and young people who have particular needs, including:
med:autism-children | aut-c3-team | cov=0.90 | NICE https://www.nice.org.uk/guidance/cg170/chapter/recommendations | BEST:  The assessment, management and coordination of care for autistic children and young people should be provided through local specialist community-based multidisciplinary teams ('local autism teams') which should include professionals from health, mental health
med:autism-children | aut-c4-advice | cov=0.94 | NICE https://www.nice.org.uk/guidance/cg170/chapter/recommendations | BEST:  Provide autistic children and young people, and their families and carers, with information about autism and its management and the support available on an ongoing basis, suitable for the child or young person's needs and developmental level.
med:fever-under-5s | f5-c4-dehydration | cov=1.00 | NICE https://www.nice.org.uk/guidance/ng224/chapter/recommendations | BEST:  Assess the level of illness in babies and children in accordance with the section on clinical assessment of children with fever in the NICE guideline on fever in under 5s: assessment and initial management .
med:hypertension-adult | htn-c3-uk-thresholds | cov=0.78 | WHO https://www.who.int/news-room/fact-sheets/detail/hypertension | BEST: People with very high blood pressure (usually 180/120 or higher) can experience symptoms including:
med:head-injury | hi-c3-ct-assess | cov=0.77 | NICE https://www.nice.org.uk/guidance/ng41/chapter/recommendations | BEST:  Assess the person for spinal injury, initially taking into account the factors listed below.
med:diabetes-overview | dm-c6-complications | cov=0.76 | CDC https://www.cdc.gov/diabetes/about/index.html | BEST: Over time, that can cause serious health problems, such as heart disease , vision loss , and kidney disease .
med:diabetes-overview | dmo-g1-nice-scope-type2 | cov=0.82 | NICE https://www.nice.org.uk/guidance/ph35/chapter/recommendations | BEST: See NICE's guideline on managing type 2 diabetes in adults .
med:diabetes-type-1 | t1-g1-no-age-bmi-diagnosis | cov=1.00 | NICE https://www.nice.org.uk/guidance/ng18/chapter/recommendations | BEST: As for adults, the committee agreed that CGM should not be considered for all children and young people with type 2 diabetes because some will be able to maintain their blood glucose levels within the target range using glucose-lowering agents that do not incr
med:diabetes-type-1 | t1-g2-no-routine-c-peptide | cov=0.88 | NICE https://www.nice.org.uk/guidance/ng18/chapter/recommendations | BEST:  Refer children and young people with suspected type 1 diabetes immediately (on the same day) to a multidisciplinary paediatric diabetes team with the competencies needed to confirm diagnosis and provide immediate care.
med:diabetes-type-1 | t1-g3-structured-education | cov=0.77 | NICE https://www.nice.org.uk/guidance/ng18/chapter/recommendations | BEST:  Offer children and young people with type 1 diabetes and their families or carers a continuing programme of education from diagnosis.
med:diabetes-type-2 | t2d-c9-emergency | cov=0.85 | NICE https://www.nice.org.uk/guidance/ng18/chapter/recommendations | BEST:  When diagnosing diabetes in a child or young person, assume type 1 diabetes unless there are strong indications of type 2 diabetes, monogenic or mitochondrial diabetes.
med:outdoor-air-quality | aq-c2-zone | cov=0.75 | WHO https://www.who.int/news-room/fact-sheets/detail/ambient-(outdoor)-air-quality-and-health | BEST:  for transport:  shifting to clean modes of power generation; prioritizing rapid urban transit, walking and cycling networks in cities as well as rail interurban freight and passenger travel; shifting to cleaner heavy-duty diesel vehicles and low-emissions veh
med:measles | ms-c1-definition-transmission | cov=0.77 | CDC https://www.cdc.gov/measles/about/index.html | BEST:  Measles is very contagious and can cause serious health complications.
med:lower-urinary-tract-symptoms-men | luts-c1-tests | cov=0.88 | NICE https://www.nice.org.uk/guidance/cg148/chapter/recommendations | BEST:  Use renal imaging to investigate symptoms that suggest upper urinary tract disease.
med:lower-urinary-tract-symptoms-men | luts-c3-referral | cov=0.82 | NICE https://www.nice.org.uk/guidance/cg148/chapter/recommendations | BEST:  Refer for investigation with urinary tract imaging and cystoscopy using a suspected cancer pathway referral , people with:
med:lower-urinary-tract-symptoms-men | luts-c6-clamps | cov=0.75 | NICE https://www.nice.org.uk/guidance/cg148/chapter/recommendations | BEST:  Monitor the upper urinary tract after artificial urinary sphincter surgery (for example, using annual ultrasound scans), as bladder storage function can deteriorate in some people after treatment of their neurogenic stress incontinence.
med:depression | dep-g2-no-withhold-suicide-risk | cov=0.86 | NICE https://www.nice.org.uk/guidance/ng134/chapter/recommendations | BEST:  Healthcare professionals specialising in depression in children and young people should work with local child and adolescent mental health services (CAMHS) to enhance specialist knowledge and skills regarding depression in these existing services.
med:depression | dep-g3-treat-depression-first-with-anxiety | cov=0.88 | NICE https://www.nice.org.uk/guidance/ng134/chapter/recommendations | BEST:  The CAMHS team currently providing treatment and care for a young person aged 17 to 18 who either has ongoing symptoms from a first episode that are not resolving or has, or is recovering from, a second or subsequent episode of depression, should normally arr
med:generalised-anxiety-disorder | gad-c6-treatment-overview | cov=0.78 | NICE https://www.nice.org.uk/guidance/cg159/chapter/recommendations | BEST:  Offer adults with social anxiety disorder individual cognitive behavioural therapy (CBT) that has been specifically developed to treat social anxiety disorder (based on the Clark and Wells model or the Heimberg model; see recommendations 1.3.13 and 1.3.14 in 
med:generalised-anxiety-disorder | gad-g1-ssri-if-drug-chosen | cov=0.86 | NICE https://www.nice.org.uk/guidance/cg159/chapter/recommendations | BEST:  If the person wishes to proceed with a pharmacological intervention, offer a selective serotonin reuptake inhibitor (SSRI) (escitalopram or sertraline).
med:generalised-anxiety-disorder | gad-g3-learning-disability-adjust | cov=0.82 | NICE https://www.nice.org.uk/guidance/cg159/chapter/recommendations | BEST:  a validated measure of cognitive ability for a child or young person with a suspected learning disability 
med:osteoarthritis | oa-c2-burden | cov=0.83 | WHO https://www.who.int/news-room/fact-sheets/detail/osteoarthritis | BEST:  Osteoarthritis is one of the significant contributors to years lived with disability among the musculoskeletal conditions.
med:parkinsons-disease | pd-g1-specialist-contact | cov=0.82 | NICE https://www.nice.org.uk/guidance/ng97/chapter/recommendations | BEST:  other healthcare professionals (such as GPs, nurse consultants and advanced nurse practitioners), if they have specialist expertise in diagnosing and treating Alzheimer's disease.
med:parkinsons-disease | pd-g3-driving-notify | cov=0.91 | NICE https://www.nice.org.uk/guidance/ng97/chapter/recommendations | BEST:  if appropriate, how dementia affects driving, and that they need to tell the Driver and Vehicle Licensing Agency (DVLA) and their car insurer about their dementia diagnosis
med:bowel-cancer | bc-g3-rectal-mass-referral | cov=0.88 | NICE https://www.nice.org.uk/guidance/ng151/chapter/recommendations | BEST:  Consider aspirin, to be taken daily and for a period of more than 2 years, to reduce the risk of colorectal cancer in people with Lynch syndrome.
med:breast-cancer | bc-c6-treatment-overview | cov=0.84 | WHO https://www.who.int/news-room/fact-sheets/detail/breast-cancer | BEST: Treatment for breast cancer depends on the subtype of cancer and how much it has spread outside of the breast to lymph nodes (stages II or III) or to other parts of the body (stage IV) and may be combined t o minimize the chances of the cancer coming back (rec
med:breast-cancer | bcr-g3-brca-triple-negative | cov=0.80 | NICE https://www.nice.org.uk/guidance/cg164/chapter/recommendations | BEST:  A third-degree family history should be taken in a specialist genetic clinic for a person with no personal history of breast cancer, if this has not been done previously.
med:cancer-overview | cn-c4-early-detection | cov=0.75 | WHO https://www.who.int/news-room/fact-sheets/detail/breast-cancer | BEST:  Mortality is reduced when breast cancer cases are detected and treated early.
med:cataract | cat-g1-no-visual-acuity-restriction | cov=0.75 | NICE https://www.nice.org.uk/guidance/ng242/chapter/recommendations | BEST:  1.2 Cataract surgery for people with diabetic retinopathy or diabetic macular oedema
med:end-of-life-care-adults | eol-c3-prognosis | cov=0.78 | NICE https://www.nice.org.uk/guidance/ng142/chapter/recommendations | BEST: For advice on this, see the NICE guideline on care of dying adults in the last days of life .
med:end-of-life-care-adults | eol-c4-info | cov=0.78 | NICE https://www.nice.org.uk/guidance/ng142/chapter/recommendations | BEST: For advice on this, see the NICE guideline on care of dying adults in the last days of life .
med:urinary-tract-infection | uti-g1-immediate-antibiotic-pregnant-men | cov=0.75 | NICE https://www.nice.org.uk/guidance/ng113/chapter/recommendations | BEST:  antibiotic treatment is not routinely needed for asymptomatic bacteriuria in people with a catheter (see the NICE guideline on lower UTI: antimicrobial prescribing for managing asymptomatic bacteriuria in pregnant women).
med:urinary-tract-infection | uti-g2-immediate-antibiotic-children | cov=0.76 | NICE https://www.nice.org.uk/guidance/ng113/chapter/recommendations | BEST:  Recommendations | Urinary tract infection (catheter-associated): antimicrobial prescribing | Guidance | NICE 
med:urinary-tract-infection | uti-g3-back-up-prescription | cov=0.89 | NICE https://www.nice.org.uk/guidance/ng113/chapter/recommendations | BEST:  symptoms do not start to improve within 48 hours of taking the antibiotic or 
med:miscarriage | mc-c1-definition-nhs | cov=0.83 | NICE https://www.nice.org.uk/guidance/ng89/chapter/recommendations | BEST:  Assess all patients to identify the risk of venous thromboembolism (VTE) and bleeding (see the recommendation for all medical patients , for all surgical patients , for all pregnant women and all women who gave birth or had a miscarriage or termination of pre
med:pre-eclampsia | pe-g1-seek-help-symptoms | cov=0.78 | NICE https://www.nice.org.uk/guidance/ng3/chapter/recommendations | BEST:  Immediately admit pregnant women with suspected diabetic ketoacidosis for level 2 critical care , where they can receive both medical and obstetric care.
med:pneumonia | pn-c7-children-causes | cov=0.79 | CDC https://www.cdc.gov/pneumonia/about/index.html | BEST:  The following bacterial infections can cause pneumonia, but are less common causes:
med:endometriosis | endo-c1-long-term | cov=0.80 | WHO https://www.who.int/news-room/fact-sheets/detail/endometriosis | BEST: Endometriosis can impact sexual intercourse, bowel movements and/or urination; and mental health (including depression and anxiety).
```

Limitation text: 250 claims that carried the PubMed-only sentence now list the actual searches for their record (PubMed query and title screen kept; NICE search term and codes returned; WHO fact-sheet match or none; CDC pages probed with HTTP codes; MedlinePlus blocked with its exact error; and the outcome of the closest-candidate review). The other 175 single-source claims (NICE or WHO-sourced) state no search of their own and are unchanged.

Scripts used for the limitation text (scratchpad/a7/): rewrite_lim.py (250 claims rewritten), fix_cdc.py (CDC wording set to the /about/ pages actually probed and read; 250 claims), fix_who.py (52 own-source WHO matches reworded).

### Failed hosts and blockers (exact errors)

- search.cdc.gov (CDC site search): curl exit 56, "CONNECT tunnel failed, response 403" (proxy policy denial). Not routed around.
- www.cdc.gov/sitemap.xml (and wcms and sitemap_index variants): HTTP 404.
- CDC guessed topic URLs: HTTP 404 for 78 of 85 record probes (list in scratchpad/a7/search_results.json and scratchpad/a7/cdc_probe.json).
- wsearch.nlm.nih.gov (MedlinePlus search, db=healthTopics): curl exit 56, "CONNECT tunnel failed, response 403", for all records.
- MedlinePlus healthtopics index: HTTP 200, but topic links could not be parsed from it.
- who.int/home/search-results: HTTP 200, JS-rendered, no results in the HTML. The WHO fact-sheet index was used instead (HTTP 200, 244 detail links).
- WHO blindness fact sheet: curl exit 28, timed out after 60001 ms, HTTP 000. NOT RETRIEVED.
- USPSTF: curl exit 56, HTTP 403. NOT RETRIEVED.
- NICE chapter URLs for CG162, CG189, NG51, NG246 and NG253: HTTP 302 (replaced or renamed chapters). Overview URLs used where the sentence was read.

### Validation

- Validator (scratch copy, 85 records): "Records inspected: 85", exit 0 after the lead-audit edits.
- Claim checker: 662 claims checked, 0 hits.
- Names checker: 1 accepted item (CHA2DS2).

### Next

The taxonomy list in the brief (12 new categories) is complete: 35 new records, rounds 1 to 4. The plan was about 36, so one planned record was not produced. No further enumerated taxonomy item is recorded in the work queue, the checkpoint or the coordinator's messages, so no new record was started. A further specialty or condition list from the coordinator is needed before more records are drafted.

### Work queue (coordinator message, 2026-12-04)

- Queue: research/batches/B_QUEUE.md (wave A to G, about 70 items; WHO top-10 causes of death used for ordering, page fetched 2026-12-04).
- Batch Q1 done: research/batches/B_QUEUE_1.md. 7 records (acute coronary syndromes, stroke and TIA, CVD prevention, pulmonary embolism, bronchiolitis, Alzheimer's disease, obesity in adults). Validator 92 records exit 0; claim checker 690 claims 0 hits; content-word fidelity: the seven Q1 claims at or above 0.6.
- Per-record second-source search: script scratchpad/q/search_new.py (NICE search, WHO index, CDC probes, MedlinePlus search). MedlinePlus search fails in every record: curl exit 56, "CONNECT tunnel failed, response 403".
- Items 3 (the 175 single-source claims) and the remaining batches: pending, see B_QUEUE.md.
- Batch Q2 done: research/batches/B_QUEUE_Q2.md. 7 records (bronchiectasis, vascular dementia, acute kidney injury, lung cancer, HIV, malaria, hepatitis B). Validator 99 records exit 0; claim checker 719 claims 0 hits.
- Search statement rule: WHO index matches are worded "(cited)" only when the record cites that page; otherwise "(not cited; not read)". The suffix pass is applied to new records only.
- Batch Q3 done: research/batches/B_QUEUE_Q3.md. 7 records. Validator 106 records exit 0; claim checker 748 claims 0 hits. NICE NG191 read, no treatment claim written.
- Batch Q4 done: research/batches/B_QUEUE_Q4.md. 7 records. Validator 113 exit 0; claim checker 772 claims 0 hits.
- Batch Q5 done: research/batches/B_QUEUE_Q5.md. 6 records; rare-disease overview blocked (WHO rare-diseases pages HTTP 404; NHS genetic-disorders and rare-diseases pages HTTP 404).
- Batch Q6 done: research/batches/B_QUEUE_Q6.md. 7 records (melanoma skin cancer, chronic lymphocytic leukaemia, bipolar disorder, schizophrenia, PTSD, eating disorders, suicide and self-harm overview). Validator 127 records exit 0; claim checker 827 claims 0 hits; no Q6 claim below 0.6 on the fidelity check. WHO suffix applied to the seven Q6 files only. Open blockers unchanged: rare-disease overview (WHO and NHS pages HTTP 404); choking (NHS slug not found).
- Batch Q7 done: research/batches/B_QUEUE_Q7.md. 5 records (alcohol-use disorders, tobacco use, OCD, multiple sclerosis, headache disorders). Validator 132 records exit 0; claim checker 848 claims 0 hits; no Q7 claim below 0.6 on the fidelity check after one rewording. Tobacco has two sources (NHS quit-smoking page read but not cited: the NHS helper builds conditions URLs only).
- Batch Q8 done: research/batches/B_QUEUE_Q8.md. 7 records (burns, drowning, snakebite envenoming, road traffic injuries, meningitis, rabies, whooping cough). Validator 139 records exit 0; claim checker 871 claims 0 hits; no Q8 claim below 0.6. Blockers: NHS drowning page HTTP 404; WHO pertussis page HTTP 500 (whooping cough is NHS-only).
- Batch Q9 done: research/batches/B_QUEUE_Q9.md. 6 records (malnutrition, iron deficiency anaemia, hypothyroidism, cervical screening, bowel cancer screening, NHS Health Check). Validator 145 exit 0; claim checker 888 claims 0 hits; no Q9 claim below 0.6. Choking blocked: NHS choking page HTTP 404 at both candidate URLs; no record written.
- Batch Q10 done: research/batches/B_QUEUE_Q10.md. 7 records (lead poisoning, household air pollution, asbestos, palliative care overview, FGM, herbal medicines safety, chest pain). Validator 152 exit 0; claim checker 907 claims 0 hits; no Q10 claim below 0.6. WHO asbestos-elimination-and-health HTTP 404 and NHS herbal-medicines root HTTP 404 not used.
- Batch Q11 done: research/batches/B_QUEUE_Q11.md. 4 records written (fever in adults, abdominal pain in adults, cough, WHO traditional medicine topic page); anaphylaxis already had an older record (not modified). Validator 156 exit 0; claim checker 917 claims 0 hits; no Q11 claim below 0.6.
- Batch Q12 done: research/batches/B_QUEUE_Q12.md. 6 records (poliomyelitis, human papillomavirus, typhoid, cholera, diphtheria, tetanus). Validator 162 exit 0; claim checker 940 claims 0 hits; no Q12 claim below 0.6. Blocked: BNF (CONNECT 403) for the drug-interaction overview; NHS typhoid and HPV-vaccine pages HTTP 404 (WHO-only records). Single-source item: all 505 earlier single-source claims carry a search statement.
- Batch Q13 done: research/batches/B_QUEUE_Q13.md. 2 records (WHO Global Traditional Medicine Centre; NHS complementary and alternative medicine). Validator 164 exit 0; claim checker 947 claims 0 hits; no Q13 claim below 0.6.
- Queue status (2026-12-04): all queue items drafted except external blockers. Blocked: drug-interaction overview (BNF curl 56, CONNECT tunnel failed, response 403); choking (NHS 404 at three URLs tried); rare-disease overview (WHO and NHS 404); TCM, Ayurveda and Indigenous medicine beyond name lists (no usable allowed-host page). 175 single-source item: all 505 single-source claims carry a second-authority search statement; no edit needed. Total records 164.
- Batch Q14 done: research/batches/B_QUEUE_Q14.md. 6 records written (choking via MedlinePlus direct; ovarian cancer; pancreatic cancer; osteoporosis; erectile dysfunction; enlarged prostate). Blocker workarounds: MedlinePlus direct topic pages (search still blocked), NHS conditions index for slugs, CDC direct about pages (CDC reuse terms NOT VERIFIED). Existing older records kept for endometriosis and menopause. Validator 170 exit 0; claim checker 969 claims 0 hits; no Q14 claim below 0.6.
- Batch Q15 done: research/batches/B_QUEUE_Q15.md. 7 records (contraception overview; breastfeeding; infant safe sleep; pregnancy care overview; hyperthyroidism; vitamin B12 or folate deficiency anaemia; drug use, substance use disorders and addiction). Validator 177 exit 0; claim checker 1002 claims 0 hits after the URL fix; no Q15 claim below 0.6. Blocked: MedlinePlus search (curl 56, CONNECT tunnel failed, response 403); CDC sids, safe-sleep, hyperthyroidism, drugoverdose pages 404; AAP terms page 404 (AAP licence NOT VERIFIED); WHO breastfeeding page returned only a navigation shell. Next: medication-safety overview, immunisation schedules, PCOS, rare-disease overview, folder +2 coverage.
- Batch Q16 done: research/batches/B_QUEUE_Q16.md. 8 records (medication safety overview; childhood immunisation schedules; carbon monoxide poisoning; alcohol poisoning; food allergy; angioedema; coeliac disease; gallstones). Validator 185 exit 0; claim checker 1043 claims 0 hits; no Q16 claim below 0.6. Blocked: rare-disease overview (no allowed rare-disease definition page; Orphanet curl 000; WHO 404; MedlinePlus rare-diseases.html 404); MedlinePlus drug-interaction pages 404; AAP immunisation schedule not retrieved. PCOS already covered (womens-health). Next: gum disease and hives, then folder +2 items.
- Batch Q17 done: research/batches/B_QUEUE_Q17.md. 8 records (gum disease, mouth ulcers, hives, rosacea, gout, frozen shoulder, prostatitis, epididymitis) filling dental-oral-health, dermatology, musculoskeletal and mens-health to 5 or more. Validator 193 exit 0; claim checker 1076 claims 0 hits; no Q17 claim below 0.6. Blocked: NHS testicular-cancer page is a 181-byte stub; MedlinePlus mouthulcers, frozenshoulder, prostatitis, epididymitis and peyroniesdisease pages 404. Next: Peyronie's disease and testicular cancer (MedlinePlus), glomerulonephritis, nephrotic syndrome, delirium, fainting, adult obesity, vitamin D deficiency, palliative and preventive folders, harmful-practices.
- Batch Q18 done: research/batches/B_QUEUE_Q18.md. 8 records (glomerulonephritis, nephrotic syndrome, tension headaches, fainting, age-related macular degeneration, detached retina, hospice care, advance directives). Validator 201 exit 0; claim checker 1106 claims 0 hits; no Q18 claim below 0.6. Blocked: NHS delirium and vitamin D deficiency pages 404; MedlinePlus glomerulonephritis, nephroticsyndrome and mammograms pages 404. Next: Q19 harmful practices (child abuse, intimate partner violence), preventive screening, rehabilitation, geriatric, nutrition.
- Remediation R1 (work-queue B-NG126, B-UNV, B-LIC, B-ST, B-X01, B-CDC): research/batches/B_REMEDIATION_R1.md. WHO licence wording changed in 73 files. CDC and AAP reuse terms not verified (aap.org CONNECT 403): five CDC/AAP sources removed with the claims that cited only them. Bowel age claims split by jurisdiction. NG84 section 1.3 and NG126 headings recorded. 14 UNVERIFIED sub-field notes replaced by explicit not-recorded statements. Validator 201 exit 0; claim checker 1103 claims 0 hits.
- Remediation R2 (coordinator directive item 5): research/batches/B_REMEDIATION_R2.md. Five CDC/AAP-removed records checked. Infant safe sleep rebuilt from NHS SIDS page (cache 556): seven NHS claims ism-c6 to ism-c12 added (10 claims). Immunisation schedules, pregnancy care overview, contraception overview and ovarian cancer keep NHS and MedlinePlus statements with honest coverage notes. Validator 201 records; claim checker 1110 claims 0 hits. Next: A-B.5 safety-priority records (child-mortality-under-5 first), PubMed E-utilities for systematic reviews and guidance.
- A-B.5 pass 1 (directive item 1, safety priority): research/batches/B_QUEUE_AB5_1.md. 13 records extended with PubMed-abstract or title-only guideline and systematic-review sources (carbon monoxide, medication safety, ovarian and pancreatic cancer, drug use and addiction, choking, infant safe sleep, breastfeeding, pregnancy care, advance directives, hospice care, angioedema, food allergy). Validator 201 records; claim checker 1138 claims 0 hits; fidelity: no new claim below 0.6. Remaining: 40 records from the 53-record list (B_QUEUE_AB5_2 to follow).
- A-B.5 pass 2 (directive item 1): research/batches/B_QUEUE_AB5_2.md. 30 more records extended (11 NICE chapters, 19 PubMed or title-only guideline and review sources). Across passes 1 and 2, 43 of the 53 records without a guideline or review source now have one; 10 are documented with the reason. Validator 201 records; claim checker 1180 claims 0 hits.
- A-B.6 (directive item 2): research/batches/B_QUEUE_AB6.md. 48 flagged records checked against the eight Phase 3 fields. 11 sentence-backed Phase 3 claims added (8 records, each citing a source the record already has). 46 records received one consolidated coverage claim (p3-not-covered-a6) listing the fields the sources read do not cover. Validator 201 records; claim checker 1237 claims 0 hits; 45 coverage statements below 0.6 by design; sentence-backed claims above 0.6.
- A-B.7 (directive item 3): research/batches/B_QUEUE_AB7.md. 300 single-source claims in the safety-priority folders; cross-check and wider cached-page search found 3 full second authorities (cervical cancer: WHO HPV fact sheet; food allergy: MedlinePlus). 297 remain with the honest search statement; clearing them needs new allowed-host pages per topic. Validator 201, claim checker 1237 claims 0 hits.
- Q19 (directive item 4): research/batches/B_QUEUE_Q19.md. Nine new records: child abuse, intimate partner violence, AAA, prostate cancer screening, spinal cord injury, broken hip, dementia with Lewy bodies, frontotemporal dementia, dehydration. Folders now: preventive-screening 5, rehabilitation 5, geriatric 6, nutrition 5; harmful-practices 3 (external gap: no other cached page). Validator 210 records; claim checker 1278 claims 0 hits.
- Lead audit fix (1ca4a61 audit): six title-only limitations rewritten (cs-pm-asccp-scope, gn-pm-kdigo-scope, hem-pm-wfh-scope, ova-pm-esmo-scope, pan-pm-esmo-2023-scope, cll-pm-esmo-scope). Contradiction scan over 1278 claims: A 0, B 2 (false positives, negated "no second authority"; regex fixed), C 64 hits in 40 coverage claims, all reworded to record scope only, no sources changed. Rerun A/B/C 0 hits. Validator 210 records exit 0; claim checker 1278 claims 0 hits. Log B_LEAD_AUDIT_FIX.md.
- Harmful-practices retries (lead follow-up): research/batches/B_QUEUE_HP.md. Index retries through NHS, NICE, WHO and MedlinePlus with each failure recorded (404 on WHO fact-sheets without slash, 403 on NICE published list, 404 on MedlinePlus abuse.html, 404 on NHS domestic-abuse and domestic-violence pages). New record med-elder-abuse (12 claims, WHO and MedlinePlus); FGM second authority from NHS (fgm-c2-age only). Harmful-practices now 4 records; fifth topic not found on any index reached (gap recorded). Validator 211 exit 0; claim checker 1290 claims 0 hits; contradiction scan A0 B0 C0; fidelity below 0.6 = 98 (coverage statements by design).
- B-GAP batch 1 (items 1 to 6): research/batches/B_GAP_B1.md. Records: crimean-congo-haemorrhagic-fever, emergency-contraception, mental-health-in-emergencies, sepsis, acid-and-chemical-burns; item 6 anaphylaxis is an alias of med-anaphylaxis (not written). Validator 216 exit 0; claim checker 1322 claims 0 hits. Failures recorded (NHS and MedlinePlus 404s; NICE CKS blocked at the proxy, CONNECT 403).
- B_GAP_B2: items 7-12: records appendicitis, bleeding, bleeding-disorders, subarachnoid-haemorrhage, chemical-emergencies; item 11 alias. Validator 221 exit 0; claim checker 1350 claims 0 hits.
- B_GAP_B3: items 13-18: records concussion, emergency-medical-services, febrile-seizures, gastrointestinal-bleeding; items 14 and 15 aliases of existing records. Validator 225 exit 0; claim checker 1371 claims 0 hits.
- B_GAP_B4: items 19-30: records heat-exhaustion-and-heatstroke, haemorrhagic-fevers, hereditary-haemorrhagic-telangiectasia, hypothermia, radiation-emergencies, seizures; six aliases of existing records. Validator 231 exit 0; claim checker 1400 claims 0 hits.
- B_GAP_B5: items 31-36: records shock, sudden-cardiac-arrest, toxic-shock-syndrome, vaginal-bleeding; items 32 and 33 aliases of med-stroke-and-tia and med-stroke-rehabilitation. Validator 235 exit 0; claim checker 1419 claims 0 hits.
- B_GAP_B6: items 37-42: records winter-weather-emergencies, childhood-cancer, corporal-punishment-of-children; aliases 38 (child-abuse) and 40 (child-mortality-under-5); 41 skipped (its URL serves another topic; equivalents failed). Validator 238 exit 0; claim checker 1436 claims 0 hits.
- B_GAP_B7: items 43-50: records newborn-mortality, older-children-young-adolescent-mortality, violence-against-children, reflux-in-babies, baby-health-checkup; aliases 44 (newborn), 48 (adhd-diagnosis-management), 49 (asthma). Validator 243 exit 0; claim checker 1464 claims 0 hits.
- B_GAP_B8: items 51-58 done; 51 alias of oncology/med-childhood-cancer; 52-58 new records
- B_GAP_B9: items 59-66 done; eight new records
- B_GAP_B10: items 67-74 done; eight new records (73 thin: introduction only)
- B_GAP_B11: items 75-82 done; eight new records
- B_GAP_B12: items 83-90 done; eight new records
- B_GAP_B13: items 91-98 done; eight new records
- B_GAP_B14: items 99-106 done; eight new records
- B_GAP_B15: items 107-114 done; eight new records
- B_GAP_B16: items 115-122 done; eight new records
- B_GAP_B17: items 123-130 done; eight new records
- B_GAP_B18: items 131-138 done; eight new records
- B_GAP_B19: items 139-144 done; six new records
- B_GAP_B20: items 145-150 done; six new records. Queue 1-150 complete: 6 aliases logged earlier, item 41 skipped
- B_GAP_CARRY: carried-over items 6-51 logged as aliases or duplicate skip; six general-medicines records moved to pharmacology-toxicology
- B_GAP_B21: B_GAP_B21: 5 records (153 to 157), aliases 151 and 152 logged
- B_GAP_B22: B_GAP_B22: 7 records (158 to 163, 165), 164 not written (no usable NHS text)
- B_GAP_B23: B_GAP_B23: 6 records (167 to 172), 166 and 173 not written (no usable NHS text)
- B_GAP_B24: B_GAP_B24: 6 records (174 to 177, 180, 181), 178 and 179 not written (no usable NHS text)
- B_GAP_B25: B_GAP_B25: 6 records (182 to 186, 188), 187 and 189 not written (no usable NHS text)
- B_GAP_B26: B_GAP_B26: 8 records (190 to 197); NHS index unusable for 194 and 196 (logged)
- B_GAP_B27: B_GAP_B27: 6 records (198, 199, 201 to 204), 200 and 205 not written (no usable NHS text)
- B_GAP_B28: B_GAP_B28: 4 records (206, 208, 209, 211); 207, 210, 212, 213 not written (no usable NHS text)
- B_GAP_B29: B_GAP_B29: 5 records (214, 215, 218, 220, 221); 216, 217, 219 not written (no usable NHS text)
- B_GAP_B30: B_GAP_B30: 8 records (222 to 229), MedlinePlus index used where the NHS or WHO index had no usable text
- B_GAP_B31: B_GAP_B31: 6 records (230, 231, 233, 234, 235, 237), 232 and 236 not written (no usable listed index text)
- B_GAP_B32: B_GAP_B32: 8 records (238 to 245); one claim removed for an uncited source
- B_GAP_B33: B_GAP_B33: 7 records (246, 247, 249 to 253), 248 not written (listed NHS index unusable)
- B_GAP_B34: B_GAP_B34: 8 records (254 to 261), MedlinePlus index used for each
- B_GAP_B35: B_GAP_B35: 8 records (262 to 269)
- B_GAP_B36: batch 36, items 270 to 277 except 272 (open); 7 records, validator exit 0, claim hits 0, URLs in cache
- B_GAP_B37: batch 37, items 278 to 283 except 282 (open); 5 records, validator exit 0, claim hits 0, URLs in cache
- B_GAP_B38: block 2 batch 38, items 006 to 023 (7); validator exit 0, claim hits 0, URLs in cache
- B_GAP_B39: block 2 batch 39, items 028 to 044 except 041 (open); 6 records, validator exit 0, claim hits 0, URLs in cache
- B_GAP_B40: block 2 batch 40, items 048 to 166 (3 records, 2 aliases, 2 open); validator exit 0, claim hits 0
- B_GAP_B41: block 2 batch 41, items 169 to 180 (1 record, 6 open); validator exit 0, claim hits 0
- B_GAP_B42: block 2 batch 42, items 187 to 202: 0 records, 7 open (NHS index pages navigation only)
- B_GAP_B43: block 2 batch 43, items 205 to 282 (3 records; NHS-only and 041 open); validator exit 0, claim hits 0
- B_GAP_B44: block 2 batch 44, items 284 to 290 (7 records); validator exit 0, claim hits 0, URLs in cache
- B_GAP_B45: block 2 batch 45, items 291 to 297 (7 records); validator exit 0, claim hits 0, URLs in cache
- B_GAP_B46: block 2 batch 46, items 298 to 304 (7 records); validator exit 0, claim hits 0, URLs in cache
- B_GAP_B47: block 2 batch 47, items 305 to 311 (7 records); validator exit 0, claim hits 0, URLs in cache
- B_GAP_B48: block 2 batch 48, items 312 to 318 (7 records); validator exit 0, claim hits 0, URLs in cache
- B_GAP_B49: block 2 batch 49, items 319 to 325 (7 records); validator exit 0, claim hits 0, URLs in cache
- B_GAP_B50: items 326-332, 7 records, checks passed
- B_GAP_B51: items 333-339, 7 records, checks passed
- B_GAP_B52: items 340-346, 7 records, checks passed
- B_GAP_B53: items 347-353, 7 records, checks passed
- B_GAP_B54: items 354-360, 7 records, checks passed
- B_GAP_B55: items 361-367, 7 records, checks passed
- B_GAP_B56: items 368-374, 7 records, checks passed
- B_GAP_B57: items 375-377, 3 records, checks passed
- B_GAP_B58: items 169,173,174,175,178,179,232,236: aliases to existing MedlinePlus records; NHS pages intro-only; validator 0, claim hits 0
- B_GAP_B59: items 194,196,199,200,202,205,207,209: aliases to existing MedlinePlus records; NHS pages intro-only; validator 0, claim hits 0
- B_GAP_B60: items 210,212,213,216,217,224,225,226: aliases to existing MedlinePlus records; NHS pages intro-only; validator 0, claim hits 0
- B_GAP_B62: queue rows 1,2,33,35,36,37,38,40: 8 records; row 3 NOT WRITTEN (wrong source); validator 0, claim hits 0
- B_GAP_B63: queue rows 41-47: 6 records, row 41 open (malformed queue URL); validator 0, claim hits 0
- B_GAP_B64: queue rows 48-54: 7 records; validator 0, claim hits 0
- B_GAP_B65: queue rows 55-61: 7 records; validator 0, claim hits 0
- B_GAP_B66: queue rows 39,62-67: 7 records; validator 0, claim hits 0
- B_GAP_B67: queue rows 68-74 written (7 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B68: queue rows 75-82 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B69: queue rows 83-90 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B70: queue rows 91-98 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B71: queue rows 99-106 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B72: queue rows 107 and 109-114 written (7 records; row 108 open, NHS page intro-level only); checks: validator 0, claim hits 0, url missing 0; HEAD queue 9a44f1d numbering
- B_GAP_B73: queue rows 115-122 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B74: queue rows 123-130 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B75: queue rows 131-138 written except 134 and 136 (open, reasons in log); 108 still open; checks: validator 0, claim hits 0, url missing 0; HEAD queue 9a44f1d numbering
- B_GAP_B76: queue rows 139-146 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B77: queue rows 147-153 written (7 records; row 154 open, intro-only page); checks: validator 0, claim hits 0, url missing 0; HEAD queue 9a44f1d numbering
- B_GAP_B78: queue rows 155-162 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B79: queue rows 163-170 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B80: queue rows 171-178 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B81: queue rows 179-186 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B82: queue rows 187-194 written (8 records; checks: validator 0, claim hits 0, url missing 0); HEAD queue 9a44f1d numbering
- B_GAP_B83: rows 195-202: 6 written (MedlinePlus, NHS); 199 and 200 left open
- B_GAP_B84: rows 203-210: 6 written (MedlinePlus, NHS); 207 and 208 left open
- B_GAP_B85: rows 211-218: 6 written (MedlinePlus, NHS); 215 and 218 left open
- B_GAP_B86: rows 219-226: 7 written (MedlinePlus, NHS); 221 left open; MedlinePlus part of 224 left unwritten
- B_GAP_B87: rows 227-234: 6 written (MedlinePlus, NHS); 228 and 231 left open
- B_GAP_B88: rows 235-242: 7 written (MedlinePlus, NHS); 237 left open
- B_GAP_B89: rows 243-250: 5 written (MedlinePlus, NHS); 244, 245 and 246 left open
- B_GAP_B90: rows 251-258: 8 written (MedlinePlus, NHS)
- B_GAP_B91: rows 259-266: 7 written (MedlinePlus, NHS); 262 left open
- B_GAP_B92: rows 267-274: 5 written (MedlinePlus, NHS); 269, 270, 274 and MedlinePlus part of 273 left open
- B_GAP_B93: rows 275-282: 7 written (MedlinePlus, NHS); 278 held for review (URL guard)
- B_GAP_B94: rows 283-290: 5 written (MedlinePlus, NHS); 283, 287, 288 left open; NHS part of 285 left unwritten
- B_GAP_B95: rows 291-298: 7 written (MedlinePlus, NHS); 295 left open
- B_GAP_B96: rows 299-306: 8 written (MedlinePlus, NHS)
- B_GAP_B97: rows 308-314: 5 written (MedlinePlus, NHS); 307, 312 and 313 left open
- B_GAP_B98: rows 315-326: 8 written (MedlinePlus, NHS); 316, 317, 318 and 321 left open
- B_GAP_B99: rows 327-334: 7 written (MedlinePlus, NHS); 331 left open; MedlinePlus part of 332 left unwritten
- B_GAP_B100: rows 335-342 processed: 7 written, row 336 left open (thin page)
- B_GAP_B101: rows 343-350 processed: 6 written, rows 346 and 350 left open (thin pages)
- B_GAP_B102: rows 351-358 processed: 7 written, row 352 left open (thin page)
- B_GAP_B103: rows 359-366 processed: 8 written
- B_GAP_B104: rows 367-374 processed: 5 written, rows 369, 372, 373 left open (thin pages)
- B_GAP_B105: rows 375-382 processed: 8 written
- B_GAP_B106: rows 383-390 processed: 7 written, row 388 left open (thin page)
- B_GAP_B107: rows 391-398 processed: 7 written, row 395 left open (thin page)
- B_GAP_B108: rows 399-406 processed: 7 written, row 399 left open (thin page)
- B_GAP_B109: rows 407-414 processed: 8 written
- B_GAP_B110: rows 415-422 processed: 8 written (row 420 partial: MedlinePlus left open)
- B_GAP_B111: rows 423-430 processed: 7 written, row 425 left open (thin page)
- B_GAP_B112: rows 431-438 processed: 6 written, rows 434 and 436 left open (thin pages)
- B_GAP_B113: rows 439-446 processed: 7 written, row 444 left open (thin page)
- B_GAP_B114: rows 447-454 processed: 5 written, rows 447, 449 and 450 left open (thin pages)
- B_GAP_B115: rows 456-462 processed: 7 written, row 455 left open (thin page)
- B_GAP_B116: rows 463-470 processed: 7 written (row 470 partial: NHS left open), row 463 left open (thin page)
- B_GAP_B117: rows 471-478 processed: 8 written
- B_GAP_B118: rows 479-486 written (8 records); queue head 486 of 1174
- B_GAP_B119: rows 487-494: 5 written, 3 open (489, 491, 493 thin pages); queue head 494 of 1174
- B_GAP_B120: rows 495-502: 7 written, 1 open (499 thin page); queue head 502 of 1174
- B_GAP_B121: rows 503-510: 5 written, 3 open (505, 506, 510 thin pages); queue head 510 of 1174
- B_GAP_B122: rows 511-518: 8 written (511 and 518 combined; 512 alias); queue head 518 of 1174
- B_GAP_B123: rows 519-526: 6 written, 2 open (522, 526 thin pages); queue head 526 of 1174
- B_GAP_B124: rows 527-534: 7 written, 1 open (527 thin page); queue head 534 of 1174
- B_GAP_B125: rows 535-542: 8 written (535 and 537 alias rows); queue head 542 of 1174
- B_GAP_B126: rows 543-550: 7 written, 545 held (URL guard, probe citation); queue head 550 of 1174
- B_GAP_B127: rows 551-558: 8 written; queue head 558 of 1174
- B_GAP_B128: rows 559-566: 5 written (559 alias; 566 partial, NHS only), 3 open (561, 563, 564); queue head 566 of 1174
- B_GAP_B129: rows 567-574: 8 written; queue head 574 of 1174
- B_GAP_B130: rows 575-582: 8 written; queue head 582 of 1174
- B_GAP_B131: rows 583-590: 6 written, 2 open (584, 585 thin pages); queue head 590 of 1174
- B_GAP_B132: rows 591-598: 8 written (595 partial, NHS open; 596 and 597 alias rows); queue head 598 of 1174
- B_GAP_B133: rows 599-606: 8 written; queue head 606 of 1174
- B_GAP_B134: rows 607 to 614 written (8 records, MedlinePlus); validator exit 0; claim checks 0 hits
- B_GAP_B135: rows 615 to 622: 6 written (MedlinePlus), 2 open thin pages (615, 619); validator exit 0; claim checks 0 hits
- B_GAP_B136: rows 623 to 630 written (8 rows; rows 628 and 630 as combined records); validator exit 0; claim checks 0 hits
- B_GAP_B137: rows 631 to 638 written (8 records, 2 alias rows under target pages); validator exit 0; claim checks 0 hits
- B_GAP_B138: rows 639 to 646 written (7 records, one combined; row 644 open as thin page); validator exit 0; claim checks 0 hits
- B_GAP_B139: rows 647 to 654 written (6 records, one combined; rows 649 and 650 open as thin pages); validator exit 0; claim checks 0 hits
- B_GAP_B140: rows 655 to 662 written (6 records, one combined; rows 660 and 661 open as thin pages); validator exit 0; claim checks 0 hits
- B_GAP_B141: rows 663 to 670 written (6 records; row 666 partial, NHS only; row 668 open as thin page); validator exit 0; claim checks 0 hits
- B_GAP_B142: rows 671 to 678 written (8 records, one combined); validator exit 0; claim checks 0 hits
- B_GAP_B61: B_GAP_B61: alias-only batch (30 accepted aliases, item 219 open, item 041 not written); log committed at coordinator request
- B_RECHECK_B90_142: B_RECHECK_B90_142: 368 records, 3124 claims; script flags 102 (98 for 90-141 plus 4 for 142), all read; 7 claim fixes in 6 records; 1 revert; validator exit 0, 0 claim-check hits
- B_GAP_B143: rows 224, 273, 285, 332, 420: missing half of each partial row written from the full page; validator exit 0; claim checks 0 hits; screen 2 supported flags
- B_GAP_B144: rows 470, 566, 595, 666: missing halves written from full pages; rows 278 and 545 held (URL guard, coordinator decision); validator exit 0; claim checks 0 hits
- B_GAP_B145: thin rows: 615, 649, 660, 668 written from full pages; 650 partial (WHO topic page); 619, 644, 661 no usable source with URLs tried; validator exit 0; claim checks 0 hits
- B_GAP_B146: rows 679 to 684 written from full pages (one combined, one alias); validator exit 0; claim checks 0 hits; screen 2 supported flags
- B_GAP_B147: rows 685 to 690 written from full pages; validator exit 0; claim checks 0 hits; screen flags read (4 supported, 1 wording restored)
- B_GAP_B148: rows 691 to 696 written from full pages (one combined); validator exit 0; claim checks 0 hits; screen 3 flags read, all supported
- B_GAP_B149: rows 697 to 702 written from full-page reads; 6 records (2 combined); validator 0; claim hits 0; URL check 0 missing; 3 screen flags read, all false positives
- B_GAP_B150: rows 703 to 708 written from full-page reads; 6 single-source records; validator 0; claim hits 0; URL check 0 missing; 2 screen flags read, both false positives
- B_GAP_B151: rows 709 to 714 written from full-page reads; 6 single-source records; validator 0; claim hits 0; URL check 0 missing; 3 screen flags read, all false positives
- B_GAP_B152: rows 715 to 720 written from full-page reads; 6 records (Long COVID combined); validator 0; claim hits 0; URL check 0 missing; 4 screen flags read, all false positives; one wording fix (sperm count subject)
- B_GAP_B153: rows 721 to 726 written from full-page reads; 6 records (lupus combined); validator 0; claim hits 0; URL check 0 missing; 5 screen flags read, all false positives
- B_GAP_B154: rows 727 to 732 written from full-page reads; 6 single-source records; validator 0; claim hits 0; URL check 0 missing; 2 screen flags read, both false positives; cataract qualifier added to macular hole complications
- B_GAP_B155: rows 733 to 738 written from full-page reads; 6 records (malnutrition and Marfan combined); validator 0; claim hits 0; URL check 0 missing; 3 screen flags read, all false positives
- B_GAP_B156: rows 739 to 744 written from full-page reads; 6 records (measles combined); two short MedlinePlus pages qualify on list items; validator 0; claim hits 0; URL check 0 missing; 2 screen flags read, both false positives; antibiotic wording fix
- B_GAP_B157: rows 745 to 750: 5 records from full-page reads; row 745 no usable source (URL tried logged); validator 0; claim hits 0; URL check 0 missing; 2 screen flags read, false positives; men's health wording fix
- B_GAP_B158: rows 751 to 756: 5 records from full-page reads (metabolic syndrome combined); row 752 no usable source (NHS cache stub; MedlinePlus alternative already cited, not rewritten); validator 0; claim hits 0; URL check 0 missing; 5 screen flags read, all false positives
- B_GAP_B159: rows 757 to 762 written from full-page reads; 6 records (single-source); validator 0; claim hits 0; URL check 0 missing; 6 screen flags read, all false positives
- B_GAP_B160: rows 763 to 768 written from full-page reads; 6 records (moles and motion sickness combined); validator 0; claim hits 0; URL check 0 missing; 4 screen flags read, all false positives or accurate paraphrases
