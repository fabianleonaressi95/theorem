import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "audits"))
from t346_radical_saturation_symplectic_quotient import run_audit


class T346RadicalQuotientTest(unittest.TestCase):
    def test_exact_integral_radical_and_quotient(self):
        result = run_audit()
        self.assertEqual(result["radical_basis"].shape, (22, 6))
        self.assertEqual(result["quotient_basis"].shape, (22, 16))
        self.assertEqual(result["quotient_form"].rank(), 16)
        self.assertEqual(
            result["symplectic_elementary_divisors"],
            [21, 273, 6825, 81900, 81900, 163800, 163800, 163800],
        )
        self.assertEqual(
            result["discriminant_order"],
            1330418228189074316762007655706995137182724000000000000000000000000,
        )


if __name__ == "__main__":
    unittest.main()
