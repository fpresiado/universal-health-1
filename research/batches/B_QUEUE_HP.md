# B_QUEUE_HP: harmful-practices retries (lead audit follow-up)

Agent B. Date 2026-12-04. Branch ccr-8ffb3a5e-1spkyk.

## Goal and result

The lead asked for harmful-practices sources to be retried through the NHS, NICE, WHO and MedlinePlus index pages, with each failure recorded. Result: one new record (elder abuse), one second authority added (FGM, NHS page for fgm-c2-age only). Harmful-practices folder now has 4 records (child abuse, female genital mutilation, intimate partner violence, elder abuse). The target of 5 is not reached: no retrieved index offered a fifth topic (forced marriage, honour-based violence and human trafficking were not found on any index that loaded, see the table). This gap is recorded, not closed.

## Retrieval attempts (curl, 2026-12-04, through the agent proxy; HTTP status from curl -w '%{http_code}'; curl exit 0 for all)

| # | URL tried | Result | Used? |
|---|---|---|---|
| 1 | https://www.nhs.uk/conditions/ | HTTP 200 | yes, index search (cache 487, same URL as an earlier cache) |
| 2 | https://www.who.int/news-room/fact-sheets (no trailing slash) | HTTP 404 (failure recorded) | no |
| 3 | https://www.who.int/news-room/fact-sheets/ | HTTP 200 | yes, index search (cache 704) |
| 4 | https://www.nice.org.uk/guidance/published?ngt=Public%20health | HTTP 403 (failure recorded) | no |
| 5 | https://www.nice.org.uk/guidance | HTTP 200 | yes, index (cache 705); not searched further for this topic |
| 6 | https://www.nice.org.uk/guidance/ph50 | HTTP 200 (NICE domestic violence and abuse guidance, PH50) | fetched, not cited |
| 7 | https://medlineplus.gov/healthtopics.html | HTTP 200; no abuse, violence or elder link in the retrieved text | yes, index (cache 703) |
| 8 | https://medlineplus.gov/abuse.html | HTTP 404 (failure recorded) | no |
| 9 | https://medlineplus.gov/childabuse.html | HTTP 200 | already cited by child-abuse record (cache 613) |
| 10 | https://medlineplus.gov/elderabuse.html | HTTP 200 | yes, med-elder-abuse (cache 707) |
| 11 | https://www.nhs.uk/conditions/domestic-abuse/ | HTTP 404 (failure recorded) | no |
| 12 | https://www.nhs.uk/live-well/healthy-body/domestic-violence/ | HTTP 404 (failure recorded) | no |
| 13 | https://www.nhs.uk/conditions/female-genital-mutilation-fgm/ | HTTP 200 | yes, FGM second authority (cache 708) |
| 14 | https://www.who.int/news-room/fact-sheets/detail/abuse-of-older-people | HTTP 200 | yes, med-elder-abuse (cache 706) |
| 15 | https://www.who.int/health-topics/violence-against-women | HTTP 200 | fetched, not cited |
| 16 | https://www.who.int/health-topics/child-maltreatment | HTTP 200 | fetched, not cited |
| 17 | https://www.who.int/news-room/fact-sheets/detail/child-maltreatment | HTTP 200 | fetched, not cited (child-abuse record not changed) |
| 18 | https://www.who.int/news-room/fact-sheets/detail/violence-against-women | HTTP 200 | fetched, not cited |

Index findings: the NHS conditions index (864 links) has FGM but no forced-marriage, honour-based-violence, trafficking or elder-abuse entry. The WHO fact-sheet index lists "Abuse of older people", "Child maltreatment", "Violence against children", "Violence against women" and "Female genital mutilation". The MedlinePlus health-topic index retrieved had no abuse link.

Fetched but not cited pages (cases 6, 15 to 18) are not recorded as claims, so nothing from them is written into a record.

## Records changed

- research/records/harmful-practices/med-elder-abuse.json (new; 12 claims, 2 sources: src-who-elder-abuse, src-mp-elder-abuse). Two-source claim: ea-c3-types (WHO and MedlinePlus both list types of abuse). Coverage claim ea-c12-coverage. ea-c11-urgent is United States only and flagged for safeguarding review. No dose, threshold or percentage without its denominator is written (the WHO 15.7% figure is written as "1 in 6 people aged 60 years and older").
- research/records/harmful-practices/med-female-genital-mutilation.json: added src-nhs-fgm; fgm-c2-age now cites WHO and NHS (both state the same age range); its single-source limitation is replaced with the two-source statement.

## Checks

