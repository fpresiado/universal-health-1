import contextlib
import hashlib
import io
import json
import tempfile
import shutil
import unittest
from datetime import date
from pathlib import Path
from tools.verify_release import verify

class ReleaseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root/"schemas").mkdir()
        (self.root/"records").mkdir()
        shutil.copy(Path(__file__).resolve().parents[1]/"schemas/medical-record.schema.json", self.root/"schemas")
        self.path = self.root/"records/test.json"
        self.record = {"id":"med:test","title":"Synthetic fixture","status":"source_checked","claims":[{"id":"c1","text":"Synthetic, not medical advice","source_ids":["s1"],"population":"test","jurisdiction":"test","evidence":"insufficient","limitations":"synthetic"}],"sources":[{"id":"s1","title":"Fixture","issuer":"Fixture","url":"https://example.invalid","accessed":"2026-12-03","locator":"fixture","license":"test only"}]}
        self.path.write_text(json.dumps(self.record))
        self.entry = {"path":"records/test.json","sha256":hashlib.sha256(self.path.read_bytes()).hexdigest(),"source_check_reference":"synthetic","safety_test_reference":"synthetic","expires":"2027-12-03"}
        self.manifest = {"scope":"educational","source_commit":"a"*40,"owner_approval_reference":"synthetic","records":[self.entry]}
    def check(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return verify(self.root,self.manifest,date(2026,12,4))
    def test_integrity(self):
        self.assertEqual(self.check(),1)
    def test_empty(self):
        self.manifest["records"]=[]
        with self.assertRaises(ValueError): self.check()
    def test_tamper(self):
        self.path.write_text(self.path.read_text()+" ")
        with self.assertRaises(ValueError): self.check()
    def test_expired(self):
        self.entry["expires"]="2026-12-04"
        with self.assertRaises(ValueError): self.check()
    def test_duplicate(self):
        self.manifest["records"].append(self.entry)
        with self.assertRaises(ValueError): self.check()
    def test_traversal(self):
        self.entry["path"]="records/../records/test.json"
        with self.assertRaises(ValueError): self.check()
    def test_draft(self):
        self.record["status"]="draft"
        self.path.write_text(json.dumps(self.record))
        self.entry["sha256"]=hashlib.sha256(self.path.read_bytes()).hexdigest()
        with self.assertRaises(ValueError): self.check()
    def test_missing_reference(self):
        self.entry["source_check_reference"]=""
        with self.assertRaises(ValueError): self.check()
    def test_blank_reference(self):
        self.entry["source_check_reference"]="  "
        with self.assertRaises(ValueError): self.check()
    def test_reference_wrong_type(self):
        self.manifest["owner_approval_reference"]=True
        with self.assertRaises(ValueError): self.check()
    def test_commit_wrong_type(self):
        self.manifest["source_commit"]=True
        with self.assertRaises(ValueError): self.check()
    def test_symlink(self):
        link=self.fixture_link if hasattr(self,"fixture_link") else self.root/"records/link.json"
        link.symlink_to(self.path)
        self.entry["path"]="records/link.json"
        with self.assertRaises(ValueError): self.check()
