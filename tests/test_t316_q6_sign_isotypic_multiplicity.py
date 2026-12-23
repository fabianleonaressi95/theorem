import unittest

from scripts.audits.t316_q6_sign_isotypic_multiplicity import build_audit


class T316Q6SignIsotypicMultiplicityTest(unittest.TestCase):
    def test_exact_sign_multiplicity_is_seven(self):
        result = build_audit()
        self.assertEqual(result["group_order"], 24)
        self.assertEqual(result["cubical_chain_dimensions_C0_C1_C2"], [64, 192, 240])
        self.assertEqual(result["dim_H2_Q6_two_skeleton"], 111)
        self.assertEqual(result["sign_inner_product_numerator"], 168)
        self.assertEqual(result["sign_isotypic_multiplicity_over_Q"], 7)
        self.assertEqual(result["sign_isotypic_dimension"], 7)


if __name__ == "__main__":
    unittest.main()
