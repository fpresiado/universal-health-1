"""Deterministic local export. Does not embed, upload, or authorize a release."""
import hashlib
import json
import uuid
from datetime import date
from pathlib import Path
from tools.verify_release import verify

def export(root, manifest, *, trusted_manifest_sha256, snapshot_commit, today):
    # Trust inputs must originate from the deployment owner's authenticated channel.
    # A caller passing arbitrary hashes does not establish authorization.
    canonical = json.dumps(manifest,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
    digest = hashlib.sha256(canonical).hexdigest()
    if digest != trusted_manifest_sha256 or manifest.get("source_commit") != snapshot_commit:
        raise ValueError("Untrusted manifest or snapshot")
    verify(root,manifest,today)
    points = []
    for entry in sorted(manifest["records"],key=lambda e:e["path"]):
        data = (root/entry["path"]).read_bytes()
        if hashlib.sha256(data).hexdigest() != entry["sha256"]:
            raise ValueError("Record changed after verification")
        record = json.loads(data)
        sources = {s["id"]:s for s in record["sources"]}
        for claim in sorted(record["claims"],key=lambda c:c["id"]):
            key = json.dumps([record["id"],claim["id"]],separators=(",",":"))
            points.append({"id":str(uuid.uuid5(uuid.NAMESPACE_URL,key)),
                "text":record["title"]+"\n"+claim["text"],
                "payload":{"record_id":record["id"],"claim_id":claim["id"],
                    "title":record["title"],"claim":claim,
                    "sources":[sources[s] for s in claim["source_ids"]],
                    "record_sha256":entry["sha256"],"manifest_sha256":digest,
                    "source_commit":snapshot_commit,"expires":entry["expires"],
                    "scope":"educational"}})
    return points
