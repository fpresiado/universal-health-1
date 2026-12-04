# B lead audit fix (commit 1ca4a61 audit)

Agent B. Date 2026-12-04. Branch ccr-8ffb3a5e-1spkyk.

## 1. Six title-only claims

Each claim below had limitations that said both "Title only" and "Abstract only", and a GRADING line that called a guideline title an abstract of a systematic review. Each limitation now states only the title and bibliographic data. The new limitation is: the original "Title only: ..." sentence, then "Not clinically reviewed. Title and bibliographic data only; the record was not read beyond the title.", then a GRADING line for a guideline title and bibliographic record (PubMed; no abstract and no full text read).

Claims: cs-pm-asccp-scope (cervical screening), gn-pm-kdigo-scope (glomerulonephritis), hem-pm-wfh-scope (haemophilia), ova-pm-esmo-scope (ovarian cancer), pan-pm-esmo-2023-scope (pancreatic cancer), cll-pm-esmo-scope (chronic lymphocytic leukaemia).

Structural check after this edit: validator (tools/validate_records.py run from a copy of research/records) printed "Records inspected: 210" and exit 0.

## 2. Contradiction scan over all claims

Script: scratchpad/lead/contra.py (pasted below). Checks: A title-only and abstract-only in one limitation; B "Single source" with two or more source ids, or "Second authority" with one source id (negated phrases excluded); C a "not covered" claim whose field appears in a cited cached source sentence (strict field regexes, as in scratchpad/a6/cands.py).

### 2a. Script

```python
"""Lead-audit contradiction scan over every claim in research/records.
Check A: limitation says title-only and abstract-only at the same time.
Check B: source-count contradictions ("Single source" with 2+ source ids; "Second authority" or "two sources" with 1 id).
Check C: a claim that says a field is "not covered" while a cited cached source states that field.
"""
import json, re, sys, glob, os
ROOT = "/home/user/universal-health-1/research/records/"
S = "/tmp/claude-0/-home-user-universal-health-1/fb490b95-0ad2-5b94-883b-d81b27f51693/scratchpad"
C = S + "/cache"
urls = [l.strip() for l in open(C + "/urls.txt") if l.strip()]
TITLE_ONLY = re.compile(r"Title only|title read|Title and bibliographic data only|rests on the title", re.I)
ABSTRACT_ONLY = re.compile(r"Abstract only|abstract read", re.I)
SINGLE = re.compile(r"Single source", re.I)
SECOND = re.compile(r"Second authority|two sources|second source", re.I)
FIELDS = {
    "pregnancy": r"pregnan",
    "breastfeeding": r"breastfe|breast milk",
    "paediatric": r"\bchildren\b|\binfants?\b|paediatric|pediatric",
    "geriatric": r"older people|older adults|elderly|over 65|aged 65|aged 70|older patients",
    "contraindication": r"contraindicat",
    "interaction": r"interact",
    "prognosis": r"prognosis|outlook|survival|life expectancy",
    "global": r"worldwide|globally|low- and middle-income|low-income countr|middle-income",
}
FIELD_IN_CLAIM = {
    "pregnancy": r"pregnan", "breastfeeding": r"breastfe|breast milk",
    "paediatric": r"child|infant|paediatric|pediatric", "geriatric": r"older|elderly|geriatric",
    "contraindication": r"contraindicat", "interaction": r"interact",
    "prognosis": r"prognosis|outlook|survival", "global": r"worldwide|global|low- and middle|low-income|middle-income",
}
NOT_COVERED = re.compile(r"not covered", re.I)
hits = {"A": [], "B": [], "C": []}
n_claims = 0
for path in sorted(glob.glob(ROOT + "*/*.json")):
    rec = json.load(open(path, encoding="utf-8"))
    src = {s["id"]: s for s in rec["sources"]}
    rel = os.path.relpath(path, ROOT)
    for c in rec["claims"]:
        n_claims += 1
        lim = c.get("limitations", "")
        text = c.get("text", "")
        cid = c["id"]
        # A
        if TITLE_ONLY.search(lim) and ABSTRACT_ONLY.search(lim):
            hits["A"].append(f"{rel} {cid}: title-only and abstract-only both stated")
        # B
        k = len(c["source_ids"])
        if SINGLE.search(lim) and k >= 2:
            hits["B"].append(f"{rel} {cid}: 'Single source' with {k} source ids")
        if re.search(r"(?<!no )Second authority", lim, re.I) and k < 2:
            hits["B"].append(f"{rel} {cid}: 'Second authority' with {k} source id")
        # C
        if NOT_COVERED.search(text) or NOT_COVERED.search(lim):
            field = None
            for f, pat in FIELD_IN_CLAIM.items():
                if re.search(pat, text, re.I):
                    field = f; break
            if field:
                for sid in c["source_ids"]:
                    s = src.get(sid)
                    if not s or s["url"] not in urls:
                        continue
                    n = urls.index(s["url"]) + 1
                    try:
                        body = open(f"{C}/{n}.txt", encoding="utf-8", errors="replace").read()
                    except FileNotFoundError:
                        continue
                    for sen in re.split(r"(?<=[.!?])\s+|\n", body):
                        if 25 < len(sen) < 260 and re.search(FIELDS[field], sen, re.I) \
                           and not re.search(r"cookie|javascript|menu|copyright|search", sen, re.I):
                            hits["C"].append(f"{rel} {cid} [{field}] src={sid} cache={n}: {sen.strip()[:160]}")
                            break
print("CHECKS over claims:", n_claims)
for key, title in [("A", "A title-only vs abstract-only"), ("B", "B source-count contradictions"), ("C", "C not-covered vs cited source states field")]:
    print(f"\n== {title}: {len(hits[key])} hit(s)")
    for h in hits[key]:
        print("  -", h)
print("\nSUMMARY claims=%d A=%d B=%d C=%d" % (n_claims, len(hits["A"]), len(hits["B"]), len(hits["C"])))
```

