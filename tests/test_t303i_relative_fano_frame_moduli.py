import unittest
from scripts.audit_t303i_relative_fano_frame_moduli import audit

class T303iRelativeFanoFrameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=audit()
        cls.e=cls.report["exact"]

    def test_relative_frame_orbit(self):
        self.assertEqual(self.e["GL3_2_order"],168)
        self.assertEqual(self.e["independent_product_order"],28224)
        self.assertEqual(self.e["relative_frame_identifications"],168)
        self.assertEqual(self.e["product_orbit_of_relative_frames"],168)

    def test_fixed_matching_has_diagonal_stabilizer(self):
        self.assertEqual(self.e["identity_matching_stabilizer_order"],168)
        self.assertTrue(self.e["identity_matching_stabilizer_is_diagonal"])

    def test_all_relative_matchings_have_conjugate_diagonal_stabilizers(self):
        self.assertTrue(self.e["every_matching_stabilizer_order_168"])
        self.assertTrue(self.e["orbit_stabilizer_check"])

    def test_fano_incidence_in_each_copy(self):
        self.assertEqual(self.e["Fano_lines_per_copy"],7)
        self.assertEqual(self.e["independent_incidence_preservation_checks"],168)

    def test_geometry_remains_open(self):
        self.assertEqual(self.report["epistemic"]["geometric_realization_by_Jitterbug_frames"],"OPEN")

if __name__=="__main__":
    unittest.main()
