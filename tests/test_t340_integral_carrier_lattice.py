import subprocess
import sys
import unittest

class T340IntegralCarrierLatticeTests(unittest.TestCase):
    def test_exact_integral_lattice_audit(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t340_integral_carrier_lattice.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("T340 INTEGRAL CARRIER LATTICE AUDIT", result.stdout)
        self.assertIn("PASS", result.stdout)

if __name__ == "__main__":
    unittest.main()
