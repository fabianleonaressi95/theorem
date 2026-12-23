import subprocess
import sys
import unittest


class T343MarkedHyperbolicPlaneTests(unittest.TestCase):
    def test_exact_local_hyperbolic_plane(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t343_marked_hyperbolic_plane.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("gcd_of_marked_u_pairing_row=1", result.stdout)
        self.assertIn("pairing_u_beta_star=1", result.stdout)
        self.assertIn("local_hyperbolic_plane_is_direct_summand=True", result.stdout)
        self.assertIn("full_B2_to_B1_dual_pairing_is_perfect=False", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
