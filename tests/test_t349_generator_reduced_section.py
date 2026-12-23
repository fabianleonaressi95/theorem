import subprocess
import sys
import unittest


class T349GeneratorReducedSectionTests(unittest.TestCase):
    def test_exact_generator_reduced_integer_feasibility(self):
        result = subprocess.run(
            [sys.executable, "scripts/audits/t349_generator_reduced_section.py"],
            check=False, capture_output=True, text=True, timeout=3600,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        expected = [
            "group_order=24",
            "verified_generators=['r=(+1,1)', 's=(-1,0)']",
            "verified_relations=['r^12=1', 's^2=1', 'srs=r^-1']",
            "pairing_shape=(9, 15)",
            "integer_right_inverse_base_shape=(15, 9)",
            "integer_kernel_basis_shape=(15, 6)",
            "unknown_matrix_shape=(6, 9)",
            "integer_unknown_count=54",
            "equivariance_generators_used=2",
            "equivariance_equation_count=270",
            "equation_reduction_from_T348=3240 -> 270 (12x fewer)",
            "decision_method=exact integer column-HNF lattice membership on generator constraints",
            "rational_rank_test_used_as_decision=False",
            "classification=EXACT_CERTIFICATE",
            "PASS",
        ]
        for item in expected:
            self.assertIn(item, result.stdout)


if __name__ == "__main__":
    unittest.main()
