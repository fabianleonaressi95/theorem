import unittest

import numpy as np

from audits.jitterbug_q6_flux_a_posteriori import (
    flux_curvature_indicator,
    run_flux_a_posteriori_audit,
)


class JitterbugFluxAPosterioriTests(unittest.TestCase):
    def test_quadratic_flux_recovers_exact_linear_interpolation_error(self):
        times = np.array([0.0, 0.1, 0.35, 0.8, 1.0])
        flux = np.column_stack((times**2, -2.0*times**2))
        report = flux_curvature_indicator(times, flux)
        expected = np.diff(times)**2/4.0
        np.testing.assert_allclose(
            report["estimated_flux_interpolation_error_Wb_turn"][:, 0],
            expected, rtol=1e-12, atol=1e-14)
        np.testing.assert_allclose(
            report["estimated_flux_interpolation_error_Wb_turn"][:, 1],
            2.0*expected, rtol=1e-12, atol=1e-14)

    def test_linear_flux_has_zero_curvature_indicator(self):
        times = np.array([0.0, 0.2, 0.7, 1.0])
        flux = np.column_stack((3.0*times+2.0, -times))
        report = flux_curvature_indicator(times, flux)
        self.assertEqual(report["max_flux_indicator_Wb_turn"], 0.0)
        self.assertEqual(report["max_emf_indicator_V"], 0.0)

    def test_actual_jitterbug_flux_history_produces_ranked_intervals(self):
        report = run_flux_a_posteriori_audit(
            ds=0.32, source_segments=64, quadrature_order=3,
            relative_indicator_tolerance=1e-8)
        indicator = report["indicator"]
        selection = report["refinement_selection"]
        self.assertGreater(indicator["max_flux_indicator_Wb_turn"], 0.0)
        self.assertEqual(selection["total_interval_count"],
                         report["parameters"]["frames"]-1)
        self.assertGreaterEqual(selection["marked_interval_count"], 1)
        self.assertTrue(np.isfinite(
            report["circuit_diagnostics"]["energy_balance_abs_error_J"]))

    def test_rejects_nonmonotone_time(self):
        with self.assertRaises(ValueError):
            flux_curvature_indicator([0.0, 0.2, 0.1],
                                     np.zeros((3, 2)))


if __name__ == "__main__":
    unittest.main()
