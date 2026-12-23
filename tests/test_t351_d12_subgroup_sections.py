import subprocess
import sys
import unittest


class T351D12SubgroupSectionTests(unittest.TestCase):
    def test_exact_subgroup_classification(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t351_d12_subgroup_sections.py"],
            check=False, capture_output=True, text=True, timeout=3600,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("ambient_group_order=24", result.stdout)
        self.assertIn("all_subgroups_generated_by_at_most_two_elements=True", result.stdout)
        self.assertIn("full_D12_integral_section_exists=False", result.stdout)
        self.assertIn("maximal_feasible_subgroup_order=", result.stdout)
        self.assertIn("classification=EXACT_CERTIFICATE", result.stdout)
        self.assertIn("PASS", result.stdout)


if __name__ == "__main__":
    unittest.main()
