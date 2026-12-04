import contextlib
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from tools.validate_records import validate

class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "schemas").mkdir()
        (self.root / "records").mkdir()
        shutil.copy(Path(__file__).resolve().parents[1] / "schemas/medical-record.schema.json", self.root / "schemas")
        self.record = {"id":"med:test","title":"Synthetic test only","status":"draft","claims":[{"id":"c1","text":"Synthetic fixture, not medical guidance","source_ids":["s1"],"population":"test","jurisdiction":"test","evidence":"insufficient","limitations":"synthetic"}],"sources":[{"id":"s1","title":"Fixture","issuer":"Fixture","url":"https://example.invalid","accessed":"2026-12-03","locator":"fixture","license":"test only"}]}
    def write(self, name="a.json"):
        (self.root / "records" / name).write_text(json.dumps(self.record))
    def run_validator(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return validate(self.root)
    def test_valid_draft(self):
        self.write()
        self.assertEqual(self.run_validator(), 0)
    def test_missing_source(self):
        self.record["claims"][0]["source_ids"] = ["missing"]
        self.write()
        self.assertEqual(self.run_validator(), 1)
    def test_duplicate_record(self):
        self.write()
        self.write("b.json")
        self.assertEqual(self.run_validator(), 1)
    def test_invalid_date(self):
        self.record["sources"][0]["accessed"] = "not-a-date"
        self.write()
        self.assertEqual(self.run_validator(), 1)
    def test_unverified_approval(self):
        self.record["status"] = "approved"
        self.record["review"] = {"reviewer":"fixture","qualification":"fixture","date":"2026-12-03","scope":"fixture","next_review":"2027-12-03","approval_reference":"fixture"}
        self.write()
        self.assertEqual(self.run_validator(), 1)
    def test_malformed_json(self):
        (self.root / "records/a.json").write_text("{")
        self.assertEqual(self.run_validator(), 1)
    def test_duplicate_claim(self):
        self.record["claims"].append(self.record["claims"][0])
        self.write()
        self.assertEqual(self.run_validator(), 1)

if __name__ == "__main__":
    unittest.main()
