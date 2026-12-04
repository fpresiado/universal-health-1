#!/usr/bin/env python3
"""Check the Phase 7 indexes against research/records/**/*.json.

Fails (exit 1) when:
- an index entry points to a record id that does not exist, or to a claim id that is not in that record;
- a record is missing from the conditions index, the folder index, or index.json;
- a record appears in the conditions index or folder index more than once;
- a committed index file differs from a fresh rebuild (stale index);
- a cross-reference names a record that does not exist or a source id not cited by both records.
Usage: python3 tools/check_indexes.py
"""
import filecmp
import json
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_indexes as bi  # noqa: E402


def main():
    problems = []
    recs = bi.load()
    rec_ids = {}
    claim_ids = {}
    source_ids = {}
    for r in recs:
        rid = r["data"]["id"]
        if rid in rec_ids:
            problems.append(f"duplicate record id {rid}")
        rec_ids[rid] = r["file"]
        claim_ids[rid] = {c["id"] for c in r["data"]["claims"]}
        source_ids[rid] = {s["id"] for s in r["data"]["sources"]}

    fresh = bi.build()
    # 1. entry pointers
    for key in ["symptoms", "medicines", "tests", "treatments", "emergency_signs", "populations"]:
        for term, hits in fresh[key].items():
            for h in hits:
                if h["record"] not in rec_ids:
                    problems.append(f"{key}/{term}: missing record {h['record']}")
                elif h["claim"] not in claim_ids[h["record"]]:
                    problems.append(f"{key}/{term}: claim {h['claim']} not in record {h['record']}")
    # 2. every record listed once in the conditions index and in its folder
    cond_ids = [c["record"] for c in fresh["conditions_az"]]
    for rid in rec_ids:
        n = cond_ids.count(rid)
        if n != 1:
            problems.append(f"conditions index: {rid} listed {n} times")
    folder_ids = [x for v in fresh["folders"].values() for x in v]
    for rid in rec_ids:
        n = folder_ids.count(rid)
        if n != 1:
            problems.append(f"folder index: {rid} listed {n} times")
    for c in cond_ids:
        if c not in rec_ids:
            problems.append(f"conditions index points to missing record {c}")
    for x in fresh["cross_references"]:
        for side in ("a", "b"):
            if x[side] not in rec_ids:
                problems.append(f"cross-reference points to missing record {x[side]}")
        for s in x["shared_sources"]:
            if s not in source_ids.get(x["a"], set()) or s not in source_ids.get(x["b"], set()):
                problems.append(f"cross-reference {x['a']} / {x['b']}: source {s} not cited by both")
    # 3. index.json lists the same record set
    idx_path = os.path.join(bi.OUT, "index.json")
    if os.path.exists(idx_path):
        with open(idx_path, encoding="utf-8") as fh:
            committed = json.load(fh)
        cids = {r["id"] for r in committed["records"]}
        if cids != set(rec_ids):
            problems.append(f"index.json record set differs: missing {sorted(set(rec_ids) - cids)[:5]} extra {sorted(cids - set(rec_ids))[:5]}")
    else:
        problems.append("research/index/index.json is missing: run tools/build_indexes.py")
    # 4. stale check: rebuild into a temporary folder and compare every file
    with tempfile.TemporaryDirectory() as tmp:
        saved = bi.OUT
        bi.OUT = tmp
        try:
            bi.write_md(fresh)
            bi.write_json(fresh)
        finally:
            bi.OUT = saved
        for name in sorted(os.listdir(tmp)):
            target = os.path.join(bi.OUT, name)
            if not os.path.exists(target):
                problems.append(f"index file missing: {name}")
            elif not filecmp.cmp(os.path.join(tmp, name), target, shallow=False):
                problems.append(f"index file stale (differs from rebuild): {name}")
        for name in sorted(os.listdir(bi.OUT)) if os.path.isdir(bi.OUT) else []:
            if name not in os.listdir(tmp) and name not in ("coverage_map.json", "nhs_only_check.json"):  # written by tools/coverage_measure.py (nhs_only_check.json: input to its section 8)
                problems.append(f"unexpected file in research/index: {name}")

    print(f"records {len(rec_ids)}; conditions entries {len(cond_ids)}; folder entries {len(folder_ids)}; "
          f"symptom terms {len(fresh['symptoms'])}; medicine terms {len(fresh['medicines'])}; "
          f"test terms {len(fresh['tests'])}; treatment terms {len(fresh['treatments'])}; "
          f"emergency terms {len(fresh['emergency_signs'])}; population groups {len(fresh['populations'])}; "
          f"cross-references {len(fresh['cross_references'])}")
    if problems:
        print(f"FAIL: {len(problems)} problem(s)")
        for p in problems[:50]:
            print("  -", p)
        return 1
    print("OK: every index entry points to an existing record and claim; every record is listed once; no stale index files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
