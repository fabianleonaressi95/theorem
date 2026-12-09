import numpy as np

import unittest

from audits.jitterbug_mutual_near_pair_audit import run_mutual_near_pair_audit
from audits.jitterbug_nine_loop_mutual_inductance import _regularized_pair


class TestJitterbugMutualNearPairAudit(unittest.TestCase):
    def test_self_quadrature_corrects_each_adjacent_pair_once_with_endpoint_reduction(self):
        from audits.jitterbug_near_diagonal_quadrature import (
            analytic_reduced_segment_pair_integral,
            regularized_segment_pair_integral,
        )
        from audits.jitterbug_nine_loop_mutual_inductance import MU0

        points = np.array([
            [0.0, 0.0, 0.0],
            [1.0, 0.0, 0.0],
            [0.5, np.sqrt(3.0) / 2.0, 0.0],
        ])
        segments = np.roll(points, -1, axis=0) - points
        loop = (points, segments)
        core = 0.02

        midpoints = points + 0.5 * segments
        delta = midpoints[:, None, :] - midpoints[None, :, :]
        distances = np.sqrt(np.sum(delta * delta, axis=2) + core**2)
        dots = segments @ segments.T
        expected_geometric = float(np.sum(dots / distances))
        for i in range(3):
            old = dots[i, i] / distances[i, i]
            exact = regularized_segment_pair_integral(
                points[i], points[i] + segments[i],
                points[i], points[i] + segments[i], core)
            expected_geometric += exact - old
        # Each of the three unordered adjacent pairs contributes twice,
        # once for each orientation of the self Neumann double integral.
        for i, j in ((0, 1), (1, 2), (0, 2)):
            old = dots[i, j] / distances[i, j]
            exact = analytic_reduced_segment_pair_integral(
                points[i], points[i] + segments[i],
                points[j], points[j] + segments[j], core)
            expected_geometric += 2.0 * (exact - old)

        actual = _regularized_pair(
            loop, loop, core, accurate_self_quadrature=True)
        self.assertAlmostEqual(actual, MU0 / (4.0 * np.pi) * expected_geometric,
                               delta=2e-8 * abs(actual))

    def test_opt_in_changes_safe_off_diagonal_pair_but_not_identical_self_pair(self):
        points_a = np.array([[0.0, 0.0, 0.0]])
        segments_a = np.array([[1.0, 0.0, 0.0]])
        points_b = np.array([[0.0, 0.1, 0.0]])
        segments_b = np.array([[1.0, 0.0, 0.0]])
        loop_a = (points_a, segments_a)
        loop_b = (points_b, segments_b)
        core = 0.01

        mutual_midpoint = _regularized_pair(loop_a, loop_b, core)
        mutual_adaptive = _regularized_pair(
            loop_a, loop_b, core,
            accurate_near_mutual_quadrature=True)
        self.assertNotEqual(mutual_adaptive, mutual_midpoint)

        self_midpoint = _regularized_pair(loop_a, loop_a, core)
        self_with_mutual_flag = _regularized_pair(
            loop_a, loop_a, core,
            accurate_near_mutual_quadrature=True)
        self.assertEqual(self_with_mutual_flag, self_midpoint)

    def test_opt_in_uses_analytic_reduction_for_interior_near_crossing_pair(self):
        angle = np.deg2rad(30.0)
        points_a = np.array([[-0.5, 0.0, 0.0]])
        segments_a = np.array([[1.0, 0.0, 0.0]])
        direction = np.array([np.cos(angle), np.sin(angle), 0.0])
        points_b = np.array([-0.5 * direction])
        segments_b = np.array([direction])
        loop_a, loop_b = (points_a, segments_a), (points_b, segments_b)
        midpoint = _regularized_pair(loop_a, loop_b, 0.02)
        corrected = _regularized_pair(
            loop_a, loop_b, 0.02,
            accurate_near_mutual_quadrature=True)
        self.assertNotEqual(corrected, midpoint)
        self.assertTrue(np.isfinite(corrected))

    def test_opt_in_corrects_parallel_near_ridge_pair(self):
        points_a = np.array([[0.0, 0.0, 0.0]])
        segments_a = np.array([[1.0, 0.0, 0.0]])
        points_b = np.array([[0.0, 0.01, 0.0]])
        segments_b = np.array([[1.0, 0.0, 0.0]])
        loop_a, loop_b = (points_a, segments_a), (points_b, segments_b)
        midpoint = _regularized_pair(loop_a, loop_b, 0.02)
        corrected = _regularized_pair(
            loop_a, loop_b, 0.02,
            accurate_near_mutual_quadrature=True)
        self.assertTrue(np.isfinite(corrected))
        self.assertNotEqual(corrected, midpoint)

    def test_paired_audit_separates_mutual_and_self_changes(self):
        result = run_mutual_near_pair_audit(
            source_segments=32, subdivisions=2,
            source_turns=2, receiver_turns=2,
            core_radius_m=0.005, ds=0.24)
        m = result["measurements"]
        self.assertGreater(m["baseline_wall_time_s"], 0)
        self.assertGreater(m["corrected_wall_time_s"], 0)
        self.assertEqual(m["max_abs_self_diagonal_change_H"], 0.0)
        self.assertGreaterEqual(m["baseline_relative_energy_balance_residual"], 0.0)
        self.assertGreaterEqual(m["corrected_relative_energy_balance_residual"], 0.0)


    def test_opt_in_routes_near_parallel_pair_through_ridge_kernel(self):
        from audits.jitterbug_near_diagonal_quadrature import ridge_regularized_segment_pair_integral
        from audits.jitterbug_nine_loop_mutual_inductance import MU0
        angle, core = 0.01, 2.0e-4
        p0 = np.array([[0.0, 0.0, 0.0]])
        dp = np.array([[1.0, 0.0, 0.0]])
        q0 = np.array([[0.0, 1.0e-4, 0.0]])
        dq = np.array([[np.cos(angle), np.sin(angle), 0.0]])
        actual = _regularized_pair(
            (p0, dp), (q0, dq), core,
            accurate_near_mutual_quadrature=True)
        geometric = ridge_regularized_segment_pair_integral(
            p0[0], p0[0] + dp[0], q0[0], q0[0] + dq[0], core)
        expected = MU0 / (4.0 * np.pi) * geometric
        self.assertAlmostEqual(actual, expected, delta=2e-14 * abs(expected))


if __name__ == "__main__":
    unittest.main()
