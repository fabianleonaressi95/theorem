import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audits"))
from t348_lagrangian_discriminant_subgroup import run_audit


class T348LagrangianTest(unittest.TestCase):
    def test_symplectic_elementary_divisors_and_lagrangian_order(self):
        result = run_audit()
        self.assertEqual(result["elementary_divisors"],
                         [21, 273, 6825, 81900, 81900, 163800, 163800, 163800])
        self.assertEqual(result["lagrangian_order"] ** 2,
                         result["group_order"])
        self.assertEqual(result["lagrangian_primary"][2], [4, 4, 8, 8, 8])
        self.assertEqual(result["lagrangian_primary"][3],
                         [3, 3, 3, 9, 9, 9, 9, 9])
        self.assertFalse(result["explicit_generators"])


if __name__ == "__main__":
    unittest.main()
