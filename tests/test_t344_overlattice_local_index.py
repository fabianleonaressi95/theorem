import subprocess
import sys
import unittest


class T344OverlatticeLocalIndexTests(unittest.TestCase):
    def test_exact_local_factorization(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t344_overlattice_local_index.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("overlattice_index_prime_factors={2: 15, 3: 17, 5: 13, 7: 8, 11: 1, 13: 8}", result.stdout)
        self.assertIn("overlattice_index_over_cokernel_order=231660", result.stdout)
        self.assertIn("new_prime_in_overlattice_index=11", result.stdout)
        self.assertIn("geometric_canonicity=OPEN", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
