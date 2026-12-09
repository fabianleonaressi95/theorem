import unittest
from unittest.mock import patch

import numpy as np

from audits.jitterbug_full_matrix_near_correction import (
    run_full_matrix_near_correction_audit,
)


class TestJitterbugFullMatrixNearCorrection(unittest.TestCase):
    def test_paired_modes_report_full_matrix_and_block_metrics(self):
        calls = []

        def fake_build(**kwargs):
            calls.append(kwargs)
            nframes = 2
            matrix = np.repeat(np.eye(9)[None, :, :], nframes, axis=0)
            scale = float(kwargs["subdivisions_per_triangle_edge"]) * 1e-3
            matrix *= 1.0 + scale
            if kwargs["accurate_near_mutual_quadrature"]:
                matrix[:, 0, 1] += 2e-4
                matrix[:, 1, 0] += 2e-4
            return {
                "inductance_matrices_H": matrix.tolist(),
                "matrix": {
                    "max_reciprocity_residual_H": 0.0,
                    "minimum_eigenvalue_H": float(np.linalg.eigvalsh(matrix[0]).min()),
                },
                "energy": {"relative_balance_residual": 1e-13},
            }

        levels = ((32, 2), (40, 3))
        with patch(
            "audits.jitterbug_full_matrix_near_correction.build_nine_loop_run",
            side_effect=fake_build,
        ):
            result = run_full_matrix_near_correction_audit(
                levels=levels, source_turns=2, receiver_turns=2
            )

        self.assertEqual(len(calls), 2 * len(levels))
        self.assertEqual(
            [x["accurate_near_mutual_quadrature"] for x in calls],
            [False, True, False, True],
        )
        self.assertEqual(result["status"].split()[0], "NUMERICALLY_VERIFIED")
        self.assertEqual(len(result["records"]), 2)
        first = result["records"][0]
        self.assertGreater(first["relative_full_sequence_near_correction"], 0.0)
        self.assertGreater(first["near_correction_relative_source_receiver_norm"], 0.0)
        self.assertEqual(first["matrix_dimension"], 9)
        self.assertEqual(first["frames"], 2)

    def test_rejects_single_refinement_level(self):
        with self.assertRaises(ValueError):
            run_full_matrix_near_correction_audit(levels=((64, 3),))


if __name__ == "__main__":
    unittest.main()
