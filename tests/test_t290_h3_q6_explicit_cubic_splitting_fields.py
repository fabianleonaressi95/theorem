import unittest

from audits.t290_h3_q6_explicit_cubic_splitting_fields import audit


class T290Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_four_explicit_splitting_fields(self):
        records = self.result["splitting_fields"]
        self.assertEqual(len(records), 4)
        for record in records:
            self.assertEqual(record["primitive_polynomial_degree"], 6)
            self.assertTrue(record["primitive_polynomial_irreducible_over_base_field"])
            self.assertEqual(record["splitting_field_degree_over_base_field"], 6)
            self.assertEqual(record["splitting_field_degree_over_Q"], 12)
            self.assertIn("alpha +", record["primitive_element"])

    def test_tower_generators_are_explicit(self):
        for record in self.result["splitting_fields"]:
            self.assertEqual(len(record["tower_generators"]), 2)
            self.assertIn("delta^2", record["tower_generators"][1])

    def test_remaining_joint_field_questions_are_open(self):
        scope = self.result["scope"]
        self.assertEqual(scope["joint_normal_closure_over_Q"], "OPEN")
        self.assertEqual(scope["relations_between_the_four_splitting_fields"], "OPEN")
        self.assertEqual(scope["eigenvectors_over_splitting_fields"], "OPEN")
        self.assertEqual(scope["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
