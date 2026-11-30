import unittest
import numpy as np

from audits.q6_unitary_filtration_orbit import (
    anti_twin_matrix, conditional_projections, q6_states, run_audit,
)


class TestQ6UnitaryFiltrationOrbit(unittest.TestCase):
    def test_uniform_exact_finite_audit(self):
        result = run_audit()
        self.assertTrue(all(result["checks"].values()))
        self.assertEqual(result["joint_sectors"], 14)

    def test_weighted_measure_anti_twin_invariant(self):
        states = q6_states()
        # Positive density depending only on the first three bits is AT-invariant.
        raw = np.asarray([1.0 + sum(row[:3]) for row in states])
        mu = raw / raw.sum()
        _, _, E = conditional_projections(mu)
        T = anti_twin_matrix(states)
        W = np.diag(mu)
        for p in E:
            self.assertTrue(np.allclose(W @ p, p.T @ W))
            self.assertTrue(np.allclose(T @ p, p @ T))
            U = 2 * p - np.eye(64)
            self.assertTrue(np.allclose(U.T @ W @ U, W))

    def test_noninvariant_measure_breaks_anti_twin_unitarity(self):
        states = q6_states()
        T = anti_twin_matrix(states)
        raw = np.arange(1, 65, dtype=float)
        mu = raw / raw.sum()
        self.assertFalse(np.allclose(T.T @ np.diag(mu) @ T, np.diag(mu)))


if __name__ == "__main__":
    unittest.main()
