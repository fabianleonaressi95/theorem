import unittest

from audits.t289_h3_q6_relative_cubic_galois import (
    audit, is_square_in_qsqrt5, rational_square_root,
)
from sympy import Rational, sqrt


class T289Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_square_decision_in_quadratic_field(self):
        self.assertTrue(is_square_in_qsqrt5(Rational(5)))
        self.assertTrue(is_square_in_qsqrt5((3 + sqrt(5)) / 2))
        self.assertFalse(is_square_in_qsqrt5((1 + sqrt(5)) / 2))
        self.assertFalse(is_square_in_qsqrt5(Rational(2)))
        self.assertEqual(rational_square_root(Rational(49, 64)), Rational(7, 8))
        self.assertIsNone(rational_square_root(Rational(2)))

    def test_four_cubics_are_irreducible_and_separable(self):
        records = self.result["cubic_blocks"]
        self.assertEqual(len(records), 4)
        for record in records:
            self.assertEqual(record["degree"], 3)
            self.assertEqual(record["coefficient_field"], "Q(sqrt(5))")
            self.assertTrue(record["irreducible_over_base_field"])
            self.assertNotEqual(record["discriminant_in_base_field"], "0")

    def test_relative_galois_group_and_field_degrees(self):
        for record in self.result["cubic_blocks"]:
            self.assertIn(record["relative_galois_group"], ("C3", "S3"))
            order = record["relative_galois_group_order"]
            self.assertEqual(order, 3 if record["relative_galois_group"] == "C3" else 6)
            self.assertEqual(record["splitting_field_degree_over_base_field"], order)
            self.assertEqual(record["splitting_field_degree_over_Q"], 2 * order)

    def test_galois_conjugate_cubic_blocks(self):
        self.assertEqual(self.result["galois_conjugacy_checks"], {"+": True, "-": True})

    def test_remaining_tasks_are_open(self):
        scope = self.result["scope"]
        self.assertEqual(scope["explicit_relative_splitting_field_generators"], "OPEN")
        self.assertEqual(scope["joint_normal_closure_over_Q"], "OPEN")
        self.assertEqual(scope["eigenvectors_over_splitting_fields"], "OPEN")
        self.assertEqual(scope["PSU_Anti_Twin_filter"], "OPEN")


if __name__ == "__main__":
    unittest.main()
