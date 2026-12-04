import unittest
import numpy as np

from audits.jitterbug_nonuniform_triangular_flux import (
    triangle_quadrature, build_nonuniform_panel_flux_run,
)


class TestNonuniformTriangularPanelFlux(unittest.TestCase):
    def test_triangle_quadrature_area_and_constant_integrand(self):
        tri = np.array([[0., 0., 0.], [2., 0., 0.], [0., 1., 0.]])
        for order in (3, 7):
            points, weights, avec = triangle_quadrature(tri, order)
            self.assertEqual(points.shape, (order, 3))
            self.assertAlmostEqual(float(weights.sum()), 1.0, places=13)
            self.assertAlmostEqual(float(np.linalg.norm(avec)), 1.0, places=13)

    def test_source_field_motion_and_symmetric_split(self):
        report = build_nonuniform_panel_flux_run(
            ds=0.25, edge_length_m=0.1, speed_m_s=0.02, turns=20,
            source_radius_m=0.2, source_segments=96,
            source_dc_current_A=1.0, source_ac_amplitude_A=0.2,
            source_frequency_hz=1.7, quadrature_order=7)
        self.assertEqual(report["counts"]["panels"], 8)
        self.assertEqual(report["counts"]["vertices"], 12)
        self.assertLess(report["max_panel_edge_length_residual_m"], 1e-12)
        self.assertLess(report["max_panel_area_variation_m2"], 1e-12)
        self.assertGreater(report["max_abs_flux_linkage_Wb_turn"], 0.0)
        self.assertGreater(
            report["max_abs_emf_from_panel_motion_through_gradient_V"], 0.0)
        self.assertGreater(report["max_abs_emf_from_source_time_variation_V"], 0.0)
        self.assertLess(report["max_flux_increment_split_residual_Wb_turn"], 1e-12)
        self.assertLess(report["max_emf_split_residual_V"], 1e-10)

    def test_static_source_has_zero_source_time_component(self):
        report = build_nonuniform_panel_flux_run(
            ds=0.3, source_segments=64, source_ac_amplitude_A=0.0,
            source_frequency_hz=0.0, quadrature_order=3)
        self.assertEqual(report["max_abs_emf_from_source_time_variation_V"], 0.0)


if __name__ == "__main__":
    unittest.main()
