import unittest

from audits.audit_64tg_constrained_lift_restart_continuation import audit


class ConstrainedLiftFallbackContinuationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit(ds=0.06, eps=1e-5, maxiter=120, max_frames=3, random_starts=1)

    def test_requested_prefix_is_audited(self):
        self.assertEqual(self.report["path"]["audited_frames"], 3)
        self.assertEqual([f["frame"] for f in self.report["frames"]], [0, 1, 2])
        self.assertTrue(all(f["orientation_feasible"] for f in self.report["frames"]))

    def test_fallback_policy_is_explicit_and_deterministic(self):
        self.assertEqual(self.report["problem"]["vertices"], 63)
        self.assertEqual(self.report["problem"]["orientation_constraints"], 168)
        self.assertTrue(self.report["failure_is_not_a_geometric_no_go"])
        path = self.report["path"]
        self.assertGreater(path["representative_radius_start"], path["representative_radius_end"])
        self.assertGreater(path["octahedral_endpoint_radius"], 0.0)
        self.assertGreaterEqual(path["terminal_minimum_anchor_separation"], 0.0)
        for frame in self.report["frames"]:
            self.assertGreaterEqual(frame["attempt_count"], 1)

    def test_coarse_step_reports_collapse_overshoot(self):
        path = self.report["path"]
        self.assertFalse(path["representative_radius_monotone_nonincreasing"])
        self.assertIsNotNone(path["first_sample_below_octahedral_radius"])
        self.assertLess(
            path["representative_radius_minimum"],
            path["octahedral_endpoint_radius"],
        )

    def test_no_global_claim_is_made(self):
        self.assertEqual(
            self.report["epistemic_status"]["global_nonexistence"],
            "NOT_PROVED",
        )
        self.assertEqual(
            self.report["epistemic_status"]["global_injectivity"],
            "NOT_TESTED",
        )


if __name__ == "__main__":
    unittest.main()
