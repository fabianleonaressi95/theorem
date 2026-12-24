import unittest

from audits.q6_t223_two_sheet_throat_subdivision import audit


class TestT223TwoSheetThroatSubdivision(unittest.TestCase):
    def test_exact_counts_and_side_split(self):
        result = audit()
        self.assertEqual(
            result["original_square_partition"],
            {"minus": 75, "plus": 75, "crossing": 90},
        )
        self.assertEqual(result["new_lower_triangles"], 90)
        self.assertEqual(result["new_upper_triangles"], 90)
        self.assertEqual(result["shared_equatorial_diagonals"], 90)
        self.assertEqual(result["refined_2_cells"], 330)
        self.assertEqual(result["refined_1_cells"], 282)

    def test_every_crossing_square_is_split_side_respectingly(self):
        result = audit()
        self.assertTrue(result["side_label_preserved"])
        self.assertTrue(result["each_crossing_square_has_one_lower_and_one_upper_triangle"])
        self.assertTrue(result["shared_diagonal_orientation_cancels"])


if __name__ == "__main__":
    unittest.main()