Build script: scratchpad/hp/build_hp.py (pasted below).

Validator (structural; run from a copy of research/records): Records inspected: 211, exit 0.
Claim checker: SUMMARY claims checked=1290 claims with hits=0.
Contradiction scan (scratchpad/lead/contra.py): SUMMARY claims=1290 A=0 B=0 C=0.
Fidelity (check_fidelity.py 0.6): SUMMARY claims scored=1290 below 0.6=98. This is 97 at the lead-fix commit plus the new coverage claim (ea-c12-coverage) and the reworded fgm-c2 claim; coverage statements score low by design.

## Remaining gap

Harmful-practices needs a fifth topic. The indexes reached do not offer forced marriage, honour-based violence or human trafficking, so a fifth record needs a source host not yet reached or an owner decision on the topic. Recorded here; not closed by fabrication.

## Build script (scratchpad/hp/build_hp.py)

```python
"""Harmful-practices pass (lead audit follow-up). Caches the pages read, adds the elder abuse record,
and adds the NHS FGM page as a second authority for fgm-c2-age only. Pages read are cached with HTML text extracted."""
import sys, re, html, json, os
Q = "/tmp/claude-0/-home-user-universal-health-1/fb490b95-0ad2-5b94-883b-d81b27f51693/scratchpad"
sys.path.insert(0, Q + "/q")
import lib2, lib3
C = Q + "/cache"; HP = Q + "/hp"
REPO = "/home/user/universal-health-1/research/records/"

def text_of(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    t = re.sub(r"(?is)<(script|style|noscript|svg|header|footer|nav).*?</\1>", " ", t)
    t = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h\d>|</div>", " \n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"[ \t\r\f\v]+", " ", t)

def cache(url, html_file, note):
    urls = [l.rstrip("\n") for l in open(C + "/urls.txt", encoding="utf-8") if l.strip()]
    if url in urls:
        return urls.index(url) + 1
    n = len(urls) + 1
    open(C + "/urls.txt", "a", encoding="utf-8").write(url + "\n")
    open(f"{C}/{n}.txt", "w", encoding="utf-8").write(text_of(HP + "/" + html_file))
    open(C + "/status.tsv", "a", encoding="utf-8").write(f"{n}\t{url}\tok\thttp=200 curl=0 ({note})\t\n")
    return n

c_nhs_idx = cache("https://www.nhs.uk/conditions/", "idx1.html", "NHS conditions index; text extracted for index search")
c_mp_idx = cache("https://medlineplus.gov/healthtopics.html", "idx4.html", "MedlinePlus health-topic index; text extracted for index search")
c_who_idx = cache("https://www.who.int/news-room/fact-sheets/", "idx11.html", "WHO fact-sheet index (trailing slash); text extracted for index search")
c_nice_idx = cache("https://www.nice.org.uk/guidance", "idx17.html", "NICE guidance index; text extracted")
c_who = cache("https://www.who.int/news-room/fact-sheets/detail/abuse-of-older-people", "idx30.html", "WHO fact sheet text extracted")
c_mp = cache("https://medlineplus.gov/elderabuse.html", "idx7.html", "MedlinePlus topic text extracted")
c_nhs_fgm = cache("https://www.nhs.uk/conditions/female-genital-mutilation-fgm/", "idx19.html", "NHS FGM page text extracted")
print("cache numbers: nhs_idx", c_nhs_idx, "mp_idx", c_mp_idx, "who_idx", c_who_idx, "nice_idx", c_nice_idx, "who", c_who, "mp", c_mp, "nhs_fgm", c_nhs_fgm)

SEARCH = (f"Second-authority search on 2026-12-04 for this record's topic: NHS conditions index (https://www.nhs.uk/conditions/, HTTP 200, cache {c_nhs_idx}) "
          "has no elder-abuse or older-people entry; WHO fact-sheet index (https://www.who.int/news-room/fact-sheets/, HTTP 200, cache "
          f"{c_who_idx}) lists the 'Abuse of older people' fact sheet, which is the WHO source for this record; MedlinePlus health-topic index "
          f"(https://medlineplus.gov/healthtopics.html, HTTP 200, cache {c_mp_idx}) has no abuse link in the text retrieved, and the MedlinePlus page "
          "was reached by its own address; NICE guidance index (https://www.nice.org.uk/guidance, HTTP 200, cache "
          f"{c_nice_idx}) was not searched further for this topic; MedlinePlus search blocked (curl exit 56, CONNECT tunnel failed, response 403).")
SINGLE_WHO = " Single source (WHO fact sheet; the search below found no second page stating this claim, and no candidate page was read for it)."
SINGLE_MP = " Single source (MedlinePlus topic summary; the search below found no second page stating this claim, and no candidate page was read for it)."

def claim(cid, text, sids, pop, jur, qual, kind, single=None, extra=""):
    g = {"who": lib2.GR_WHO, "mp": lib3.GR_MP}[kind]
    return {"id": cid, "text": text, "source_ids": sids, "population": pop, "jurisdiction": jur, "evidence": "insufficient",
            "limitations": f"{qual} Not clinically reviewed.{single or ''}{extra} {SEARCH} {g}"}

W = "Global (WHO)"; M = "United States (MedlinePlus)"
claims = [
 claim("ea-c1-definition", "WHO defines abuse of older people, also called elder abuse, as a single or repeated act, or lack of appropriate action, in a relationship of trust that causes harm or distress to an older person.",
       ["src-who-elder-abuse"], "Older people", W, "Definition statement from the WHO fact sheet.", "who", SINGLE_WHO),
 claim("ea-c2-mistreatment", "MedlinePlus says elder abuse is mistreatment of an older person, usually by a caregiver, and can happen within the family or in assisted living facilities or nursing homes.",
       ["src-mp-elder-abuse"], "Older people", M, "Topic summary statement.", "mp", SINGLE_MP),
 claim("ea-c3-types", "WHO and MedlinePlus both list physical, sexual or emotional abuse, and financial abuse, among the types of elder abuse.",
       ["src-who-elder-abuse", "src-mp-elder-abuse"], "Older people", f"{W} and {M}", "Two topic pages state the same types.", "who",
       None, " Two sources: WHO fact sheet and MedlinePlus topic summary. Second source type: MedlinePlus topic summary (patient-information level; no evidence grade on the page read)."),
 claim("ea-c4-prevalence", "WHO cites a 2017 review of 52 studies in 28 countries which estimated that 1 in 6 people aged 60 years and older had experienced some form of abuse in the past year.",
       ["src-who-elder-abuse"], "Older people aged 60 years and older", W, "Prevalence statement with its denominator, as stated on the WHO page.", "who", SINGLE_WHO),
 claim("ea-c5-institutions", "WHO says that in institutional settings such as nursing homes, 2 in 3 staff reported committing some form of abuse in the past year.",
       ["src-who-elder-abuse"], "Older people in institutions", W, "Staff-reported figure as stated on the WHO key facts.", "who", SINGLE_WHO),
 claim("ea-c6-harm", "WHO says abuse of older people can lead to serious physical injuries and long-term psychological consequences, and that the consequences can be especially serious for older people.",
       ["src-who-elder-abuse"], "Older people", W, "Consequences statement from the WHO page.", "who", SINGLE_WHO),
 claim("ea-c7-signs", "MedlinePlus lists possible signs of elder abuse as unexplained bruises, burns and injuries, bed sores, poor hygiene, withdrawal, agitation or depression, and a sudden change in financial situation.",
       ["src-mp-elder-abuse"], "Older people", M, "Signs as listed on the topic summary; not a diagnostic test.", "mp", SINGLE_MP),
 claim("ea-c8-risk", "WHO lists functional dependence or disability, poor physical health, cognitive impairment, poor mental health and low income as individual-level risk factors for becoming a victim of abuse.",
       ["src-who-elder-abuse"], "Older people", W, "Risk factor list as stated on the WHO page.", "who", SINGLE_WHO),
 claim("ea-c9-projection", "WHO projects that the number of victims of abuse of older people will grow to some 320 million by 2050, as the population aged 60 years and older reaches 2 billion.",
       ["src-who-elder-abuse"], "Older people", W, "Projection as stated on the WHO page.", "who", SINGLE_WHO),
 claim("ea-c10-response", "WHO says evidence for the effectiveness of most interventions against abuse of older people is limited at present, and lists caregiver interventions, money management programmes, helplines and emergency shelters, and multi-disciplinary teams as the most promising strategies.",
       ["src-who-elder-abuse"], "Older people", W, "Strategy statement from the WHO page; WHO does not rank the strategies by evidence grade.", "who", SINGLE_WHO),
 claim("ea-c11-urgent", "MedlinePlus advises that if an older person is in urgent danger, the person should call 911 in the United States, and otherwise contact adult protective services.",
       ["src-mp-elder-abuse"], "Older people", "United States only (MedlinePlus)", "United States emergency and reporting route; not applicable to other countries; flagged for safeguarding review.", "mp", SINGLE_MP),
 {"id": "ea-c12-coverage",
  "text": "Not written as claims in this record: UK safeguarding routes; support for people who have been harmed; prevalence by country; research gaps.",
  "source_ids": ["src-who-elder-abuse", "src-mp-elder-abuse"], "population": "Older people", "jurisdiction": "Global (WHO) and United States (MedlinePlus)", "evidence": "insufficient",
  "limitations": "Coverage statement: the WHO fact sheet and the MedlinePlus topic summary set the scope of this record. Not clinically reviewed. " + SEARCH + " GRADING: not applicable (coverage statement recording the scope of this record's claims). Enum value 'insufficient' is the enum fallback; it does not state that the evidence is insufficient."},
]
sources = [
 lib2.src_who("src-who-elder-abuse", "abuse-of-older-people", "Abuse of older people (WHO fact sheet)",
              f"Key facts and main text read 2026-12-04 (cache {c_who}). Listed on the WHO fact-sheet index (cache {c_who_idx}); the same index without a trailing slash returned HTTP 404 on 2026-12-04."),
 lib3.src_mp("src-mp-elder-abuse", "elderabuse.html", "Elder abuse (MedlinePlus)",
             f"Topic summary read 2026-12-04 (cache {c_mp}). Reached by its own address (HTTP 200); the MedlinePlus health-topic index retrieved on the same date had no abuse link."),
]
lib2.write_record("harmful-practices", "elder-abuse", "Elder abuse", sources, claims)

# FGM: NHS page as second authority for fgm-c2-age only
p = REPO + "harmful-practices/med-female-genital-mutilation.json"
d = json.load(open(p, encoding="utf-8"))
assert not any(s["id"] == "src-nhs-fgm" for s in d["sources"])
d["sources"].append(lib2.src_nhs("src-nhs-fgm", "female-genital-mutilation-fgm", "Female genital mutilation (FGM) (NHS)",
    f"Overview read 2026-12-04 (cache {c_nhs_fgm}); the age statement is in the overview section."))
hit = [c for c in d["claims"] if c["id"] == "fgm-c2-age"]
assert len(hit) == 1
c = hit[0]
old_t = "The WHO fact sheet says FGM is mostly carried out on young girls between infancy and age 15."
assert c["text"] == old_t, c["text"]
c["text"] = "The WHO fact sheet and the NHS page both say FGM is mostly or usually carried out on young girls between infancy and age 15."
old_l = "Single source; the record-level search above did not identify a second page that states this claim, and no candidate page was read for it."
assert c["limitations"].count(old_l) == 1, c["limitations"][:300]
c["limitations"] = c["limitations"].replace(old_l, f"Two sources: the WHO fact sheet and the NHS FGM page (read 2026-12-04, cache {c_nhs_fgm}) state the same age range. Second source type: NHS England patient-information page (no evidence grade on the page read).")
c["source_ids"] = ["src-who-fgm", "src-nhs-fgm"]
open(p, "w", encoding="utf-8").write(json.dumps(d, indent=2, ensure_ascii=False) + "\n")
print("FGM record updated: fgm-c2-age now has", c["source_ids"])
```

