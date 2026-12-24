import unittest
from audits.q6_t230_orientation_cover_two_sheet_map import audit

class T230OrientationCoverTwoSheetMapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=audit()

    def test_orientation_cover_and_interface(self):
        self.assertEqual(self.r["orientation_cover_f_vector"],(40,180,120))
        self.assertEqual(self.r["interface_graph"],"J(6,3)")
        self.assertEqual(self.r["interface_vertices"],20)
        self.assertEqual(self.r["shared_diagonals"],90)
        self.assertTrue(self.r["each_diagonal_has_two_lifted_edges"])

    def test_integral_chain_map_on_all_lifted_faces(self):
        self.assertEqual(self.r["lifted_face_chain_map_checks"],120)
        self.assertTrue(self.r["all_fillings_integral"])
        self.assertEqual(self.r["positive_lifts_fill_in"],"D_minus")
        self.assertEqual(self.r["negative_lifts_fill_in"],"D_plus")
        self.assertTrue(self.r["all_lower_fill_cells_in_D_minus"])
        self.assertTrue(self.r["all_upper_fill_cells_in_D_plus"])

    def test_nonzero_relative_orientation_class(self):
        self.assertTrue(self.r["orientation_fundamental_image_is_cycle"])
        self.assertTrue(self.r["relative_orientation_class_nonzero"])
        self.assertGreater(self.r["relative_image_support_cells"],0)
        self.assertGreater(self.r["relative_image_l1_norm"],0)
        self.assertEqual(self.r["relative_target"],"(D,A0)")

if __name__=="__main__":
    unittest.main()
