import unittest
from scripts.audit_t307_analytic_jitterbug_spin_lift import audit

class T307Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_eight_panels_and_four_axes(self):
        model = self.result["model"]
        self.assertEqual(model["four_unoriented_axes"], 4)
        self.assertEqual(model["triangular_panels"], 8)
        self.assertEqual(model["panel_states_checked"], 1201*8)
        self.assertEqual(model["triangle_edge_checks"], 1201*8*3)

    def test_geometric_residuals(self):
        for residual in self.result["max_residuals"].values():
            self.assertLess(residual, 1e-10)

    def test_single_interval_is_not_a_720_degree_loop(self):
        spin = self.result["spin_lift"]
        self.assertAlmostEqual(spin["ordinary_interval_relative_quaternion_scalar"],0.5,places=12)
        self.assertFalse(spin["ordinary_interval_endpoint_is_minus_one"])
        self.assertTrue(spin["full_2pi_loop_lifts_to_minus_one"])

    def test_panel_angle_and_ellipse_sweep_are_distinct(self):
        self.assertTrue(self.result["angle_ratio_check"]["not_equal"])

    def test_fano_identification_remains_open(self):
        self.assertEqual(self.result["epistemic_boundary"]["identification_with_T306_Fano_frames"],"OPEN")

if __name__=="__main__":
    unittest.main()
