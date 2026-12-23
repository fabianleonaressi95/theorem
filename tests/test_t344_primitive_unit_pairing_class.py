import subprocess
import sys
import unittest


class T344PrimitiveUnitPairingTests(unittest.TestCase):
    def test_exact_primitive_unit_pair(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t344_primitive_unit_pairing_class.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("pairing_row_gcd=1", result.stdout)
        self.assertIn("pairing_u_beta_star=1", result.stdout)
        self.assertIn("u_is_primitive=True", result.stdout)
        self.assertIn("beta_star_is_primitive=True", result.stdout)
        self.assertIn("full_B2_to_B1_dual_pairing_is_perfect=False", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
