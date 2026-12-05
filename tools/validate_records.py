"""Structural validation only; never grants clinical approval."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

def validate(root):
    schema = json.loads((root / "schemas/medical-record.schema.json").read_text())
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = []
    ids = set()
    paths = sorted((root / "records").rglob("*.json"))
    for path in paths:
        try:
            record = json.loads(path.read_text())
            problems = list(validator.iter_errors(record))
            if problems:
                errors.extend(f"{path}: {e.json_path}: {e.message}" for e in problems)
                continue
            if record["id"] in ids:
                errors.append(f"{path}: duplicate record ID")
            ids.add(record["id"])
            sources = [s["id"] for s in record["sources"]]
            claims = [c["id"] for c in record["claims"]]
            if len(set(sources)) != len(sources) or len(set(claims)) != len(claims):
                errors.append(f"{path}: duplicate source or claim ID")
            for claim in record["claims"]:
                if not set(claim["source_ids"]).issubset(sources):
                    errors.append(f"{path}: unresolved source reference")
            if record["status"] in {"clinically_reviewed", "safety_tested", "approved"}:
                errors.append(f"{path}: advanced review state blocked until independent approval verification is implemented")
        except (ValueError, OSError) as exc:
            errors.append(f"{path}: {exc}")
    print(f"Records inspected: {len(paths)}")
    if not paths:
        print("No structured records; coverage and release readiness NOT established.")
    for error in errors:
        print(error, file=sys.stderr)
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(validate(Path(__file__).resolve().parents[1]))
