import unittest

from scripts.audits.q6_octonion_tensor_basis_audit import audit


class TestQ6OctonionTensorBasisAudit(unittest.TestCase):
    def test_exact_tensor_basis_decomposition(self):
        result = audit()
        self.assertEqual(result["status"], "PASS_Q6_OCTONION_TENSOR_BASIS")
        self.assertEqual(result["tensor_space_dimension"], 64)
        self.assertEqual(result["decomposition_dimensions"], [1, 7, 7, 49])
        self.assertEqual(
            list(result["stratum_sizes"].values()), [1, 7, 7, 49]
        )

    def test_no_unproved_algebra_or_physics_claim(self):
        result = audit()
        self.assertEqual(
            result["claims"]["q6_multiplication_matches_octonion_multiplication"],
            "NOT_CLAIMED",
        )
        self.assertEqual(
            result["claims"]["GL3_2_action_lifts_to_octonion_algebra_automorphisms"],
            "OPEN",
        )


if __name__ == "__main__":
    unittest.main()
