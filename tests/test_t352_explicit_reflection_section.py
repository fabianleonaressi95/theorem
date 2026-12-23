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
        expected = [
            "subgroup_order=2",
            "right_inverse_identity_PR_equals_I9=true",
            "equivariance_equations_Mx_equals_b=true",
            "all_entries_integral=true",
            'classification="EXACT_CERTIFICATE"',
            "PASS",
        ]
        for item in expected:
            self.assertIn(item, result.stdout)


if __name__ == "__main__":
    unittest.main()
