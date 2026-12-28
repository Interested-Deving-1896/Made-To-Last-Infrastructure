"""Offline structural checks for the MTLI component registry."""
import json
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "components" / "registry.json"


class ComponentRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

    def test_registry_has_expected_project_and_version(self):
        self.assertEqual(self.registry["project"], "Made-To-Last-Infrastructure")
        self.assertRegex(self.registry["schema_version"], r"^1\.\d+\.\d+$")

    def test_component_ids_are_unique_and_well_formed(self):
        components = self.registry["components"]
        ids = [component["id"] for component in components]
        self.assertEqual(len(ids), len(set(ids)))
        for component_id in ids:
            self.assertRegex(component_id, r"^[a-z0-9]+(?:-[a-z0-9]+)*$")

    def test_initial_sources_are_registered_without_overclaiming(self):
        components = {item["id"]: item for item in self.registry["components"]}
        self.assertIn("agnostic-infrastructure-core-engine", components)
        self.assertIn("btrfs-dwarfs-framework", components)
        self.assertFalse(components["agnostic-infrastructure-core-engine"]["implementation_verified"])
        self.assertFalse(components["btrfs-dwarfs-framework"]["implementation_verified"])

    def test_sources_have_canonical_https_urls(self):
        for component in self.registry["components"]:
            self.assertTrue(component["canonical_repository"].startswith("https://github.com/"))

    def test_mens_shed_is_registered_as_unverified_planning_reference(self):
        components = {item["id"]: item for item in self.registry["components"]}
        shed = components["mens-shed-community-building"]
        self.assertEqual(shed["role"], "community-social-infrastructure")
        self.assertEqual(shed["integration_mode"], "governance-and-project-reference")
        self.assertEqual(shed["status"], "planning-reference")
        self.assertFalse(shed["implementation_verified"])
        self.assertEqual(shed["license"], "not-declared")
        self.assertEqual(
            shed["canonical_repository"],
            "https://github.com/Interested-Deving-1896/Men-s-Shed-Community-Building",
        )


if __name__ == "__main__":
    unittest.main()
