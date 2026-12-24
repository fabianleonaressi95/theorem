import unittest

from q6_gl32_exact_spectral_projectors import audit


class T377ExactSpectralProjectorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = audit()

    def test_graph_projector_polynomials_are_idempotent(self):
        g = self.a["expanded_graph_projectors"]
        self.assertTrue(g["all_projectors_idempotent_mod_minpoly"])

    def test_graph_projectors_are_pairwise_orthogonal(self):
        g = self.a["expanded_graph_projectors"]
        self.assertTrue(g["all_projectors_pairwise_orthogonal_mod_minpoly"])

    def test_graph_projectors_sum_to_identity(self):
        self.assertTrue(
            self.a["expanded_graph_projectors"]["projectors_sum_to_identity"])

    def test_graph_projector_ranks(self):
        self.assertEqual(
            self.a["expanded_graph_projectors"]["ranks"],
            {"P_Heawood": 14, "P_W49": 49, "P_trivial_2D": 2,
             "P_V6_12D": 12, "P_eigenvalue_plus_1": 1,
             "P_eigenvalue_minus_1": 1,
             "P_eigenvalue_plus_sqrt2_over3": 6,
             "P_eigenvalue_minus_sqrt2_over3": 6})

    def test_coupled_operator_block_projectors_are_idempotent(self):
        c = self.a["T372_coupled_operator_projectors"]
        self.assertTrue(c["trivial_block"]["plus_idempotent"])
        self.assertTrue(c["trivial_block"]["minus_idempotent"])
        self.assertTrue(c["V6_multiplicity_block"]["plus_idempotent"])
        self.assertTrue(c["V6_multiplicity_block"]["minus_idempotent"])

    def test_coupled_operator_projectors_are_orthogonal_and_complete(self):
        c = self.a["T372_coupled_operator_projectors"]
        self.assertTrue(c["trivial_block"]["orthogonal"])
        self.assertTrue(c["trivial_block"]["sum_identity"])
        self.assertTrue(c["V6_multiplicity_block"]["orthogonal"])
        self.assertTrue(c["V6_multiplicity_block"]["sum_identity"])
        self.assertTrue(c["all_block_projectors_exact"])

    def test_projectors_preserve_exact_eigenvalue_labels(self):
        self.assertEqual(
            self.a["T372_coupled_operator_projectors"]["eigenvalue_pairs"],
            {"trivial": ["(27-sqrt(421))/14", "(27+sqrt(421))/14"],
             "V6": ["(207-sqrt(6953))/42", "(207+sqrt(6953))/42"]})

    def test_scope_is_not_cubical_hodge(self):
        self.assertIn("not cubical Hodge",
                      self.a["scope"])


if __name__ == "__main__":
    unittest.main()
