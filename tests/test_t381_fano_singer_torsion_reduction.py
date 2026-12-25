import unittest
from fractions import Fraction

from scripts.audits.t381_fano_singer_torsion_reduction import audit


class T381FanoSingerTorsionTests(unittest.TestCase):
    def test_incidence_and_singer(self):
        result = audit()
        self.assertEqual(result["fano_row_degree"], 3)
        self.assertEqual(result["fano_column_degree"], 3)
        self.assertTrue(result["MMt_equals_MtM_equals_2I_plus_J"])
        self.assertTrue(result["fano_incidence_commutes_with_singer"])
        self.assertEqual(result["singer_order"], 7)

    def test_cap_torsion_reduction(self):
        result = audit()
        self.assertEqual(result["north_cap_after_fano"], "9/35")
        self.assertEqual(result["south_cap_after_fano"], "-9/35")
        self.assertEqual(result["north_south_total_after_fano"], "0")

    def test_spectral_channels(self):
        result = audit()
        self.assertEqual(result["uniform_mode_eigenvalue_of_MtM"], 9)
        self.assertEqual(result["sum_zero_mode_eigenvalue_of_MtM"], 2)
        self.assertEqual(result["singular_values_multiplicities"], {"3": 1, "sqrt(2)": 6})

    def test_rational_scaling_and_zero_parameter(self):
        for epsilon in (Fraction(0), Fraction(1, 7), Fraction(-5, 3)):
            result = audit(epsilon)
            self.assertTrue(result["exact_arithmetic"])
            self.assertEqual(result["ordinary_hodge_laplacian_change_from_T380_only"], "0")

    def test_bocher_status_is_not_overclaimed(self):
        result = audit()
        self.assertEqual(result["bochner_with_nontrivial_metric_contorsion"], "OPEN")


if __name__ == "__main__":
    unittest.main()
