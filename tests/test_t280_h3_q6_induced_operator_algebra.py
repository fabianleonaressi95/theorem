import unittest

from audits.t280_h3_q6_induced_operator_algebra import audit


class T280InducedOperatorAlgebraTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_commutant(self):
        self.assertTrue(self.result["commutes_with_left_regular_H3"])

    def test_degree_two_polynomial_span(self):
        item = self.result["span_test"]
        self.assertEqual(item["rank_basis_mod_prime"], 3)
        self.assertEqual(item["rank_augmented_mod_prime"], 4)
        self.assertFalse(item["A_is_polynomial_degree_at_most_2_in_L"])
        self.assertTrue(item["rational_nonmembership_certified"])

    def test_commutator_recorded(self):
        self.assertFalse(self.result["commutator_with_coxeter_laplacian_is_zero"])
        self.assertIsNotNone(self.result["first_commutator_entry"])


if __name__ == "__main__":
    unittest.main()
