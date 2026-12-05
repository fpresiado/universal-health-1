import unittest
import test_verify_release
from tools.build_index import build

class IndexTests(unittest.TestCase):
    def setUp(self):
        self.fixture=test_verify_release.ReleaseTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
    def test_determinism(self):
        a=build(self.fixture.root)
        self.assertEqual(a,build(self.fixture.root))
        self.assertEqual(a["record_count"],1)
        self.assertEqual(a["claim_count"],1)
        self.assertEqual(a["scope"],"research_only")
        self.assertFalse(a["coverage_complete"])
        self.assertEqual(a["terms"]["synthetic"],[["med:test","c1"]])
    def test_empty(self):
        self.fixture.path.unlink()
        self.assertEqual(build(self.fixture.root)["record_count"],0)
        self.assertFalse(build(self.fixture.root)["coverage_complete"])
    def test_invalid(self):
        self.fixture.path.write_text("{")
        with self.assertRaises(ValueError): build(self.fixture.root)
