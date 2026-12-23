import subprocess
import sys
import unittest


class T347IntegralD12ModuleTests(unittest.TestCase):
    def test_integral_actions_and_reynolds_section(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t347_integral_d12_module_actions.py"],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        expected = [
            "automorphism_group_order=24",
            "pairing_is_integral=True",
            "all_24_degree_one_actions_in_GL9Z=True",
            "all_24_degree_two_actions_in_GL15Z=True",
            "all_24_pairing_equivariance_checks=True",
            "rational_right_inverse_exists=True",
            "reynolds_section_is_exact_right_inverse=True",
            "reynolds_section_is_D12_equivariant=True",
            "classification=EXACT_CERTIFICATE",
            "PASS",
        ]
        for item in expected:
            self.assertIn(item, result.stdout)


if __name__ == "__main__":
    unittest.main()
