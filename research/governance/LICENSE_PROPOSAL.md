# Licence proposal for the repository (agent A, 2026-12-04, for the owner)

Status: DRAFT options for the owner. Not a legal opinion. The worker does not choose a licence. No LICENSE file has been added to the repository root (LR-04 remains open). The facts below were checked on 2026-12-04; the terms pages are in LICENCE_REGISTER.md section 6 and CITATION_VALIDATION.md section 9.

## 1. The facts that limit the choice

- The repository has no LICENSE or COPYING file on any branch checked (LEGAL_RISK_REGISTER LR-04).
- Visibility is unknown from this session (LR-10). The licence matters more if the repository is public.
- The 170 committed records are drafts derived from third-party pages. Their text is not the owner's to relicense. Each source sets its own terms (LICENCE_REGISTER section 6):
  - NHS (103 source entries): Open Government Licence with attribution ("Information from the NHS website", with a date).
  - NICE (94 entries): UK Open content licence. Use within the United Kingdom. Recommendation wording may not be amended; it must be reproduced as published.
  - WHO (75 entries): non-commercial use; explicit prior authorisation for substantial reproduction. The IGO status of each fact sheet is UNVERIFIED.
  - MedlinePlus (38 entries): summaries are public domain; labelled copyrighted content is excluded.
  - PubMed (35 entries): abstract text is publisher copyright unless stated otherwise; reuse UNVERIFIED for these entries.
  - CDC (1 entry): reuse UNVERIFIED.
- The kit files (KIT_EVALUATION.md) have no licence (UNKNOWN). They are not adopted, so they do not affect the choice.

## 2. Options

Option A. No licence for the whole repository (all rights reserved) until the owner decides.
- Effect: the default under copyright law. Nobody may copy or reuse the content without permission, which is the safe position while the source terms are unresolved.
- Cost: not open source; the tools in tools/ cannot be reused by others.

Option B. Licence the code and tools only (for example MIT or Apache-2.0, owner's choice). Keep all content under "all rights reserved", with a notice that third-party text is bound by the terms of its source (listed per record).
- Effect: tools are reusable; content is not. This avoids putting NICE and WHO text under an open licence.
- Needs: a decision on whether tools/*.py are in scope, and a check that the scripts do not contain third-party text.

Option C. An open licence for the owner's own prose (governance documents, README_PROPOSED) and no licence on the records.
- Effect: the owner's own writing can be reused. The records stay restricted.
- Needs: a decision on which files count as the owner's prose. Records are derived from sources, so they are excluded.

Option D. An open content licence for the records (for example CC BY-SA or CC BY-NC-SA).
- Not recommended on the current facts. It conflicts with NICE (no amendment of recommendation wording; UK-only use) and with WHO (non-commercial use, explicit prior authorisation). It would also license verbatim abstract text that belongs to publishers. It would require removing or rewriting those passages record by record first.

Option E. Keep the repository private and defer the licence (only if LR-10 shows it is private).
- Effect: the licence question does not reach third parties yet. It must be decided before any public release.

The worker's position (not a decision): Option A now, or Option B if the owner wants the tools reusable. Option D is not supported by the source terms as read.

## 3. Questions only the owner (and, where marked, a lawyer) can answer

1. Is the repository public or private? (LR-10. This decides whether any option matters now.)
2. Which option (A, B, C, D or E) applies to the code and tools, and which licence name is wanted for tools?
3. Which option applies to the owner's own prose? Are the governance files part of that prose?
4. If the repository is public, will the owner remove or rewrite NICE recommendation wording and WHO substantial reproductions before public release? (Lawyer.)
5. Is the NICE territory limit (use within the UK) acceptable for a repository that is visible worldwide? (Lawyer.)
6. Are verbatim journal abstracts to be removed, and replaced with a citation and a paraphrase? (CRQ-054; OWNER_QUESTIONS 18.)
7. Which reuse term applies to the single CDC entry, or should the entry be removed? (LICENCE_REGISTER section 6.)
8. Who keeps the attribution lines current (the NHS attribution needs a date), and how often?
9. Is the GuardianNest name used in the pediatric-health branch licensed or owned (LR-06; OWNER_QUESTIONS 5)?

## 4. Actions that follow from any option

- Agent B to change the WHO licence wording in the records from "prior written authorisation" to "explicit, prior authorization" (B-LIC; LICENCE_REGISTER section 6).
- No record text is changed by agent A. Records are agent B's files.
- When the owner decides, agent A adds the chosen LICENSE text and a README line, in one commit, on the research branch only (the kit rule: research branch only).
