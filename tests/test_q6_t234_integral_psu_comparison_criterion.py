import unittest

from audits.q6_t234_integral_psu_comparison_criterion import audit


class T234IntegralPsuComparisonCriterionTests(unittest.TestCase):
    def test_mapping_cone_and_chain_map_identities(self):
        result = audit()
        self.assertTrue(result["chain_complex_identity"])
        self.assertTrue(result["chain_map_identity"])
        self.assertTrue(result["mapping_cone_square_zero"])

    def test_wall_period_constraint(self):
        result = audit()
        self.assertEqual(result["wall_functional_primitive_witness"], 1)
        self.assertEqual(result["orientation_wall_period"], -30)
        self.assertEqual(result["orthogonal_component_period"], 0)
        self.assertEqual(result["compatible_target_period"], -30)

    def test_no_psu_target_is_fabricated(self):
        result = audit()
        self.assertIn("no PSU target supplied", result["scope"])


if __name__ == "__main__":
    unittest.main()
