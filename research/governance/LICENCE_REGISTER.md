# Licence register (agent A, read 2026-12-04)

Purpose: replace the UNVERIFIED licence field in the committed records with what the issuer's own terms say, and flag any term that restricts redistribution or commercial use. Every entry below was read from the issuer's page on the date shown. Where a page could not be read, the entry says UNVERIFIED and gives the error. Quotes are at most 25 words. This register is not legal advice. Any restriction is a legal question for the owner (OWNER_QUESTIONS 17 to 19; CRQ-053 and CRQ-054).

This repository is public. Anything it redistributes is subject to each term below.

## 1. Issuers cited in the committed records (50-record table; current counts in section 6: 170 records, 346 source entries)

| Issuer (records) | Source entries | Page read (HTTP, date) | Quoted term (short) | Reuse permitted | Condition | Meaning for this public repo |
|---|---|---|---|---|---|---|
| NHS England (nhs.uk) | 42 | https://www.nhs.uk/our-policies/terms-and-conditions/ (200, 2026-12-04, section 3.3) | "released free-of-charge under the current version of the Open Government Licence" | Copying, adapting and commercial use, under the OGL | Attribution: "Information from the NHS website" plus "as at DDMMYY" if not refreshed (section 3.6); attribution for every use; NHS website footer shows Crown copyright; stock-site images excluded | Permitted with attribution. Records must name the NHS website and a date. Images are not used. |
| MedlinePlus (NLM) | 33 | https://medlineplus.gov/about/using/usingcontent/ (200, 2026-12-04) | "Some of the content on MedlinePlus is in the public domain (not copyrighted)" | Health-topic summaries and the listed areas: public domain; "You may reproduce, redistribute, and link freely to non-copyrighted content" | Labelled copyrighted content (for example A.D.A.M. Medical Encyclopedia, drug monographs, natural medicines monographs, some images) is not public domain; "NLM licenses this material specifically for use on MedlinePlus" | Records use summary sections (locators say so). Public domain for those. Any claim drawn from labelled copyrighted content would need its own licence. None found in the locators (searched for ADAM, encyclopedia, monograph: none). |
| World Health Organization (who.int) | 26 (21 plus 5 with a second spelling of the issuer) | https://www.who.int/about/policies/publishing/copyright (200, 2026-12-04); https://www.who.int/about/policies/copyright-notice (200, 2026-12-04); fact-sheet footer, diabetes page (200, 2026-12-04) | Copyright notice: "may be reviewed, reproduced or translated for research or private study but not for sale or for use in conjunction with commercial purposes" | Under CC BY-NC-SA 3.0 IGO for materials issued under that licence (publishing copyright page): "Permission from WHO is not required for the use of WHO materials issued under the Creative Commons Attribution-NonCommercial-ShareAlike 3.0" | Website notice: "require explicit, prior authorization in writing" for substantial reproduction or non-educational use. CC BY-NC-SA: non-commercial only; adaptations under the same or similar licence; WHO must be acknowledged | RESTRICTION. Fact-sheet pages carry "© 2026 WHO" and the website notice; no page read states that a fact sheet is issued under CC BY-NC-SA 3.0 IGO. So the CC licence status of each WHO fact sheet is UNVERIFIED. Until the owner decides, treat WHO-sourced content as non-commercial, attributed, and not for substantial reproduction. Legal decision: CRQ-053, OWNER_QUESTIONS 17. |
| PubMed / NCBI abstracts (journal publishers) | 14 (one per PMID) | https://www.ncbi.nlm.nih.gov/home/about/policies/ (200, 2026-12-04); per-article copyright field via E-utilities efetch (2026-12-04) | NCBI: "All persons reproducing, redistributing, or making commercial use of this information are expected to adhere to the terms and conditions asserted by the copyright holder." | Per article; NCBI itself is not the licensor of journal abstracts | The efetch record has a copyright field for 6 of 14 PMIDs (examples: "Copyright © 2017 The American Pain Society. Published by Elsevier Inc. All rights reserved."; "© 2019 The Authors. British Journal of Pharmacology published by John Wiley & Sons Ltd"). It has none for 8 (22965186, 24642205, 36501010, 19017911, 26058281, 20720265, 15846605, 15684231). Journal reuse terms not read | RESTRICTION (publisher copyright). Records paraphrase and quote only short phrases. Redistribution beyond fair use needs the publisher's permission. Legal decision: CRQ-054, OWNER_QUESTIONS 18. |

