import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audits"))
from t347_finite_discriminant_linking_form import run_audit


class T347FiniteDiscriminantTest(unittest.TestCase):
    def test_discriminant_group_and_linking_form(self):
        result = run_audit()
        self.assertEqual(len(result["smith_invariants"]), 16)
        self.assertEqual(result["order"], 1330418228189074316762007655706995137182724000000000000000000000000)
        self.assertEqual(result["prime_factorization"], {
            2: 18, 3: 24, 5: 24, 7: 16, 13: 14
        })
        self.assertEqual(result["linking_form"].T, -result["linking_form"])


if __name__ == "__main__":
    unittest.main()
