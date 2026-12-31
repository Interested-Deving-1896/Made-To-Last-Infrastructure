import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]

class RTRInfrastructureProfileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "schemas/payment-rail-resilience-profile.schema.json").read_text())
        cls.fixture = json.loads((ROOT / "tests/fixtures/payment-rail-resilience-profile.json").read_text())

    def test_schema_and_fixture_validate(self):
        Draft202012Validator.check_schema(self.schema)
        Draft202012Validator(self.schema).validate(self.fixture)

    def test_indirect_participant_is_not_mislabelled_as_settlement_agent(self):
        koho = self.fixture["dependencies"][0]
        self.assertEqual(koho["role"], "indirect_settlement_participant")
        self.assertNotEqual(koho["role"], "settlement_agent")
        self.assertIn("not asserted", koho["notes"])

    def test_all_operational_mutations_are_disabled(self):
        boundary = self.fixture["operational_boundary"]
        self.assertFalse(boundary["payment_execution_enabled"])
        self.assertFalse(boundary["customer_data_ingestion_enabled"])
        self.assertFalse(boundary["provider_mutations_enabled"])

if __name__ == "__main__":
    unittest.main()