Public-domain statement by NCBI for its own web pages (read): "Public domain information on the National Library of Medicine (NLM) Web pages may be freely distributed and copied."

## 2. Issuers not cited in the committed records (read for completeness; not used by any record)

| Issuer | Page read (HTTP, date) | Quoted term (short) | Status |
|---|---|---|---|
| NICE | https://www.nice.org.uk/reusing-our-content/nice-uk-open-content-licence (200, 2026-12-04) | "You can reuse NICE content free of charge in your publications, products, services and systems" | Open licence for the UK only. Amendment of recommendations not permitted. Attribution and disclaimer required. Not cited in records; cited only in SAFETY_AUDIT (S-13). |
| CDC | https://www.cdc.gov/Other/policies.html (200, 2026-12-04) | Page read; reuse sentence not extracted by the reader | UNVERIFIED for reuse terms. Not cited in records. |
| ACOG | https://www.acog.org/legal/terms-of-use/ (200, 2026-12-04) | "You may use the ACOG Web sites and ACOG Content ... for your noncommercial personal use and for no other purpose." | Restricts commercial use and derivative works without consent. Not cited in records. |
| AAD (American Academy of Dermatology) | https://www.aad.org/terms-use (200, 2026-12-04) | "Academy Content ... is owned by the Academy or its licensors" | Reprint and reuse only for personal, noncommercial use with its copyright notice; incorporation into any AI learning model without attribution is restricted. Not cited in records. |
| FDA | https://www.fda.gov/about-fda/about-website/website-policies (200, 2026-12-04) | "the contents of the FDA website ... are not copyrighted. They are in the public domain" | Public domain unless otherwise noted. Not cited in records (cited in CITATION_VALIDATION only). |
| AAP (HealthyChildren) | Homepage read (200); terms page not located from the homepage; https://www.healthychildren.org/English/Pages/Terms-and-Conditions.aspx returned 404 | not read | UNVERIFIED. Not cited in records. |
| DailyMed (NLM) | Homepage read (200); linked copyright page https://www.nlm.nih.gov/copyright.html returned HTTP 000 from this session | MedlinePlus usingcontent page (read): "Works produced by the federal government are not copyrighted under U.S. law" | UNVERIFIED for DailyMed-specific text. Not cited in records. |
| MHLW (Japan) | Homepage read (200); no terms page located | not read | UNVERIFIED. Not cited in records. |

## 3. What agent B must change (A-B.4)

Applied by agent B (commit 2916795): no licence field now starts with UNVERIFIED. At e01d7c4, 116 licence fields still state an unverified status (WHO 76, NCBI 35, CDC 4, AAP 1); see section 6. Replace the license field by issuer:

- NHS England: "NHS website terms section 3.3 (read 2026-12-04): released under the current Open Government Licence; attribution 'Information from the NHS website' with date (section 3.6)."
- MedlinePlus: "MedlinePlus copyright page (read 2026-12-04): health-topic summaries are public domain; labelled copyrighted content not used."
- WHO: "WHO copyright notice (read 2026-12-04): reproduction of substantial portions or non-educational use needs "explicit, prior authorization" (WHO copyright-notice page, read 2026-12-04); CC BY-NC-SA 3.0 IGO status of this fact sheet UNVERIFIED; treat as non-commercial pending owner decision."
- PubMed: "NCBI policy (read 2026-12-04) and article copyright field (read for this PMID where stated); journal reuse terms UNVERIFIED."

Where the efetch record has no copyright field (8 PMIDs listed in section 1), keep "journal reuse terms UNVERIFIED".

## 4. Attribution text to add to the repo (for agent B and the owner)

- NHS-sourced content: "Information from the NHS website (nhs.uk), as at [date]. Released under the Open Government Licence."
- MedlinePlus-sourced content: "Source: MedlinePlus, National Library of Medicine, accessed [date]."
- WHO-sourced content: "Source: World Health Organization, [title], accessed [date]. WHO copyright notice applies; not for commercial use or substantial reproduction without permission."

## 5. Restrictions for the owner (not decided here)

