import numpy as np

import unittest

from audits.jitterbug_mutual_near_pair_audit import run_mutual_near_pair_audit
from audits.jitterbug_nine_loop_mutual_inductance import _regularized_pair


class TestJitterbugMutualNearPairAudit(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
