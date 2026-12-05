import unittest
from unittest.mock import patch

import numpy as np

from audits.jitterbug_full_matrix_refinement_audit import (\n    matrix_difference, run_full_matrix_refinement_audit,\n)


class TestJitterbugFullMatrixRefinementAudit(unittest.TestCase):
    def test_matrix_difference_detects_full_matrix_and_spectral_change(self):
        reference = np.array([[[2.0, 0.2], [0.2, 1.0]]])
        candidate = np.array([[[2.0, 0.1], [0.1, 1.0]]])
        result = matrix_difference(reference, candidate)
        self.assertGreater(result["relative_frobenius_change"], 0.0)
        self.assertGreater(result["maximum_absolute_entry_change_H"], 0.0)
        self.assertGreater(result["maximum_relative_eigenvalue_change"], 0.0)

    def test_matrix_difference_rejects_mismatched_shapes(self):
        with self.assertRaises(ValueError):
            matrix_difference(np.eye(2)[None, ...], np.eye(3)[None, ...])

    @patch("audits.jitterbug_full_matrix_refinement_audit.build_nine_loop_run")
    def test_refinement_runner_compares_all_four_grid_points(self, mocked_run):
        calls = {"count": 0}

        def fake_run(**kwargs):
            calls["count"] += 1
            matrix = np.eye(9)[None, :, :] * (1.0 + 0.01 * calls["count"])
            return {
                "inductance_matrices_H": matrix.tolist(),
                "energy": {"relative_balance_residual": 1e-14},
            }

        mocked_run.side_effect = fake_run
        result = run_full_matrix_refinement_audit(
            ds=0.5, source_segments=(32, 48),
            receiver_subdivisions=(1, 2),
        )
        self.assertEqual(mocked_run.call_count, 4)
        self.assertEqual(len(result["runs"]), 4)
        self.assertEqual(len(result["comparisons"]), 5)
        self.assertEqual(result["status"], "FINITE-LEVEL NUMERICAL REFINEMENT STUDY; not a continuum theorem")

    def test_matrix_difference_flags_negative_sampled_eigenvalue(self):
        reference = np.array([[[1.0, 0.0], [0.0, -0.01]]])
        result = matrix_difference(reference, reference)
        self.assertFalse(result["reference_positive_semidefinite_at_sampled_frames"])
        self.assertFalse(result["candidate_positive_semidefinite_at_sampled_frames"])


if __name__ == "__main__":
    unittest.main()
