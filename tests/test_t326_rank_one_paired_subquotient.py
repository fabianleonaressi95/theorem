import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts", "audits"))
from t326_rank_one_paired_subquotient import audit


class T326RankOnePairedSubquotientTests(unittest.TestCase):
    def test_marked_line_and_dual_quotient(self):
        data = audit()
        self.assertEqual(data["marked_vertex"], "v2")
        self.assertEqual(data["B1_dimension"], 9)
        self.assertEqual(data["B2_dimension"], 9)
        self.assertEqual(data["degree2_socle_dimension"], 6)
        self.assertEqual(data["marked_line_dimension"], 1)
        self.assertEqual(data["Ann_line_dimension_in_A2"], 14)
        self.assertEqual(data["Ann_line_dimension_in_B2"], 8)
        self.assertEqual(data["rank_one_quotient_dimension"], 1)
        self.assertEqual(
            data["dual_representative_in_A2_quotient_basis"],
            ["0", "72", "100", "0", "48", "60", "-7", "8", "0", "0", "0", "0", "39", "0", "0"],
        )
        self.assertEqual(data["pairing_vector_B_times_beta"], ["1"] + ["0"] * 8)

    def test_compatibility_with_elliptic_hodge_line_dimensions(self):
        data = audit()
        self.assertEqual(data["Giesler_Hodge_dimensions"], [1, 1])
        self.assertIn("paired subquotient", data["comparison_status"])


if __name__ == "__main__":
    unittest.main()
