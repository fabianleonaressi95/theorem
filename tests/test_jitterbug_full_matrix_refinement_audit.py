import unittest

import numpy as np

from audits.jitterbug_full_matrix_refinement_audit import matrix_difference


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

    def test_matrix_difference_flags_negative_sampled_eigenvalue(self):
        reference = np.array([[[1.0, 0.0], [0.0, -0.01]]])
        result = matrix_difference(reference, reference)
        self.assertFalse(result["reference_positive_semidefinite_at_sampled_frames"])
        self.assertFalse(result["candidate_positive_semidefinite_at_sampled_frames"])


if __name__ == "__main__":
    unittest.main()
