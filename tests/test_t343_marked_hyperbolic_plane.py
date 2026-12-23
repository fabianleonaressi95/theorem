import subprocess
import sys
import unittest


class T343MarkedClassObstructionTests(unittest.TestCase):
    def test_exact_divisibility_obstruction(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t343_marked_hyperbolic_plane.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("gcd_of_marked_u_pairing_row=", result.stdout)
        self.assertIn("all_integral_pairings_with_fixed_u_are_divisible_by_gcd=True", result.stdout)
        self.assertIn("unit_partner_for_fixed_u_exists=False", result.stdout)
        self.assertIn("T342_finite_cokernel_unchanged=True", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
