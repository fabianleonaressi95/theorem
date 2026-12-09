import unittest

from audits.q6_t233_integral_orthogonal_splitting import audit


class T233IntegralOrthogonalSplittingTests(unittest.TestCase):
    def test_explicit_unimodular_split(self):
        result = audit()
        self.assertEqual(result["rank"], 91)
        self.assertEqual(result["orthogonal_rank"], 90)
        self.assertEqual(abs(result["splitting_determinant"]), 1)
        self.assertEqual(result["unit_witness_value"] in (-1, 1), True)

    def test_orientation_position_and_index(self):
        result = audit()
        self.assertEqual(result["orientation_pairing"], -30)
        self.assertEqual(result["index_of_Zy_plus_kernel"], 30)
        self.assertEqual(result["orthogonal_component_coordinate_gcd"], 1)
        self.assertTrue(result["orthogonal_component_is_primitive_in_kernel"])
        self.assertEqual(len(result["orientation_class_coordinates_in_split_basis"]), 91)

    def test_psu_comparison_is_not_fabricated(self):
        result = audit()
        self.assertEqual(result["psu_comparison_map"], "UNDEFINED_INPUT")


if __name__ == "__main__":
    unittest.main()
