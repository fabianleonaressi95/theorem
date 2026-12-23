import subprocess
import sys
import unittest

class T341IntegralPerfectPairingTests(unittest.TestCase):
    def test_exact_pairing_audit(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t341_integral_perfect_pairing.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("T341 INTEGRAL PERFECT-PAIRING AUDIT", result.stdout)
        self.assertIn("PASS", result.stdout)

if __name__ == "__main__":
    unittest.main()