### 2b. First run output (before fixes; file scratchpad/lead/contra_out.txt)

```
CHECKS over claims: 1278

== A title-only vs abstract-only: 0 hit(s)

== B source-count contradictions: 2 hit(s)
  - emergency-poisoning/med-alcohol-poisoning.json alc-c1-definition: 'Second authority' with 1 source id
  - musculoskeletal/med-frozen-shoulder.json fro-c1-definition: 'Second authority' with 1 source id

== C not-covered vs cited source states field: 64 hit(s)
  - cardiovascular/med-heart-failure.json hea-g-not-covered-phase3 [pregnancy] src=src-nice-ng106 cache=117: Contraception and pregnancy
  - cardiovascular/med-hypertension-adult.json hyp-g-not-covered-phase3 [pregnancy] src=src-medlineplus-hbp cache=20: High Blood Pressure in Pregnancy
  - cardiovascular/med-hypertension-adult.json hyp-g-not-covered-phase3 [pregnancy] src=src-nice-ng136 cache=125: The recommendations on treatment and monitoring link to NICE's guidelines on chronic kidney disease , type 1 diabetes in adults and hypertension in pregnancy at
  - cardiovascular/med-hypertension-adult.json p3-not-covered-a6 [geriatric] src=src-medlineplus-hbp cache=20: High Blood Pressure and Older Adults
  - dermatology/med-acne.json acn-g-not-covered-phase3 [pregnancy] src=src-nhs-acne cache=67: changes in hormone levels, such as during puberty, periods, menopause and pregnancy
  - dermatology/med-acne.json acn-g-not-covered-phase3 [pregnancy] src=src-medlineplus-acne cache=1: years and pregnancy, probably play a role.
  - dermatology/med-acne.json acn-g-not-covered-phase3 [pregnancy] src=src-nice-ng198 cache=131: Not for use during pregnancy
  - dermatology/med-atopic-eczema.json ato-g-not-covered-phase3 [pregnancy] src=src-nhs-atopic-eczema cache=69: hormonal changes, such as during pregnancy
  - dermatology/med-atopic-eczema.json ato-g-not-covered-phase3 [pregnancy] src=src-medlineplus-eczema cache=14: Atopic Dermatitis (While Pregnant or Breastfeeding)
  - dermatology/med-psoriasis.json pso-g-not-covered-phase3 [pregnancy] src=src-nhs-psoriasis cache=95: You may need to change your treatment if you have psoriasis and you're planning to have a baby or are pregnant, as some medicines can be harmful.
  - dermatology/med-psoriasis.json pso-g-not-covered-phase3 [pregnancy] src=src-medlineplus-psoriasis cache=29: Psoriasis and Psoriatic Arthritis and Pregnancy
  - dermatology/med-psoriasis.json pso-g-not-covered-phase3 [pregnancy] src=src-nice-cg153 cache=108: See the MHRA Drug Safety Update on oral retinoid medicines: revised and simplified pregnancy prevention educational materials for healthcare professionals and w
  - emergency-poisoning/med-suspected-sepsis.json sep-c7-coverage [pregnancy] src=src-nice-ng51 cache=186: This guideline has been updated and replaced by NICE's guidelines on suspected sepsis in people aged 16 or over (NG253), suspected sepsis in under 16s (NG254) a
  - endocrine-metabolic/med-diabetes-overview.json dia-g-not-covered-phase3 [pregnancy] src=src-who-diabetes cache=170: Gestational diabetes occurs during pregnancy.
  - endocrine-metabolic/med-diabetes-overview.json dia-g-not-covered-phase3 [pregnancy] src=src-medlineplus-diabetes cache=12: This is a form of diabetes that develops during pregnancy.
  - endocrine-metabolic/med-diabetes-type-1.json dia-g-not-covered-phase3 [pregnancy] src=src-medlineplus-diabetes cache=12: This is a form of diabetes that develops during pregnancy.
  - endocrine-metabolic/med-diabetes-type-1.json dia-g-not-covered-phase3 [pregnancy] src=src-who-diabetes cache=170: Gestational diabetes occurs during pregnancy.
  - endocrine-metabolic/med-diabetes-type-1.json dia-g-not-covered-phase3 [pregnancy] src=src-nice-ng17 cache=128: implications for pregnancy and family planning advice (see NICE's guideline on diabetes in pregnancy )
  - endocrine-metabolic/med-diabetes-type-2.json dia-g-not-covered-phase3 [pregnancy] src=src-medlineplus-diabetes cache=12: This is a form of diabetes that develops during pregnancy.
  - endocrine-metabolic/med-diabetes-type-2.json dia-g-not-covered-phase3 [pregnancy] src=src-who-diabetes cache=170: Gestational diabetes occurs during pregnancy.
  - gastrointestinal/med-gastro-oesophageal-reflux-disease.json gas-g-not-covered-phase3 [pregnancy] src=src-nhs-heartburn-and-acid-reflux cache=83: pregnancy - find out more about indigestion and heartburn in pregnancy
  - geriatric/med-dementia.json dem-g-not-covered-phase3 [pregnancy] src=src-nice-ng97 cache=159: If relevant, follow the MHRA safety advice on the use of valproate , valproate use in people younger than 55 years , valproate use in women and girls , valproat
  - haematology/med-iron-deficiency-anaemia-children.json ida-c4-coverage [paediatric] src=src-pubmed-39951396 cache=66: Optimal dose and duration of iron supplementation for treating iron deficiency anaemia in children and adolescents: A systematic review and meta-analysis.
  - infectious-disease/med-influenza-seasonal.json inf-g-not-covered-phase3 [pregnancy] src=src-nhs-flu cache=79: you're pregnant or have recently given birth
  - infectious-disease/med-measles.json mea-g-not-covered-phase3 [pregnancy] src=src-who-measles cache=176: If a woman catches measles during pregnancy, this can be dangerous for the mother and can result in miscarriage or her baby being born prematurely with a low bi
  - infectious-disease/med-tuberculosis.json tub-g-not-covered-phase3 [pregnancy] src=src-nice-ng33 cache=148: pregnancy or breastfeeding or
  - mental-health/med-depression.json dep-g-not-covered-phase3 [pregnancy] src=src-who-depression cache=169: Worldwide, more than 10% of pregnant women and women who have just given birth experience depression  (2) .
  - mental-health/med-depression.json dep-g-not-covered-phase3 [pregnancy] src=src-medlineplus-depression cache=11: This is often due to the physical and hormonal changes that women have during menstruation, pregnancy, the postpartum period , and menopause.
  - mental-health/med-depression.json dep-g-not-covered-phase3 [pregnancy] src=src-nice-ng222 cache=133: in pregnancy or the postnatal period, or who are breastfeeding, see the NICE guideline on antenatal and postnatal mental health
  - mental-health/med-generalised-anxiety-disorder.json gen-g-not-covered-phase3 [pregnancy] src=src-nhs-gad cache=102: If you're pregnant or have given birth within the last 12 months, your midwife, doctor or health visitor can also help you get support.
  - mental-health/med-generalised-anxiety-disorder.json gen-g-not-covered-phase3 [pregnancy] src=src-nice-cg113 cache=104: Follow the MHRA safety advice on pregabalin in pregnancy .
  - musculoskeletal/med-low-back-pain.json low-g-not-covered-phase3 [pregnancy] src=src-medlineplus-back-pain cache=4: Back Pain during Pregnancy
  - musculoskeletal/med-osteoarthritis.json ost-g-not-covered-phase3 [pregnancy] src=src-nice-ng226 cache=134: any risk factors the person may have, including age, pregnancy, current medication and comorbidities.
  - musculoskeletal/med-rheumatoid-arthritis.json rhe-g-not-covered-phase3 [pregnancy] src=src-medlineplus-rheumatoid-arthritis cache=30: Women are more likely to develop the disease, and RA symptoms may change during and after pregnancy.
  - musculoskeletal/med-rheumatoid-arthritis.json rhe-g-not-covered-phase3 [pregnancy] src=src-nice-ng100 cache=115: Take account of potential gastrointestinal, liver and cardio-renal toxicity, and the person's risk factors, including age and pregnancy.
  - neurological/med-epilepsy.json epi-g-not-covered-phase3 [pregnancy] src=src-nhs-epilepsy cache=77: Epilepsy medicines and pregnancy
  - neurological/med-epilepsy.json epi-g-not-covered-phase3 [pregnancy] src=src-medlineplus-epilepsy cache=15: Epilepsy and Pregnancy: What You Need to Know
  - neurological/med-migraine.json mig-g-not-covered-phase3 [pregnancy] src=src-nhs-migraine cache=88: In women, migraine often gets better after the menopause and sometimes improves in pregnancy.
  - neurological/med-migraine.json mig-g-not-covered-phase3 [pregnancy] src=src-nice-cg150 cache=107: Topiramate should not be used for migraine prophylaxis in pregnancy, or in women of childbearing potential unless the conditions of the Pregnancy Prevention Pro
  - neurological/med-parkinsons-disease.json par-g-not-covered-phase3 [pregnancy] src=src-nice-ng71 cache=151: Women who are pregnant or who are planning a pregnancy should not take modafinil, in line with the MHRA safety advice on modafinil .
  - oncology/med-breast-cancer.json bre-g-not-covered-phase3 [pregnancy] src=src-medlineplus-breast-cancer cache=5: Breast Cancer Treatment during Pregnancy
  - oncology/med-breast-cancer.json bre-g-not-covered-phase3 [pregnancy] src=src-nice-ng101 cache=116: The effects on pregnant women are also unclear as no data was identified for this population.
  - oncology/med-cancer-overview.json can-g-not-covered-phase3 [paediatric] src=src-who-cancer cache=164: Cancer is a leading cause of death for children and adolescents.
  - oncology/med-cancer-overview.json can-g-not-covered-phase3 [paediatric] src=src-nice-ng12 cache=121: Children and young people
  - renal-urological/med-chronic-kidney-disease.json chr-g-not-covered-phase3 [pregnancy] src=src-medlineplus-chronic-kidney-disease cache=7: Chronic Kidney Disease (CKD) and Pregnancy
  - renal-urological/med-kidney-stones.json kid-g-not-covered-phase3 [pregnancy] src=src-nhs-kidney-stones cache=87: an  ultrasound scan  if you're pregnant or for children under 16 years old
  - renal-urological/med-kidney-stones.json kid-g-not-covered-phase3 [pregnancy] src=src-nice-ng118 cache=120: If a woman is pregnant, offer ultrasound instead of CT.
  - renal-urological/med-urinary-tract-infection.json uri-g-not-covered-phase3 [pregnancy] src=src-nhs-urinary-tract-infections cache=100: you think you have a urinary tract infection (UTI) and you are a woman or girl aged between 16 and 64 and are not pregnant or breastfeeding
  - renal-urological/med-urinary-tract-infection.json uri-g-not-covered-phase3 [pregnancy] src=src-nice-ng109 cache=118: Treatment for women with lower UTI who are not pregnant
  - reproductive-maternal-neonatal/med-pre-eclampsia.json pre-g-not-covered-phase3 [paediatric] src=src-nice-ng133 cache=124: plans for discussion with neonatal paediatricians and obstetric anaesthetists.
  - reproductive-maternal-neonatal/med-preterm-birth.json pre-g-not-covered-phase3 [paediatric] src=src-who-preterm-birth cache=181: Preterm birth complications are the leading cause of death among children under 5 years of age, responsible for approximately 900 000 deaths in 2019 (2).
  - reproductive-maternal-neonatal/med-preterm-birth.json pre-g-not-covered-phase3 [paediatric] src=src-nice-ng25 cache=142: an opportunity to speak to a neonatologist or paediatrician.
  - respiratory/med-asthma.json ast-g-not-covered-phase3 [pregnancy] src=src-medlineplus-asthma cache=2: Being exposed to secondhand smoke when your mother is pregnant with you or when you are a small child.
  - respiratory/med-asthma.json ast-g-not-covered-phase3 [pregnancy] src=src-nhs-asthma cache=68: If you're pregnant, tell your doctor or midwife about your asthma.
  - respiratory/med-asthma.json ast-g-not-covered-phase3 [pregnancy] src=src-nice-ng245 cache=138: 1.12 Asthma in pregnancy and breastfeeding
  - respiratory/med-pneumonia.json pne-g-not-covered-phase3 [pregnancy] src=src-nhs-pneumonia cache=92: flu vaccine – recommended during pregnancy, for adults over 65, people with certain long-term health conditions and those at high risk of catching or passing on
  - respiratory/med-pneumonia.json pne-g-not-covered-phase3 [pregnancy] src=src-nice-ng250 cache=143: If sepsis is suspected, assess and manage the person in line with NICE's guidelines on suspected sepsis in people aged 16 or over , suspected sepsis in under 16
  - traditional/med-acupuncture-chronic-pain.json acu-g-not-covered-phase3 [pregnancy] src=src-nhs-acupuncture cache=103: you're pregnant or breastfeeding
  - traditional/med-curcumin-turmeric.json cur-g-not-covered-phase3 [pregnancy] src=src-nhs-herbal-medicines cache=103: you're pregnant or breastfeeding
  - traditional/med-ginger.json gin-g-not-covered-phase3 [paediatric] src=src-nhs-herbal-medicines cache=103: Herbal medicines are not recommended for children.
  - traditional/med-ginkgo-biloba.json gin-g-not-covered-phase3 [pregnancy] src=src-nhs-herbal-medicines cache=103: you're pregnant or breastfeeding
  - traditional/med-kava.json kav-g-not-covered-phase3 [pregnancy] src=src-nhs-herbal-medicines cache=103: you're pregnant or breastfeeding
  - traditional/med-st-johns-wort.json st-g-not-covered-phase3 [paediatric] src=src-nhs-herbal-medicines cache=103: Herbal medicines are not recommended for children.
  - womens-health/med-menopause.json men-c10-coverage [contraindication] src=src-nice-ng23 cache=135: For information about how comorbidities, contraindications and medical history might affect management choices, see taking medical history into account before o

SUMMARY claims=1278 A=0 B=2 C=64
```

