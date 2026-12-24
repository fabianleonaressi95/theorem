import unittest
from fractions import Fraction

from q6_gl32_spectral_isotypic_blocks import audit


class T376SpectralIsotypicBlockTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.a = audit()

    def test_fano_incidence_gram_identity(self):
        a = self.a
        self.assertEqual((a["point_count"], a["line_count"]), (7, 7))
        self.assertEqual(a["incidence_count"], 21)
        self.assertEqual(a["incidence_row_sums"], [3] * 7)
        self.assertEqual(a["incidence_column_sums"], [3] * 7)
        self.assertTrue(a["BBt_equals_2I_plus_J"])

    def test_heawood_irreducible_blocks_and_spectrum(self):
        self.assertEqual(self.a["heawood_vertex_module"], "2*1 + 2*V6")
        self.assertEqual(
            self.a["heawood_normalized_adjacency_spectrum"],
            [["1", 1], ["-1", 1], ["sqrt(2)/3", 6],
             ["-sqrt(2)/3", 6]])
        self.assertEqual(
            self.a["heawood_normalized_laplacian_spectrum"],
            [["0", 1], ["2", 1], ["1-sqrt(2)/3", 6],
             ["1+sqrt(2)/3", 6]])

    def test_q6_expanded_operator_adds_exactly_49_zero_modes(self):
        self.assertTrue(self.a["q6_expanded_W49_annihilated"])
        self.assertEqual(
            self.a["q6_expanded_normalized_adjacency_spectrum"][-1],
            ["0", 49])
        self.assertEqual(
            self.a["q6_expanded_normalized_laplacian_spectrum"][-1],
            ["1", 49])

    def test_t372_trivial_block_exact_characteristic(self):
        c = self.a["coupled_operator_trivial_characteristic"]
        self.assertEqual(c["trace"], "27/7")
        self.assertEqual(c["determinant"], "11/7")
        self.assertEqual(c["discriminant"], "421/49")
        self.assertEqual(c["eigenvalues"],
                         ["(27-sqrt(421))/14", "(27+sqrt(421))/14"])
        self.assertEqual(c["multiplicity_each"], 1)

    def test_t372_V6_block_exact_characteristic(self):
        c = self.a["coupled_operator_V6_characteristic"]
        self.assertEqual(c["trace"], "69/7")
        self.assertEqual(c["determinant"], "1282/63")
        self.assertEqual(c["discriminant"], "6953/441")
        self.assertEqual(c["eigenvalues"],
                         ["(207-sqrt(6953))/42", "(207+sqrt(6953))/42"])
        self.assertEqual(c["multiplicity_each"], 6)

    def test_t372_operator_positive_and_dimension_14(self):
        self.assertTrue(self.a["coupled_operator_positive"])
        self.assertEqual(self.a["coupled_operator_dimension"], 14)

    def test_operator_scopes_are_kept_distinct(self):
        self.assertIn("not the cubical Hodge Laplacian",
                      self.a["coupled_operator_scope"])
        self.assertIn("expanded incidence graph",
                      self.a["normalized_operator_scope"])


if __name__ == "__main__":
    unittest.main()
