import unittest
from q6_singer_heawood_coupled_operator import audit

class Q6SingerHeawoodCoupledOperatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = audit()

    def test_exact_cube_quotient(self):
        q = self.c["quotient"]
        self.assertEqual(q["fiber_sizes"], [8] * 8)
        self.assertTrue(q["averaging_times_prolongation_is_identity"])
        self.assertTrue(q["quotient_identity_A_Lcube_P_equals_2LQ3"])

    def test_fano_incidence_and_singer_symmetrization(self):
        c = self.c
        self.assertTrue(c["B_Btranspose_equals_2I_plus_J"])
        self.assertTrue(c["raw_operator_not_Singer_invariant"])
        self.assertTrue(c["Singer_incidence_equivariance_PB_equals_BQ"])
        self.assertEqual(c["GL32_order"], 168)
        self.assertTrue(c["GL32_average_has_closed_form"])
        self.assertTrue(c["GL32_average_commutes_with_Singer"])

    def test_positive_definite_coupled_operator(self):
        c = self.c
        self.assertTrue(c["Schur_complement_closed_form"])
        self.assertTrue(c["coupled_operator_is_symmetric"])
        self.assertTrue(c["coupled_operator_is_positive_definite"])
        self.assertTrue(c["coupled_operator_Singer_equivariant"])
        self.assertEqual(len(c["coupled_operator_14x14"]), 14)
        self.assertEqual(len(c["coupled_operator_spectrum_numeric"]), 4)

if __name__ == "__main__":
    unittest.main()
