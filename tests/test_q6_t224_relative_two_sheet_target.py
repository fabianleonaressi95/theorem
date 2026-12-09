import unittest

from audits.q6_t224_relative_two_sheet_target import audit


class TestT224RelativeTwoSheetTarget(unittest.TestCase):
    def test_johnson_interface(self):
        result = audit()
        self.assertEqual(result["interface"]["graph"], "J(6,3)")
        self.assertEqual(result["interface"]["vertices"], 20)
        self.assertEqual(result["interface"]["edges"], 90)
        self.assertEqual(result["interface"]["degree_min"], 9)
        self.assertEqual(result["interface"]["degree_max"], 9)
        self.assertEqual(result["interface"]["cycle_rank"], 71)
        self.assertTrue(result["interface"]["connected"])

    def test_two_sheet_and_relative_counts(self):
        result = audit()
        self.assertEqual(result["lower_sheet_f_vector"], (42, 186, 165))
        self.assertEqual(result["upper_sheet_f_vector"], (42, 186, 165))
        self.assertEqual(result["relative_subcomplex_A0_f_vector"], (42, 96, 75))
        self.assertEqual(result["union_f_vector"], (64, 282, 330))

    def test_chain_map_on_every_original_square(self):
        result = audit()
        self.assertEqual(result["subdivision_chain_identity_checks"], 240)
        self.assertTrue(result["relative_chain_map_preserves_interface_edges"])
        self.assertTrue(result["intersection_is_exactly_interface_graph"])
        self.assertTrue(result["all_192_original_edges_preserved"])
        self.assertTrue(result["sheet_face_intersection_empty"])


if __name__ == "__main__":
    unittest.main()
