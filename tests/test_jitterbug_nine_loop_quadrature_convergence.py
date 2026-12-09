import unittest
import numpy as np
from audits.jitterbug_nine_loop_mutual_inductance import build_nine_loop_run
from audits.jitterbug_nine_loop_quadrature_convergence import run_quadrature_audit

class TestJitterbugQuadratureConvergence(unittest.TestCase):
    def test_optional_matrix_sequence_is_symmetric_and_shape_consistent(self):
        report = build_nine_loop_run(
            ds=0.24, source_segments=48, subdivisions_per_triangle_edge=2,
            source_turns=6, receiver_turns=2, include_inductance_matrices=True)
        matrices = np.asarray(report["inductance_matrices_H"])
        self.assertEqual(matrices.ndim, 3)
        self.assertEqual(matrices.shape[1:], (9, 9))
        self.assertLess(float(np.max(np.abs(matrices - matrices.transpose(0, 2, 1)))), 1e-14)

    def test_refinement_audit_reports_zero_reference_error_and_energy_identity(self):
        report = run_quadrature_audit(
            levels=((48, 2), (64, 3)), ds=0.24,
            source_turns=6, receiver_turns=2)
        self.assertEqual(len(report["records"]), 2)
        self.assertAlmostEqual(
            report["records"][-1]["relative_matrix_sequence_frobenius_error_vs_finest"],
            0.0, places=14)
        self.assertTrue(all(r["relative_energy_balance_residual"] < 1e-9
                            for r in report["records"]))

if __name__ == "__main__":
    unittest.main()
