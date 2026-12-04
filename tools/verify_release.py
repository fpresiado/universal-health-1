"""Verify an educational release's integrity; not clinical or source verification."""
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path
from tools.validate_records import validate

def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def verify(root, manifest, today):
    if not isinstance(manifest, dict):
        raise ValueError("Invalid manifest")
    if validate(root):
        raise ValueError("Structural validation failed")
    if manifest.get("scope") != "educational" or not nonblank(manifest.get("owner_approval_reference")):
        raise ValueError("Missing educational authorization reference")
    if not isinstance(manifest.get("source_commit"), str) or not re.fullmatch(r"[0-9a-f]{40}", manifest["source_commit"]):
        raise ValueError("Missing pinned source commit")
    entries = manifest.get("records")
    if not isinstance(entries,list) or not entries:
        raise ValueError("Empty release")
    seen = set()
    record_ids = set()
    if (root / "records").is_symlink():
        raise ValueError("Symlinked records directory")
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError("Invalid entry")
        if not nonblank(entry.get("path")):
            raise ValueError("Invalid record path")
        rel = Path(entry["path"])
        if rel.is_absolute() or ".." in rel.parts or not rel.parts or rel.parts[0] != "records":
            raise ValueError("Invalid record path")
        path = root / rel
        if any((root / Path(*rel.parts[:i])).is_symlink() for i in range(1,len(rel.parts)+1)):
            raise ValueError("Symlinked record path")
        if not path.resolve().is_relative_to((root/"records").resolve()) or path.suffix != ".json":
            raise ValueError("Invalid record path")
        if path.resolve() in seen:
            raise ValueError("Duplicate release path")
        seen.add(path.resolve())
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != entry["sha256"]:
            raise ValueError("Record hash mismatch")
        record = json.loads(data)
        if record["id"] in record_ids:
            raise ValueError("Duplicate release record ID")
        record_ids.add(record["id"])
        if record["status"] != "source_checked":
            raise ValueError("Record not source checked")
        if not nonblank(entry.get("source_check_reference")) or not nonblank(entry.get("safety_test_reference")):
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
