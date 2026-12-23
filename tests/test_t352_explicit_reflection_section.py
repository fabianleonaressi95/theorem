import subprocess
import sys
import unittest


class T352ExplicitReflectionSectionTests(unittest.TestCase):
    def test_constructive_integral_section(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t352_explicit_reflection_section.py"],
            check=False, capture_output=True, text=True, timeout=3600,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('"subgroup_order":2', result.stdout)
        self.assertIn('"right_inverse_identity_PR_equals_I9":true', result.stdout)
        self.assertIn('"equivariance_equations_Mx_equals_b":true', result.stdout)
        self.assertIn('"all_entries_integral":true', result.stdout)
        self.assertIn("classification=\"EXACT_CERTIFICATE\"", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
