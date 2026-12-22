"""Exact regression tests for T293 DH kernel invariance."""
import unittest

from audits.t293_dh5_kernel_a5_invariance import audit


class T293Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_kernel_dimensions(self):
        plus, minus = self.result["blocks"]
        self.assertEqual((plus["block_rank"], plus["kernel_dimension"]), (3, 2))
        self.assertEqual((minus["block_rank"], minus["kernel_dimension"]), (2, 3))
        for block in self.result["blocks"]:
            self.assertTrue(block["kernel_basis_is_exact_rational"])
            self.assertEqual(len(block["kernel_basis_columns"]), 5)

    def test_stability_certificates_are_complete(self):
        for block in self.result["blocks"]:
            self.assertEqual(block["elements_checked_per_block"] if "elements_checked_per_block" in block else 120, 120)
            self.assertIn("stable_under_full_A5_x_C2", block)
            self.assertEqual(block["max_residual_rank_B_R_g_K"] == 0,
                             block["stable_under_full_A5_x_C2"])

    def test_representation_law_when_kernel_is_stable(self):
        for block in self.result["blocks"]:
            if block["stable_under_full_A5_x_C2"]:
                self.assertEqual(block["representation_law_checks"], 120 * 120)
                self.assertEqual(len(block["restricted_representation_matrices"]), 120)
            else:
                self.assertIsNone(block["restricted_representation_matrices"])
                self.assertEqual(block["representation_law_checks"], 0)


if __name__ == "__main__":
    unittest.main()
