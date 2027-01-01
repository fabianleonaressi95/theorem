import unittest
from scripts.audit_geom_bb_18_fano_local_s4_majorana import audit

class GeomBB18Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=audit()
    def test_restriction(self):
        self.assertEqual(self.r["restriction"],"V6|S4 = 1 + 2 + 3_std")
        self.assertEqual(self.r["S4_class_counts"]["(1, 1, 1, 1)"],1)
        self.assertEqual(self.r["S4_class_counts"]["(2, 1, 1)"],6)
        self.assertEqual(self.r["S4_class_counts"]["(2, 2)"],3)
        self.assertEqual(self.r["S4_class_counts"]["(3, 1)"],8)
        self.assertEqual(self.r["S4_class_counts"]["(4,)"],6)
    def test_orientation_twist(self):
        self.assertEqual(self.r["proper_rotation_twist"],"rho = sign tensor 3_std")
        self.assertEqual(self.r["distinct_local_SO3_rotations"],24)
    def test_majorana_bundle_covariance(self):
        self.assertEqual(self.r["covariance_checks"],24**3)
    def test_diagonal_fixed_complex_structure(self):
        self.assertEqual(self.r["diagonal_fixed_complex_structure_checks"],24)
    def test_channel_swap_lift(self):
        self.assertIn("S^2=-I",self.r["oriented_swap"])
        self.assertIn("S0^2=I",self.r["unsigned_swap"])

if __name__=="__main__": unittest.main()
