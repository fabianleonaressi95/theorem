import subprocess
import sys
import unittest


class T342PairingCokernelTests(unittest.TestCase):
    def test_exact_cokernel_classification(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t342_pairing_cokernel_discriminant.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("T342 EXACT PAIRING COKERNEL / DISCRIMINANT AUDIT", result.stdout)
        self.assertIn("cokernel_order=1153437570130726371582000000000000", result.stdout)
        self.assertIn("integral_perfect_pairing=False", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
