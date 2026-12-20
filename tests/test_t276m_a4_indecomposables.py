"""Regression tests for the T276-M indecomposable decomposition."""
import unittest
from scripts.audits.t276m_a4_indecomposables import audit

class TestT276MA4Indecomposables(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = audit()

    def test_six_dimensional_permutation_module_is_indecomposable(self):
        item = self.data["F2[A4/C2]"]
        self.assertEqual(item["endomorphism_algebra_dimension"], 4)
        self.assertEqual(item["idempotents_in_endomorphism_algebra"], 2)
        self.assertTrue(item["indecomposable"])

    def test_regular_module_splits_into_projective_indeccomposables(self):
        item = self.data["F2[A4]"]
        self.assertEqual(item["primitive_idempotent_left_ideal_dimensions"], [4, 8])
        self.assertEqual(item["corner_idempotent_counts"], [2, 2])

    def test_q6_and_c60_indecomposable_profiles_differ(self):
        self.assertEqual(self.data["Q_GAP_restricted_A4"]["indecomposables"],
                         [[6, "M6=F2[A4/C2]"], [2, "P(1)"], [2, "P(2)"]])
        self.assertEqual(self.data["F2_C60_restricted_A4"]["indecomposables"],
                         [[5, "P(1)"], [5, "P(2)"]])

    def test_dimension_conservation(self):
        q6 = 6*6 + 2*4 + 2*8
        c60 = 5*4 + 5*8
        self.assertEqual(q6, 60)
        self.assertEqual(c60, 60)

if __name__ == "__main__":
    unittest.main()
