# Kit evaluation: /home/user/kit-5.3 (branch personal, HEAD 07d7f13)

Scope: evaluation only. The kit is not adopted wholesale. No kit file is copied into this repository. Concepts are adapted and recorded here. Owner decisions are listed as [!].

## 1. Licence

- Result: UNKNOWN.
- Evidence: /home/user/kit-5.3 has no LICENSE, COPYING or NOTICE file at the root (checked this session). The only "licence" words in docs/PERSONAL_EXE_RULES.md (lines 79, 80, 124, 174, 247) and docs/FOUR_LAWS_PROCEDURES.md (line 113) are about software licence checks and legal-risk rules. None is a grant of reuse.
- Consequence: no kit file is reused or copied. Any reuse needs the owner's written licence.
- [!] Owner states the licence in writing. recommendation: until then treat the kit as all rights reserved and keep adapted concepts as independently written text.

## 2. Suitability for this repository

- Repository purpose: a medical knowledge repository with a governance branch that calls itself public (future/medical-governance governance/README.md).
- Kit purpose: a personal workflow kit for personal apps, with a rule set for evidence and checkpoints (AGENTS.md says a store or customer app means the wrong kit).
- Verdict: partially suitable. The evidence-discipline and checkpoint rules fit. The Windows, Z: and FM-connected parts do not fit the repository and the LOCAL_ONLY mode.
- [!] Kit edition for a public repository. recommendation: the owner confirms the personal kit or chooses another edition (OWNER_QUESTIONS item 1). The worker does not decide.

## 3. Privacy review

- The kit's data modes are LOCAL_ONLY, FM_CONNECTED and FM_REQUIRED (DATA_MODES.md). The repository is LOCAL_ONLY by owner-silent default (state.json data_mode_basis).
- Kit paths reference Z: (backup target, unreachable this session) and C:. Any Windows path in an adopted script is a privacy and portability risk. None is adopted.
- FM and Qdrant references: none may run while LOCAL_ONLY holds. Not installed.
- Personal data: the kit's diary records session content. The repository diary (.futureai/diary) holds session metadata; owner to confirm it may be committed to a public branch ([!] item in .futureai/DECISIONS_AND_BLOCKED.md, "Diary commit").

## 4. Audience

- Intended readers of the repository: patients, carers, clinicians and reviewers. The kit's audience is the owner. The kit's rules must not leak their internal labels into patient-facing text.

## 5. Components

| Component | Kit location | Decision | Reason |
|---|---|---|---|
| Four Laws (evidence discipline, not ranked) | FOUR_LAWS.md, FOUR_LAWS_PROCEDURES.md | Adapt as evidence discipline; text written independently | Useful for source-first claims; not copied verbatim (licence unknown) |
| Banned completion phrases | COMPLETION_FRAUD_PREVENTION.md | Adapt; the list is applied to every deliverable | Prevents unsupported completion claims |
| Confidence bands (VERIFIED 0.90-1.00, PROBABLE 0.70-0.89, UNCERTAIN 0.40-0.69, CONTESTED 0.01-0.39) | CHECKPOINT or 99_PERCENT_ACCURACY | Do not adopt numeric bands in patient content | Bare percentages are banned in this repository's content (lead instruction); band labels may be used in internal notes only, as text labels |
| Checkpoint order (VERIFY, PUSH, DIARY, UPDATE RECORDS, PUSH RECORDS, BACKUP, REPORT) | CHECKPOINT.md | Adapt the order for this branch | Useful; BACKUP step blocked (Z: unreachable) |
| Diary (diary-append.js, diary-check.js) | scripts/ | Adapt the concept; scripts not copied | Scripts reference kit paths; repository diary written by the worker with the same fields |
| Stop gate (MAX_BLOCKS=3), continue-all-work (MAX_STALLED=12) | hooks, skills | Not adopted | Hook installation not authorised; behaviour replicated as work_queue.md |
| PowerShell deploy script (deploy_personal_kit.ps1) | kit root | Incompatible | PowerShell absent; Windows-only |
| install-hooks.cjs, githooks/, hooks/ | kit | Not adopted | Installs into the project; not authorised |
| kit-sync.js and backup to Z: | scripts | Not adopted | Z: unreachable; plain git push authorised by lead instead |
| Data modes FM_CONNECTED / FM_REQUIRED | DATA_MODES.md | Incompatible with LOCAL_ONLY | Not used |
| .claude/ settings and skills | kit | Not adopted | Session configuration is not the repository's |

## 6. Incompatibilities (summary)

1. Windows and PowerShell paths (deploy script, Z: backup).
2. Hooks that install into a project (not authorised).
3. FM and Qdrant modes (LOCAL_ONLY repository).
4. Numeric confidence bands in patient-facing text.
5. The kit's personal-app scope (AGENTS.md) versus a public medical reference.

## 7. Open items

- [!] Licence (section 1).
- [!] Kit edition for public use (section 2).
- [!] Diary commit to a public branch (section 3).
