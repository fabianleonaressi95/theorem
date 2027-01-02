import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_pappus_quaternion_witness.py"
SPEC = importlib.util.spec_from_file_location("pappus_quaternion_witness", SCRIPT)
WITNESS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WITNESS)


class PappusQuaternionWitnessTests(unittest.TestCase):
    def test_exact_nonclosure(self):
        result = WITNESS.audit()
        self.assertEqual(result["ab"], (0, 0, 0, 1))
        self.assertEqual(result["ba"], (0, 0, 0, -1))
        self.assertEqual(result["residual_ab_minus_ba"], (0, 0, 0, 2))
        self.assertEqual(result["all_constructed_incidences"], "PASS")
        self.assertEqual(result["pappus_closure"], "FAIL as expected over H")


if __name__ == "__main__":
    unittest.main()
