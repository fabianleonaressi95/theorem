import subprocess
import sys
import unittest


class T342IntegralPairingCokernelTests(unittest.TestCase):
    def test_exact_cokernel_decomposition(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t342_integral_pairing_cokernel.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("cokernel_order=1153437570130726371582000000000000", result.stdout)
        self.assertIn("perfect_pairing=False", result.stdout)
        self.assertIn("obstruction_primes=[2, 3, 5, 7, 13]", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
