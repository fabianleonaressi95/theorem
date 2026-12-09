"""Tests for the Case-3 nullspace metric feasibility solver."""
import unittest
import numpy as np

from scripts.audit_vesica_jitterbug_case3_metric_solver import (
    prepare, residual_and_jacobian, solve_sample, unpack,
)


class Case3MetricSolverTests(unittest.TestCase):
    def test_svd_nullspace_and_incidence_residual(self):
        _data, A, N, pairs, _singular = prepare(0.8, 1.25)
        self.assertEqual(A.shape, (24, 44))
        self.assertEqual(N.shape, (44, 20))
        self.assertLess(np.linalg.norm(A @ N, ord=np.inf), 1e-10)
        self.assertEqual(pairs.shape, (24, 2))
        self.assertTrue(np.allclose(N.T @ N, np.eye(20), atol=1e-10))

    def test_analytic_jacobian_matches_finite_difference(self):
        _data, _A, N, pairs, _singular = prepare(0.8, 1.25)
        z = np.linspace(-0.2, 0.2, 20)
        _r, J = residual_and_jacobian(z, N, pairs)
        eps = 1e-6
        Jfd = np.column_stack([
            (residual_and_jacobian(z + eps*np.eye(20)[k], N, pairs)[0]
             - residual_and_jacobian(z - eps*np.eye(20)[k], N, pairs)[0])/(2*eps)
            for k in range(20)
        ])
        self.assertLess(np.max(np.abs(J - Jfd)), 2e-6)

    def test_search_is_deterministic_and_epistemically_bounded(self):
        a = solve_sample(0.8, 1.25, starts=1, max_nfev=8, seed=77)
        b = solve_sample(0.8, 1.25, starts=1, max_nfev=8, seed=77)
        self.assertEqual(a["status"], b["status"])
        self.assertAlmostEqual(a["best_attempt"]["cost"], b["best_attempt"]["cost"], places=12)
        self.assertIn(a["status"], {
            "FEASIBLE_NUMERICALLY_VERIFIED", "NO_ROOT_FOUND_IN_SEARCH",
            "UNRESOLVED_NUMERICAL",
        })
        if a["status"] == "NO_ROOT_FOUND_IN_SEARCH":
            self.assertIn("not a proof", a["epistemic_note"])


if __name__ == "__main__":
    unittest.main()
