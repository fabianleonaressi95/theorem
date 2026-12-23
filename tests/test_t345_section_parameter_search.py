import subprocess
import sys
import unittest


class T345SectionParameterSearchTests(unittest.TestCase):
    def test_exact_finite_search_and_right_inverse(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t345_section_parameter_search.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("candidates_per_column=729", result.stdout)
        self.assertIn("columns_searched=9", result.stdout)
        self.assertIn("P*R_search = I_9 (exact)", result.stdout)
        self.assertIn("global_minimality=OPEN", result.stdout)
        self.assertIn("geometric_canonicity=OPEN", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
