import unittest

from scripts.audit_geom_bb_20_zuliani_a1_pascal import audit


class GeomBB20Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_normal_form_and_discriminant(self):
        self.assertEqual(self.result["normal_form"], "X^2 + y*z - u")
        self.assertEqual(self.result["discriminant"], "a^2 + 4*b = 0")

    def test_A1_and_Kodaira_Spencer(self):
        self.assertEqual(self.result["T1_dimension"], 1)
        self.assertTrue(self.result["KS_surjective"])
        self.assertEqual(self.result["KS_classes_at_origin"]["d/da"], "0")

    def test_flatness_scope_is_explicit(self):
        self.assertIn("free basis", self.result["flatness_certificate"])
        self.assertIn("four-equation ideal", self.result["scope_warning"])

    def test_projective_quadric_and_boundary_conic(self):
        self.assertEqual(self.result["projective_quadric_determinant"], "-u/4")
        self.assertTrue(self.result["smooth_for_u_nonzero"])
        self.assertEqual(self.result["unique_vertex_for_u_zero"], "[0:0:0:1]")

    def test_pascal_identity_exact(self):
        self.assertTrue(self.result["pascal_symbolic_identity"])
        self.assertEqual(self.result["pascal_determinant"], "0")

    def test_physical_cycle_dimension_not_conflated(self):
        self.assertIn("A1 surface", self.result["physical_boundary"])
        self.assertIn("conifold", self.result["physical_boundary"])


if __name__ == "__main__":
    unittest.main()