### 2c. Findings and treatment

- Check A: 0 hits.
- Check B: 2 hits (alcohol poisoning alc-c1-definition; frozen shoulder fro-c1-definition). Both limitations say "no second authority is cited". The first pattern matched the words "second authority" inside a negation, so these are false positives. The pattern was changed to `(?<!no )Second authority`, which excludes negated phrases. The rerun shows 0 hits. The two claims were not changed.
- Check C: 64 sentence hits across 40 (record, claim) pairs. Each hit was a coverage claim ("Not covered by the sources read for this record: ...") whose limitation said the listed topics "were not stated in the sources read". A cited cached source does mention at least one of those topics in some sentences (for example NICE NG198 "Not for use during pregnancy"; the NHS herbal page "Herbal medicines are not recommended for children"; the NG51 page naming NG255 for pregnant people). The claims were reworded, and no source was added or removed. The new wording states the record's own scope only:
  - text: "Not covered by the sources read for this record:" becomes "Not written as claims in this record:"; similar change for the three non-template claims (ida-c4-coverage, sep-c7-coverage, men-c10-coverage).
  - limitation: "The listed topics were not stated in the sources read, so this record does not assert them." becomes "This record writes no claim on the listed topics; where a cited source mentions one of them in passing, that mention is not recorded here as a claim."
  - GRADING: "(coverage statement recording that the sources read do not state the topic)" becomes "(coverage statement recording the scope of this record's claims)".
  - ida-c4-coverage: the title refers to children and adolescents in general, and the abstract excludes children with underlying conditions; the limitation now records both.
  - sep-c7-coverage: the limitation now says the NG51 page names NG255 for pregnant or recently pregnant people and that NG255 was not read.
