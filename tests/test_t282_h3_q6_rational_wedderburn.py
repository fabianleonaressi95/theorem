import unittest
from audits.t282_h3_q6_rational_wedderburn import audit

class T282RationalWedderburnTests(unittest.TestCase):
    def test_exact_character_orthogonality(self):
        result = audit()
        self.assertTrue(result["character_orthogonality_exact"])

    def test_rational_dimension_and_center(self):
        result = audit()
        self.assertEqual(result["H3_rational_Wedderburn_dimension"], 120)
        self.assertEqual(result["total_factor_dimension"], 120)
        self.assertEqual(result["H3_center_dimension_from_rational_centers"], 10)

    def test_galois_pair_is_one_rational_block(self):
        result = audit()
        block = next(x for x in result["rational_Wedderburn_factors"]
                     if x["center_field"] == "Q(sqrt(5))")
        self.assertEqual(block["matrix_size"], 3)
        self.assertEqual(block["rational_dimension_each"], 18)
        self.assertEqual(block["multiplicity"], 2)

    def test_class_sizes_match_t281(self):
        self.assertTrue(audit()["T281_class_sizes_match_A5_x_C2"])

if __name__ == "__main__":
    unittest.main()
