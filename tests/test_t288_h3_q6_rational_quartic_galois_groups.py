import unittest

from audits.t288_h3_q6_rational_quartic_galois_groups import audit


class T288Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_four_rational_quartic_factors_are_certified(self):
        factors = self.result["quartic_factors"]
        self.assertEqual(len(factors), 4)
        for factor in factors:
            self.assertEqual(factor["degree"], 4)
            self.assertEqual(factor["coefficient_field"], "Q")
            self.assertTrue(factor["irreducible_over_Q"])
            self.assertTrue(factor["transitive_action"])

    def test_galois_groups_and_splitting_degrees(self):
        for factor in self.result["quartic_factors"]:
            order = factor["galois_group_order"]
            self.assertIn(order, (4, 8, 12, 24))
            self.assertEqual(factor["splitting_field_degree_over_Q"], order)
            self.assertTrue(factor["galois_group_generators"])

    def test_extension_tasks_remain_explicitly_open(self):
        scope = self.result["scope"]
        self.assertEqual(scope["explicit_splitting_field_generators"], "OPEN")
        self.assertEqual(scope["Qsqrt5_cubic_splitting_fields"], "OPEN")
        self.assertEqual(scope["eigenvectors_over_splitting_fields"], "OPEN")
        self.assertEqual(scope["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
