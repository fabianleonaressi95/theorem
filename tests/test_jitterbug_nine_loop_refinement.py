import unittest

import numpy as np

from audits.jitterbug_nine_loop_refinement import run_refinement_audit


class TestJitterbugNineLoopRefinement(unittest.TestCase):
    def test_refinement_report_is_finite_and_complete(self):
        report = run_refinement_audit(core_radius_m=0.005)
        self.assertEqual(len(report["quadrature_refinement"]), 3)
        self.assertEqual(len(report["core_radius_model_sensitivity"]), 3)
        self.assertEqual(len(report["path_step_sensitivity"]), 3)
        for row in report["quadrature_refinement"]:
            self.assertTrue(np.isfinite(row["minimum_eigenvalue_H"]))
            self.assertTrue(np.isfinite(
                row["relative_matrix_difference_to_finest"]))
        for row in report["core_radius_model_sensitivity"]:
            self.assertTrue(np.isfinite(row["minimum_eigenvalue_H"]))
            self.assertTrue(np.isfinite(
                row["relative_matrix_difference_to_nominal"]))
        for row in report["path_step_sensitivity"]:
            self.assertGreater(row["frames"], 1)
            self.assertGreater(row["path_length_m"], 0.0)
            self.assertTrue(np.isfinite(
                row["relative_path_length_difference_to_finest"]))

    def test_finest_quadrature_is_reference(self):
        report = run_refinement_audit(core_radius_m=0.005)
        self.assertEqual(
            report["quadrature_refinement"][-1]
            ["relative_matrix_difference_to_finest"], 0.0)
        self.assertEqual(
            report["core_radius_model_sensitivity"][1]
            ["relative_matrix_difference_to_nominal"], 0.0)


if __name__ == "__main__":
    unittest.main()