## Fifth topic: closed (lead instruction, 2026-12-04)

The lead closed the fifth harmful-practices topic. Sources tried for the topics forced marriage, honour-based violence and human trafficking, with each result:

- NHS conditions index https://www.nhs.uk/conditions/ (HTTP 200): no entry for any of the three topics.
- NHS pages https://www.nhs.uk/conditions/domestic-abuse/ (HTTP 404) and https://www.nhs.uk/live-well/healthy-body/domestic-violence/ (HTTP 404): not found at these addresses.
- NICE guidance index https://www.nice.org.uk/guidance (HTTP 200): not searched further for these topics. https://www.nice.org.uk/guidance/published?ngt=Public%20health (HTTP 403).
- WHO fact-sheet index https://www.who.int/news-room/fact-sheets/ (HTTP 200, after HTTP 404 without the trailing slash): no entry for the three topics in the retrieved index.
- WHO topic pages https://www.who.int/health-topics/violence-against-women and https://www.who.int/health-topics/child-maltreatment (both HTTP 200): not used for these topics.
- MedlinePlus health-topic index https://medlineplus.gov/healthtopics.html (HTTP 200): no link for the three topics in the retrieved text. https://medlineplus.gov/abuse.html (HTTP 404).
- MedlinePlus search: blocked (curl exit 56, CONNECT tunnel failed, response 403).

Outcome: harmful-practices stays at 4 records (child abuse, female genital mutilation, intimate partner violence, elder abuse). The fifth topic is closed; no record is written for these three topics.