1. WHO website and CC BY-NC-SA terms: non-commercial use only, and any adaptation under the same licence (CRQ-053, OWNER_QUESTIONS 17).
2. Publisher copyright on journal abstracts: reuse beyond fair use needs permission (CRQ-054, OWNER_QUESTIONS 18).
3. No LICENSE file exists on main, pediatric-health, womens-health, future/medical-governance, or in /home/user/kit-5.3 (checked 2026-12-04). The repository has no declared licence for its own content (OWNER_QUESTIONS 19; UR-03; LEGAL_RISK_REGISTER).

## 6. Integration update, 2026-12-04 (193 records, 391 source entries at branch head e01d7c4)

Counts by domain (source entries): www.nhs.uk 127; www.nice.org.uk 94; www.who.int 76; medlineplus.gov 54; pubmed.ncbi.nlm.nih.gov 35; www.cdc.gov 4; www.healthychildren.org (AAP) 1. Unique URLs: 372, all HTTP 200 on 2026-12-04 (CITATION_VALIDATION section 9). Licence fields that state an unverified status: 116 (WHO 76, NCBI 35, CDC 4, AAP 1), counting "UNVERIFIED" and "NOT VERIFIED".

| Issuer | Terms page read 2026-12-04 (HTTP) | Verified wording (25 words or fewer) | Reuse on this public repository | Condition |
|---|---|---|---|---|
| NHS England (103) | https://www.nhs.uk/our-policies/terms-and-conditions/ (200) | section 3.3: "released free-of-charge under the current version of the Open Government Licence" | Yes, under the OGL | Attribute: "Information from the NHS website", with "as at DDMMYY" if the copy is not refreshed every 7 days. |
| NICE (94) | https://www.nice.org.uk/reusing-our-content/nice-uk-open-content-licence (200, retried after a 504) | "You can reuse NICE content free of charge in your publications, products, services and systems" and "make it available to users within the United Kingdom under our UK Open content licence" | Limited. The licence is for use within the UK. Clause 8: "Amend or adapt the wording or structure of any published individual NICE guidance recommendations, quality statements or substantial algorithms" is not permitted; these "should be reproduced as originally published". | Records that quote NICE recommendations must keep the wording; a summary that paraphrases is a different question for the owner's counsel. Global public use is outside the licence's stated territory. |
| WHO (76) | https://www.who.int/about/policies/publishing/copyright (200); https://www.who.int/about/policies/copyright-notice (200) | Copyright page: "all publications published by WHO CC BY-NC-SA 3.0 IGO"; notice: "any use other than for educational or other non-commercial purposes, require explicit, prior authorization" | Non-commercial only, and substantial reproduction needs explicit prior authorisation. The IGO status of each fact sheet is not verified (the copyright page covers publications, not necessarily web fact sheets). | Owner decision (OWNER_QUESTIONS 17; CRQ-053). |
| MedlinePlus / NLM (38) | https://medlineplus.gov/about/using/usingcontent/ (200) | "Some of the content on MedlinePlus is in the public domain (not copyrighted)" (verified in the 50-record run) | Public domain for health-topic summaries; labelled copyrighted content is excluded. | Keep the MedlinePlus label per entry; a per-entry check for copyrighted content is still needed. |
| PubMed / NCBI (35) | https://www.ncbi.nlm.nih.gov/home/about/policies/ (200) | "All persons reproducing, redistributing, or making commercial use of this information are expected to adhere to the terms and conditions asserted by the copyright holder." | Abstract text belongs to the publisher unless the article says otherwise. Journal reuse is UNVERIFIED for these entries (OWNER_QUESTIONS 18; CRQ-054). | Owner decision. |
| CDC (4) | https://www.cdc.gov/other/policies.html (200, no reuse statement); https://www.cdc.gov/other/copyright.html (404) | none | NOT VERIFIED. | Four entries (med-ovarian-cancer, med-childhood-immunisation-schedules, med-contraception-overview, med-pregnancy-care-overview). Either find the reuse term or remove the entries. |
| AAP / HealthyChildren (1) | https://www.healthychildren.org/English/Pages/default.aspx (200) links to a Terms of Use page; https://www.healthychildren.org/English/Pages/Terms-and-Conditions.aspx (404) | none | NOT VERIFIED. | One entry (med-infant-safe-sleep). Find the terms or remove the entry. |

Record-text correction for agent B (B-LIC): the WHO licence fields still say "prior written authorisation"; the WHO page says "explicit, prior authorization". Change the wording in the 75 WHO entries. Not changed by agent A (records are agent B's files).
