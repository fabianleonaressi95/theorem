import unittest

from audits.jitterbug_self_quadrature_refinement import run_self_quadrature_audit


class TestJitterbugSelfQuadratureRefinement(unittest.TestCase):
    def test_paired_audit_reports_baseline_corrected_metrics(self):
        result = run_self_quadrature_audit(
            levels=(64, 96), ds=0.24, triangle_subdivisions=2,
            source_turns=2, receiver_turns=2,
            source_pitch_m=1e-4, receiver_pitch_m=1e-4,
            core_radius_m=0.005)
        self.assertEqual(len(result["records"]), 2)
        record = result["records"][0]
        for key in (
            "baseline_wall_time_s", "corrected_wall_time_s",
            "baseline_minimum_eigenvalue_over_frames_H",
            "corrected_minimum_eigenvalue_over_frames_H",
            "baseline_relative_energy_balance_residual",
            "corrected_relative_energy_balance_residual",
            "relative_full_matrix_change_corrected_vs_baseline",
        ):
            self.assertIn(key, record)
        self.assertGreater(record["baseline_wall_time_s"], 0.0)
        self.assertGreater(record["corrected_wall_time_s"], 0.0)


if __name__ == "__main__":
    unittest.main()