- Limit of this fix, stated plainly: check C now passes because these claims no longer say the sources lack the topic. The mentions in the cited pages are not new claims and were not checked for clinical content. Turning any of them into a claim would need retrieval and reading of the sentence in context, and was not done here.

### 2d. Fix script (scratchpad/lead/fix_c.py), keyed by file and claim id from check C

```python
"""Fix Check C hits: coverage claims whose wording said the cited sources do not state a topic
that a cited cached source does mention. Claims are reworded to state only this record's scope.
Keyed by (record file, claim id) taken from contra_out.txt, check C lines."""
import json, re, sys
ROOT = "/home/user/universal-health-1/research/records/"
hits = set()
for line in open(sys.argv[1], encoding="utf-8"):
    m = re.match(r"\s+- (\S+\.json) (\S+) \[", line)
    if m:
        hits.add((m.group(1), m.group(2)))
print("check C (file, claim) pairs:", len(hits))
EXTRA = {
 "ida-c4-coverage": {
   "text": [("are not covered by the abstract text read.",
             "are not written as claims in this record; the abstract text read excludes children with underlying conditions.")],
   "lim": [("Coverage statement: the abstract read excludes these groups or does not address them.",
            "Coverage statement: the abstract read excludes these groups or does not address them. The title refers to children and adolescents in general; that title wording is not recorded as a claim.")]},
 "sep-c7-coverage": {
   "text": [("are not covered by the sentences read for this record",
             "are not written as claims in this record")],
   "lim": [("Replacement statement read on the NG51 guidance page (https://www.nice.org.uk/guidance/ng51).",
            "Replacement statement read on the NG51 guidance page (https://www.nice.org.uk/guidance/ng51). That page names NG255 for pregnant or recently pregnant people; NG255 was not read.")]},
 "men-c10-coverage": {
   "text": [("are not covered by the sentences read",
             "are not written as claims in this record")],
   "lim": []},
}
GENERIC_TEXT = [("Not covered by the sources read for this record:", "Not written as claims in this record:")]
GENERIC_LIM = [("The listed topics were not stated in the sources read, so this record does not assert them.",
                "This record writes no claim on the listed topics; where a cited source mentions one of them in passing, that mention is not recorded here as a claim."),
               ("(coverage statement recording that the sources read do not state the topic)",
                "(coverage statement recording the scope of this record's claims)")]
changed = 0
by_file = {}
for rel, cid in sorted(hits):
    by_file.setdefault(rel, set()).add(cid)
for rel, cids in by_file.items():
    path = ROOT + rel
    d = json.load(open(path, encoding="utf-8"))
    for c in d["claims"]:
        if c["id"] not in cids:
            continue
        ex = EXTRA.get(c["id"], {"text": [], "lim": []})
        before = (c["text"], c["limitations"])
        for old, new in GENERIC_TEXT + ex["text"]:
            if old in c["text"]:
                assert c["text"].count(old) == 1, (rel, cid, old)
                c["text"] = c["text"].replace(old, new)
        for old, new in GENERIC_LIM + ex["lim"]:
            if old in c["limitations"]:
                assert c["limitations"].count(old) == 1, (rel, cid, old)
                c["limitations"] = c["limitations"].replace(old, new)
        if (c["text"], c["limitations"]) != before:
            changed += 1
        print(f"{rel} {cid}: text={'changed' if c['text'] != before[0] else 'same'} lim={'changed' if c['limitations'] != before[1] else 'same'}")
    open(path, "w", encoding="utf-8").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
print("claims changed:", changed)
```

### 2e. Final run output (after fixes; file scratchpad/lead/contra_out2.txt)

```
CHECKS over claims: 1278

== A title-only vs abstract-only: 0 hit(s)

== B source-count contradictions: 0 hit(s)

== C not-covered vs cited source states field: 0 hit(s)

SUMMARY claims=1278 A=0 B=0 C=0
```

## 3. Checks after the fixes

- Validator (structural, run from a copy of research/records): Records inspected: 210, exit 0.
- Claim checker (check_claims.py): SUMMARY claims checked=1278 claims with hits=0.
