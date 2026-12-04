#!/usr/bin/env python3
"""Check (default) or regenerate (--write) state.json from the repository itself.

Counts come from research/records/**/*.json, git ls-remote and git merge-base.
Exit 0 when state.json agrees with the files; exit 1 with a list of mismatches otherwise.
This script lives outside research/records/ and does not edit records.
"""
import glob
import json
import os
import subprocess
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "state.json")
RESEARCH_BRANCH = "ccr-8ffb3a5e-1spkyk"
WATCHED = {
    "main": "refs/heads/main",
    "pediatric-health": "refs/heads/pediatric-health",
    "womens-health": "refs/heads/womens-health",
    "future/medical-governance": "refs/heads/future/medical-governance",
    "research": f"refs/heads/{RESEARCH_BRANCH}",
}



def record_files(root):
    """Committed record files (git ls-files, so uncommitted work is not counted); falls back to the working tree outside git."""
    import subprocess
    try:
        out = subprocess.run(["git", "-C", root, "ls-files", "--", "research/records"], capture_output=True, text=True, check=True).stdout.split()
        return sorted(os.path.join(root, p) for p in out if p.endswith(".json"))
    except Exception:
        return sorted(glob.glob(os.path.join(root, "research", "records", "**", "*.json"), recursive=True))


def git(*args):
    return subprocess.run(["git", "-C", ROOT, *args], capture_output=True, text=True).stdout.strip()


def computed():
    recs = []
    for f in record_files(ROOT):
        with open(f, encoding="utf-8") as fh:
            recs.append((os.path.relpath(f, ROOT), json.load(fh)))
    claims = 0
    ev = Counter()
    urls = set()
    single_source = 0
    for _, r in recs:
        for c in r["claims"]:
            claims += 1
            ev[c["evidence"]] += 1
            if len(c["source_ids"]) == 1:
                single_source += 1
        for s in r["sources"]:
            urls.add(s["url"])
    folders = sorted({os.path.basename(os.path.dirname(p)) for p, _ in recs})
    heads = {}
    for name, ref in WATCHED.items():
        out = git("ls-remote", "origin", ref)
        heads[name] = out.split()[0] if out else None
    local_research = git("rev-parse", "HEAD")
    return {
        "records_committed": len(recs),
        "claims_committed": claims,
        "sources_unique_urls": len(urls),
        "single_source_claims": single_source,
        "evidence_values": dict(sorted(ev.items())),
        "record_folders": len(folders),
        "branch_heads_remote": heads,
        "research_local_head_at_check": local_research,
    }


def check(state, truth):
    bad = []
    for k in ["records_committed", "claims_committed", "sources_unique_urls", "single_source_claims", "record_folders"]:
        if state.get(k) != truth[k]:
            bad.append(f"{k}: state={state.get(k)} files={truth[k]}")
    if state.get("evidence_values") != truth["evidence_values"]:
        bad.append(f"evidence_values: state={state.get('evidence_values')} files={truth['evidence_values']}")
    recorded = state.get("branch_heads_recorded", {})
    for name, sha in recorded.items():
        remote = truth["branch_heads_remote"].get(name)
        if not remote:
            bad.append(f"branch {name}: not found on origin")
            continue
        ok = subprocess.run(["git", "-C", ROOT, "merge-base", "--is-ancestor", sha, remote]).returncode == 0
        if not ok:
            bad.append(f"branch {name}: recorded {sha[:10]} is not an ancestor of origin head {remote[:10]}")
    if set(recorded) != set(WATCHED):
        bad.append(f"branch_heads_recorded keys {sorted(recorded)} != {sorted(WATCHED)}")
    return bad


def _existing_coverage():
    """Coverage block is written by tools/coverage_measure.py; keep it when this file regenerates state.json."""
    try:
        with open(STATE, encoding="utf-8") as fh:
            return json.load(fh).get("coverage_measured")
    except (OSError, ValueError):
        return None


def narrative(truth):
    return {
        "project": "universal-health-1 (Universal Medical Knowledge Repository)",
        "owner": "Isko",
        "data_mode": "LOCAL_ONLY",
        "current_phase": "Phase 4 and Phase 6 open until agent B applies A-B.3; Phase 7 in progress",
        "research_branch": RESEARCH_BRANCH,
        "schema_source": "origin/future/medical-governance schemas/medical-record.schema.json (not adopted into this branch)",
        "schema_adopted": False,
        "records_committed": truth["records_committed"],
        "claims_committed": truth["claims_committed"],
        "sources_unique_urls": truth["sources_unique_urls"],
        "single_source_claims": truth["single_source_claims"],
        "record_folders": truth["record_folders"],
        "evidence_values": truth["evidence_values"],
        "branch_heads_recorded": {k: v for k, v in truth["branch_heads_remote"].items()},
        "clinical_reviewers_assigned": 0,
        "licence_status": "all source licence fields UNVERIFIED in committed records; LICENCE_REGISTER.md gives issuer terms (A-B.4 pending)",
        "coverage_measured": _existing_coverage(),
        "icd11": "PARTIAL, EXTERNALLY BLOCKED: four chapter names from WHO pages; full list not retrieved (D-029, D-021)",
        "check_command": "python3 tools/state_check.py",
        "next_action": "agent B: apply A-B.3 (grading lines), A-B.4 (licence terms), A-B.5 (source plan); agent A: rerun tools/state_check.py and the count check after each B commit",
    }


def main():
    truth = computed()
    if "--write" in sys.argv:
        state = narrative(truth)
        # Heads recorded at write time must be ancestors of the remote heads at check time.
        # Recording the head at the moment of writing is therefore stored as the remote head read now.
        with open(STATE, "w", encoding="utf-8") as fh:
            json.dump(state, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print("wrote", STATE)
        return 0
    with open(STATE, encoding="utf-8") as fh:
        state = json.load(fh)
    bad = check(state, truth)
    print(json.dumps({k: truth[k] for k in ["records_committed", "claims_committed", "sources_unique_urls", "single_source_claims", "record_folders"]}, indent=1))
    print("evidence_values:", truth["evidence_values"])
    for name, sha in truth["branch_heads_remote"].items():
        print(f"origin {name}: {sha}")
    if bad:
        print("MISMATCH:")
        for b in bad:
            print("  -", b)
        return 1
    print("state.json agrees with records and branch heads: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
