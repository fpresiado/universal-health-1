# BIBLE - Universal Medical Knowledge Repository

Pure technical record of the environment, commands, what worked and what did not. Never record secrets: the GitHub login is held by the container's gh/git credentials and is not written here.

## 1. Machine and tools (from command output, 2026-12-03)

| Item | Value | Evidence |
|---|---|---|
| OS | Ubuntu 24.04.5 LTS, x86_64 | /etc/os-release |
| Kernel | Linux 6.18.44-fc-v1157 | uname -a |
| git | 2.43.0 | git --version |
| node | v22.23.5 | node -v |
| python3 | 3.13.18 | python3 --version |
| gh | 2.89.0 | gh --version |
| Z: drive | absent (`ls /Z:` -> No such file or directory) | command output |
| PowerShell | absent (`command -v pwsh powershell` printed nothing) | command output |
| Kit | /home/user/kit-5.3, branch personal, HEAD 07d7f13 | git log -1 |

## 2. Repository

- Remote: https://github.com/fpresiado/universal-health-1 (origin)
- Remote heads (git ls-remote origin): main f5fe7eb; future/medical-governance f65003b (fetched); pediatric-health 5ca8ade (fetched); womens-health 46d24c2 (fetched).
- Research branch: ccr-8ffb3a5e-1spkyk (local HEAD at start: f5fe7eb). Not present on origin before the first push of this phase.
- Local git identity: Claude <noreply@anthropic.com> (from git config, unchanged).

## 3. Commands that worked

- `git fetch origin <branch>` (one branch at a time, by name): worked for future/medical-governance, womens-health, pediatric-health.
- `git show origin/<branch>:<path>` and `git ls-tree -r --long origin/<branch>`: worked; used to read every file on the three branches without checking them out.
- `git ls-remote origin`: worked. Note: an earlier call with `--heads` did not list future/medical-governance, while the plain call did. Both outputs are recorded in PHASE1_FINDINGS.md.
- `gh api repos/fpresiado/universal-health-1/branches` and `git/trees/<branch>?recursive=1`: worked (read only). Trees were not truncated (truncated = false).
- `gh api repos/.../contents/<path>?ref=<branch>`: worked.
- `node /home/user/kit-5.3/scripts/diary-append.js` run from the project root with the absolute path: used for diary events (see .futureai/diary/sessions/).

## 4. Things that did not work (exact errors)

- WebFetch https://icd.who.int/browse/2024-01/mms/en failed with: `getaddrinfo ENOTFOUND icd.who.int`. The session's network does not resolve this host. ICD-11 chapters could not be fetched. The checklist therefore marks ICD-11 items PROPOSED-UNSOURCED. Fix: icd.who.int must be allowed in the session's network settings. Not retried.
- `ls /Z:`, `ls /z:`, `ls /mnt/z`, `ls /mnt/Z`: all "No such file or directory". No Z: backup is possible.
- The kit scripts were NOT copied into the repository. `node .claude/kit-scripts/...` paths do not exist in the project; the absolute kit path is used instead.
- An early `git ls-remote --heads origin` listing omitted future/medical-governance; the later full listing included it. Recorded as an unexplained discrepancy.
- Between two reads, the future/medical-governance head moved from 5700c41 (read by API during the exam) to f65003b (fetch). Recorded in PHASE1_FINDINGS.md.

## 5. Files and sizes

Branch file counts (from `git ls-tree -r`): womens-health 17 blobs, pediatric-health 39 blobs, future/medical-governance 10 blobs. Every file was read as content in the audit, except the very large files listed in research/audit/PHASE1_INVENTORY.md under "scope of reading", which were read by structure and by a scan of dose, threshold and timing lines.

## 6. Verification evidence for this phase

- Every branch head was read back with git ls-remote after the fetch (see sections 2 and 4).
- Any internal link or required-field check run on the research files is recorded in DEVELOPER_NOTES.md with the real output or UNAVAILABLE.
- No test or build tool exists in this repository. Phase 1 has no code tests.

## 7. Never record here

Passwords, tokens, keys or any patient-identifiable information (governance/RELEASE.md: no patient data in this repository).
