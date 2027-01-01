import unittest
from scripts.audit_geom_bb_19_binocular_orientation_line import audit

class GeomBB19Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.result=audit()
    def test_determinant_line_is_sign(self):
        self.assertEqual(self.result["det_standard_equals_sign_checks"],24)
    def test_twist_is_proper_rotation(self):
        self.assertEqual(self.result["twisted_SO3_determinant_checks"],24)
    def test_sign_is_a_character(self):
        self.assertEqual(self.result["sign_multiplicativity_checks"],24**2)
    def test_eye_swap_restriction(self):
        self.assertEqual(self.result["transposition_C2_restrictions"],6)
    def test_geometric_completion_is_not_overclaimed(self):
        self.assertIn("only a C2 restriction",self.result["geometric_boundary"])

if __name__=="__main__": unittest.main()
