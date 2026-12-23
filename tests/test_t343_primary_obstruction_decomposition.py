import subprocess
import sys
import unittest


class T343PrimaryObstructionDecompositionTests(unittest.TestCase):
    def test_exact_primary_decomposition(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t343_primary_obstruction_decomposition.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("primary_orders={2: 13, 3: 13, 5: 12, 7: 8, 13: 7}", result.stdout)
        self.assertIn("group_exponent=163800", result.stdout)
        self.assertIn("primary_ranks={2: 5, 3: 8, 5: 6, 7: 8, 13: 7}", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
