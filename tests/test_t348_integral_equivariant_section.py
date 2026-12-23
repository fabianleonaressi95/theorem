import subprocess
import sys
import unittest


class T348IntegralEquivariantSectionTests(unittest.TestCase):
    def test_exact_integer_feasibility_audit(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t348_integral_equivariant_section.py"],
            check=False, capture_output=True, text=True, timeout=3600,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        expected = [
            "group_order=24",
            "pairing_shape=(9, 15)",
            "integer_right_inverse_base_shape=(15, 9)",
            "integer_kernel_basis_shape=(15, 6)",
            "unknown_matrix_shape=(6, 9)",
            "integer_unknown_count=54",
            "equivariance_equation_count=3240",
            "augmented_hnf_equals_original_hnf=False",
            "integral_D12_equivariant_section_exists=False",
            "decision_method=exact column-Hermite-normal-form lattice membership after Smith parametrization",
            "rational_rank_test_used_as_decision=False",
            "classification=EXACT_CERTIFICATE",
            "PASS",
        ]
        for item in expected:
            self.assertIn(item, result.stdout)


if __name__ == "__main__":
    unittest.main()
