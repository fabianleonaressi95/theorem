import unittest

from audits.jitterbug_receiver_refinement import run_receiver_refinement_audit


class TestJitterbugReceiverRefinement(unittest.TestCase):
    def test_paired_receiver_refinement_reports_both_modes(self):
        result = run_receiver_refinement_audit(
            levels=(2, 3), source_segments=32, ds=0.24,
            source_turns=2, receiver_turns=2, core_radius_m=0.005)
        self.assertEqual(len(result["records"]), 2)
        row = result["records"][0]
        self.assertEqual(row["receiver_segments_per_loop"], 6)
        for key in ("baseline_receiver_self_min_H",
                    "corrected_receiver_self_min_H",
                    "baseline_minimum_eigenvalue_H",
                    "corrected_minimum_eigenvalue_H",
                    "baseline_matrix_error_vs_finest",
                    "corrected_matrix_error_vs_finest",
                    "corrected_to_baseline_runtime_ratio"):
            self.assertIn(key, row)
        self.assertGreater(row["baseline_wall_time_s"], 0)
        self.assertGreater(row["corrected_wall_time_s"], 0)


if __name__ == "__main__":
    unittest.main()
