import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
class FundingArchiveContinuityTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.schema=json.loads((ROOT/"schemas/funding-and-archive-continuity-profile.schema.json").read_text())
  cls.fixture=json.loads((ROOT/"tests/fixtures/funding-and-archive-continuity-profile.json").read_text())
 def test_schema_and_fixture_validate(self):
  Draft202012Validator.check_schema(self.schema); Draft202012Validator(self.schema).validate(self.fixture)
 def test_platform_and_fiscal_host_are_separate(self):
  f=self.fixture["funding_model"]; self.assertNotEqual(f["platform_entity"],f["fiscal_host_entity"])
  self.assertEqual(f["acceptance_state"],"unknown")
 def test_archive_layers_are_not_claimed_durable_or_verified(self):
  for layer in self.fixture["archive_layers"]:
   self.assertFalse(layer["write_enabled"])
   self.assertEqual(layer["verification_state"],"not_verified")
 def test_all_financial_and_storage_mutations_disabled(self):
  self.assertTrue(all(v is False for v in self.fixture["operational_boundary"].values()))
if __name__=="__main__": unittest.main()
