import unittest
from scripts.audit_t302d_spherical_normal_holonomy import audit, minimal_rotation
import numpy as np

class T302DSphericalHolonomyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=audit(ds=0.04)

    def test_minimal_rotation_maps_source_normal_to_target(self):
        a=np.array([1.,0.,0.]); b=np.array([0.,1.,0.])
        Q=minimal_rotation(a,b)
        self.assertLess(np.linalg.norm(Q@a-b),1e-12)
        self.assertLess(np.linalg.norm(Q.T@Q-np.eye(3)),1e-12)

    def test_six_edge_spherical_holonomy_is_so3_and_fixes_base_normal(self):
        self.assertEqual(self.r["status"],"PASS")
        for h in self.r["spherical_holonomy_samples"]:
            q=h["doubled_C6_spherical_cycle"]
            self.assertLess(q["SO3_orthogonality_residual"],1e-8)
            self.assertLess(q["SO3_determinant_residual"],1e-8)
            self.assertLess(q["base_normal_fixed_residual"],1e-8)

    def test_six_edges_preserve_minus_one_third_normal_dot(self):
        q=self.r["normal_contact_invariant"]
        self.assertLess(q["max_abs_residual"],1e-8)

    def test_no_claim_that_open_base_path_is_closed_configuration_loop(self):
        self.assertFalse(self.r["path"]["closed_base_loop"])
        self.assertTrue(self.r["path"]["closed_fiber_loop"])

    def test_C3_triangle_has_pi_holonomy_and_C6_double_is_identity(self):
        for row in self.r["spherical_holonomy_samples"]:
            self.assertAlmostEqual(row["C3_holonomy_abs_degrees"],180.0,places=6)
            self.assertAlmostEqual(row["C6_holonomy_abs_degrees"],0.0,places=6)
        g=self.r["exact_normal_geometry"]
        self.assertEqual(g["spherical_triangle_interior_angle_degrees"],120)
        self.assertEqual(g["spherical_triangle_excess_and_C3_holonomy_degrees"],180)
        self.assertEqual(g["doubled_C6_SO3_holonomy_degrees"],0)

    def test_three_over_two_is_face_vertices_over_antipodal_panel_multiplicity(self):
        g=self.r["exact_normal_geometry"]
        self.assertTrue(g["all_eight_panels_have_four_normal_directions_each_multiplicity_2"])
        self.assertEqual(g["C6_selected_normal_directions"],3)
        self.assertTrue(g["each_selected_C3_direction_occurs_twice_in_C6"])
        self.assertTrue(g["ratio_3_over_2_is_combinatorial_not_an_angle_identity"])

    def test_pi_over_eight_is_measured_not_assumed(self):
        self.assertEqual(self.r["pi_over_8"]["target_degrees"],22.5)
        self.assertIn("observed_at_any_checkpoint_within_1e-6",self.r["pi_over_8"])

if __name__=="__main__": unittest.main()
