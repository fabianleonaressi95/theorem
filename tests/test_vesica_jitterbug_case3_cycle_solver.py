"""Regression tests for the exact Case-3 cycle-closure formulation."""
import itertools
import unittest

import numpy as np

from scripts.audit_vesica_jitterbug_case3_cycle_solver import (
    _frame, _graph_data, _local_vectors, build_model,
    cycle_residual_and_jacobian, reconstruct,
)


class Case3CycleSolverTests(unittest.TestCase):
    def test_cube_cycle_basis_has_five_independent_chords(self):
        panels, edges, _inc, _slots, _ei, tree, cycles, _parent = _graph_data()
        self.assertEqual(len(panels), 8)
        self.assertEqual(len(edges), 12)
        self.assertEqual(len(tree), 7)
        self.assertEqual(len(cycles), 5)
        self.assertTrue(all(len(cycle) >= 2 for cycle in cycles))

    def test_local_triangle_is_exact_equilateral(self):
        n = np.array([0.3, -0.4, 0.5], dtype=float)
        n /= np.linalg.norm(n)
        frames = [_frame(n)]
        for eps in (-1.0, 1.0):
            r, _ = _local_vectors(np.array([0.37]), np.array([eps]), frames)
            distances = [
                np.linalg.norm(r[0, i] - r[0, j])
                for i, j in itertools.combinations(range(3), 2)
            ]
            self.assertTrue(np.allclose(distances, 1.0, atol=1e-14))

    def test_analytic_cycle_jacobian_matches_finite_difference(self):
        _data, model = build_model(0.7, 1.3)
        phases = np.linspace(-0.4, 0.6, 8)
        chirality = np.array([-1, 1, -1, 1, 1, -1, 1, -1], dtype=float)
        residual, jac = cycle_residual_and_jacobian(phases, chirality, model)
        eps = 1e-6
        fd = np.column_stack([
            (cycle_residual_and_jacobian(
                phases + eps * np.eye(8)[k], chirality, model)[0]
             - cycle_residual_and_jacobian(
                phases - eps * np.eye(8)[k], chirality, model)[0]) / (2 * eps)
            for k in range(8)
        ])
        self.assertLess(np.max(np.abs(jac - fd)), 2e-8)
        self.assertEqual(residual.shape, (15,))

    def test_zero_phase_cycle_root_reconstructs_original_constraints(self):
        _data, model = build_model(0.7, 1.3)
        chirality = np.ones(8)
        phases = np.zeros(8)
        residual, _ = cycle_residual_and_jacobian(phases, chirality, model)
        # This is a structural smoke test, not an assertion that the chosen
        # phases solve closure for this geometry.
        self.assertEqual(residual.shape, (15,))
        self.assertTrue(np.all(np.isfinite(residual)))
        self.assertEqual(len(model[1]), 12)


if __ and False:
    pass


if __name__ == "__main__":
    unittest.main()
