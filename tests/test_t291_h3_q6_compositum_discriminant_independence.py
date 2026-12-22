import unittest

from audits.t291_h3_q6_compositum_discriminant_independence import (
    audit, is_square_pair, qsqrt5_pair,
)
from sympy import Rational, sqrt


class T291Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_square_class_independence(self):
        self.assertEqual(self.result["discriminant_square_class_rank"], 4)
        self.assertEqual(self.result["number_of_nonempty_subset_products_checked"], 15)
        self.assertEqual(self.result["nontrivial_dependencies"], [])
        self.assertFalse(any(
            item["product_is_square_in_Qsqrt5"]
            for item in self.result["subset_square_class_checks"]
        ))

    def test_quadratic_field_square_test(self):
        self.assertTrue(is_square_pair(qsqrt5_pair(Rational(5))))
        self.assertTrue(is_square_pair(qsqrt5_pair((3 + sqrt(5)) / 2)))
        self.assertFalse(is_square_pair(qsqrt5_pair(Rational(2))))
        self.assertFalse(is_square_pair(qsqrt5_pair((1 + sqrt(5)) / 2)))

    def test_relative_compositum_is_direct_product(self):
        compositum = self.result["compositum"]
        self.assertEqual(compositum["relative_galois_group"], "S3 x S3 x S3 x S3")
        self.assertEqual(compositum["relative_galois_group_order"], 1296)
        self.assertEqual(compositum["compositum_degree_over_Qsqrt5"], 1296)
        self.assertEqual(compositum["compositum_degree_over_Q"], 2592)
        self.assertTrue(compositum["linearly_disjoint_over_base_field"])

    def test_galois_conjugate_discriminants(self):
        self.assertEqual(
            self.result["galois_conjugate_discriminant_checks"],
            {"+": True, "-": True},
        )

    def test_absolute_extension_structure_remains_open(self):
        self.assertEqual(
            self.result["scope"]["absolute_Galois_group_extension_structure_over_Q"],
            "OPEN",
        )


if __name__ == "__main__":
    unittest.main()
