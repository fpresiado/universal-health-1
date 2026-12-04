"""Verify an educational release's integrity; not clinical or source verification."""
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path
from tools.validate_records import validate

def verify(root, manifest, today):
    if not isinstance(manifest, dict):
        raise ValueError("Invalid manifest")
    if validate(root):
        raise ValueError("Structural validation failed")
    if manifest.get("scope") != "educational" or not manifest.get("owner_approval_reference"):
        raise ValueError("Missing educational authorization reference")
    if not re.fullmatch(r"[0-9a-f]{40}", manifest.get("source_commit","")):
        raise ValueError("Missing pinned source commit")
    entries = manifest.get("records")
    if not isinstance(entries,list) or not entries:
        raise ValueError("Empty release")
    seen = set()
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("Invalid entry")
        rel = Path(entry["path"])
        if rel.is_absolute() or ".." in rel.parts or not rel.parts or rel.parts[0] != "records":
            raise ValueError("Invalid record path")
        path = root / rel
        if not path.resolve().is_relative_to((root/"records").resolve()) or path.suffix != ".json":
            raise ValueError("Invalid record path")
        if path.resolve() in seen:
            raise ValueError("Duplicate release path")
        seen.add(path.resolve())
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != entry["sha256"]:
            raise ValueError("Record hash mismatch")
        record = json.loads(data)
        if record["status"] != "source_checked":
            raise ValueError("Record not source checked")
        if not entry.get("source_check_reference") or not entry.get("safety_test_reference"):
            raise ValueError("Missing verification references")
        if date.fromisoformat(entry["expires"]) <= today:
            raise ValueError("Expired record")
    return len(seen)

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    try:
        count = verify(root,json.loads((root/"release/manifest.json").read_text()),date.today())
        print(f"Integrity checks passed for {count} records; authorization and evidence references still require independent verification.")
    except (OSError,ValueError,KeyError,TypeError) as exc:
        sys.exit(f"Release denied: {exc}")
