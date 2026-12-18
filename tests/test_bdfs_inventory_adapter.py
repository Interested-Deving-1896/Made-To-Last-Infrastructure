"""Synthetic, offline tests for the BDFS inventory adapter."""
import copy
import json
import pathlib
import unittest

from mtli.adapters.bdfs.inventory import ManifestError, normalize_manifest

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "bdfs-directory-tree-manifest.json"


class BdfsInventoryAdapterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_normalizes_manifest_without_changing_symlink_target(self):
        result = normalize_manifest(self.fixture)
        self.assertEqual(result["adapter"], "mtli.bdfs.directory-tree-manifest")
        self.assertEqual(result["root_kind"], "repository-source")
        self.assertEqual(result["entries"][2]["symlink_target"], "../README.md")

    def test_input_is_not_mutated(self):
        source = copy.deepcopy(self.fixture)
        before = copy.deepcopy(source)
        normalize_manifest(source)
        self.assertEqual(source, before)

    def test_rejects_parent_traversal_path(self):
        source = copy.deepcopy(self.fixture)
        source["entries"][0]["path"] = "../outside"
        with self.assertRaises(ManifestError):
            normalize_manifest(source)

    def test_rejects_absolute_path(self):
        source = copy.deepcopy(self.fixture)
        source["entries"][0]["path"] = "/etc/passwd"
        with self.assertRaises(ManifestError):
            normalize_manifest(source)

    def test_rejects_duplicate_paths(self):
        source = copy.deepcopy(self.fixture)
        source["entries"].append(copy.deepcopy(source["entries"][0]))
        with self.assertRaises(ManifestError):
            normalize_manifest(source)

    def test_rejects_invalid_file_digest(self):
        source = copy.deepcopy(self.fixture)
        source["entries"][0]["sha256"] = "not-a-digest"
        with self.assertRaises(ManifestError):
            normalize_manifest(source)

    def test_rejects_unknown_fields(self):
        source = copy.deepcopy(self.fixture)
        source["unexpected"] = True
        with self.assertRaises(ManifestError):
            normalize_manifest(source)

    def test_rejects_unsupported_schema_version(self):
        source = copy.deepcopy(self.fixture)
        source["schema_version"] = "2.0"
        with self.assertRaises(ManifestError):
            normalize_manifest(source)


if __name__ == "__main__":
    unittest.main()
