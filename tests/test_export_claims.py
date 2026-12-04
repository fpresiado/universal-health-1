import hashlib
import json
import unittest
from datetime import date
import test_verify_release
from tools.export_claims import export

class ExportTests(unittest.TestCase):
    def setUp(self):
        self.fixture=test_verify_release.ReleaseTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.manifest=self.fixture.manifest
        self.digest=hashlib.sha256(json.dumps(self.manifest,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()).hexdigest()
    def run_export(self, digest=None, commit=None):
        return export(self.fixture.root,self.manifest,trusted_manifest_sha256=self.digest if digest is None else digest,snapshot_commit=commit or "a"*40,today=date(2026,12,4))
    def test_determinism_and_provenance(self):
        a=self.run_export()
        self.assertEqual(a,self.run_export())
        self.assertEqual(len(a),1)
        self.assertEqual(a[0]["payload"]["sources"][0]["id"],"s1")
        self.assertEqual(a[0]["payload"]["record_id"],"med:test")
    def test_untrusted_manifest(self):
        with self.assertRaises(ValueError): self.run_export("0"*64)
    def test_wrong_snapshot(self):
        with self.assertRaises(ValueError): self.run_export(commit="b"*40)
    def test_changed_record(self):
        self.fixture.path.write_text(self.fixture.path.read_text()+" ")
        with self.assertRaises(ValueError): self.run_export()
