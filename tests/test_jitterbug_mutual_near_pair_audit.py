import unittest

from audits.jitterbug_mutual_near_pair_audit import run_mutual_near_pair_audit


class TestJitterbugMutualNearPairAudit(unittest.TestCase):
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
