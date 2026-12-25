import unittest

from scripts.audits.q6_bgn_observation_commutator_curvature import audit


class TestBGNObservationCommutatorCurvature(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_minimal_quotient_and_fano_gram(self):
        self.assertEqual(self.result["quotient_dimension"], 21)
        self.assertEqual(self.result["observation_rank"], 7)
        self.assertEqual(self.result["P_rank"], 7)
        self.assertEqual(self.result["Fano_Gram_identity"], "pi*pi^T = 8 I_7 (EXACT)")

    def test_two_natural_operators_descend_and_are_positive(self):
        self.assertTrue(self.result["N_invariant_under_K"])
        self.assertTrue(self.result["N_annihilated_by_P"])
        self.assertTrue(self.result["A_positive_invertible"])
        self.assertTrue(self.result["B_positive_invertible"])

    def test_global_parallel_sections_from_joint_kernel(self):
        rank = self.result["stacked_parallel_constraint_rank"]
        dimension = self.result["global_parallel_section_dimension"]
        self.assertEqual(dimension, 21 - rank)
        self.assertGreaterEqual(dimension, 0)
        self.assertLessEqual(dimension, 21)

    def test_nonzero_curvature_on_the_21d_quotient(self):
        self.assertEqual(self.result["induced_commutator_rank"], 14)
        self.assertTrue(self.result["square_holonomy_nonidentity"])
        self.assertEqual(self.result["square_holonomy_defect_rank"], 14)
        self.assertEqual(
            self.result["status"],
            "EXACT_NONFLAT_OBSERVATION_BGNC_CONNECTION",
        )


if __name__ == "__main__":
    unittest.main()
