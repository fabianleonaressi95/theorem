import unittest
from scripts.audit_geom_naressi_33_projective_cylinder_spin_obstruction import audit

class TestGeomNaressi33(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=audit()
    def test_group_map(self):
        self.assertEqual(self.r["pi1_map"],"Z -> Z2, n -> n mod 2")
        self.assertEqual(self.r["kernel"],"2Z")
        self.assertTrue(self.r["surjective"])
        self.assertFalse(self.r["groups_isomorphic"])
    def test_projective_factorization(self):
        self.assertEqual(self.r["U_squared"],"-I2")
        self.assertFalse(self.r["SU2_rep_factors_through_Z2"])
        self.assertTrue(self.r["projective_rep_factors_through_Z2"])
    def test_spin_obstruction(self):
        self.assertEqual(self.r["w1_L_plus_L"],0)
        self.assertEqual(self.r["w2_L_plus_L"],"a^2 != 0")
        self.assertFalse(self.r["global_spin_on_RP2"])
        self.assertIn("exists",self.r["spin_lift_on_cylinder_loop"])

if __name__=="__main__": unittest.main()
