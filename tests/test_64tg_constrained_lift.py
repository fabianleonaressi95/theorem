import unittest

from audits.audit_64tg_constrained_lift import audit


class Constrained64TGLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit(ds=0.02, maxiter=180, max_frames=3)

    def test_complete_source_geometry_is_loaded(self):
        c = self.report["counts"]
        self.assertEqual(c["vertices"], 63)
        self.assertEqual(c["anchors"], 12)
        self.assertEqual(c["interior"], 51)
        self.assertEqual(c["fcc_edges"], 240)
        self.assertEqual(c["orientation_test_simplices"], 168)

    def test_first_three_frames_remain_locally_orientation_preserving(self):
        self.assertEqual(self.report["counts"]["frames_solved"], 3)
        self.assertTrue(all(f["orientation_feasible"] for f in self.report["frames"]))
        self.assertTrue(all(f["minimum_oriented_simplex_volume_ratio"] > 0 for f in self.report["frames"]))

    def test_path_termination_at_anchor_collapse_is_explicit(self):
        sampling = self.report["path_sampling"]
        self.assertEqual(sampling["termination_reason"], "ANCHOR_COLLAPSE_TOLERANCE")
        self.assertLess(sampling["terminal_min_anchor_separation"], sampling["collapse_tol"])
        self.assertGreater(sampling["generated_frames"], sampling["audited_frames"])
        self.assertFalse(sampling["entire_generated_segment_audited"])\n        self.assertFalse(self.report["status"] == "ORIENTATION_PRESERVING_CONSTRAINED_LIFT_ON_SAMPLED_PATH")

    def test_report_does_not_overclaim_global_embedding(self):
        self.assertEqual(self.report["epistemic_status"]["global_injectivity"], "NOT_TESTED")
        self.assertEqual(self.report["epistemic_status"]["physical_elasticity"], "NOT_CLAIMED")

    def test_solver_failure_and_geometric_infeasibility_are_separate(self):
        # The exact failure frame can vary with SciPy/SLSQP versions. The
        # invariant regression is that an unsuccessful optimizer status can
        # occur while the returned iterate is still orientation-feasible,
        # and that the first genuinely infeasible iterate is recorded later.
        report = audit(ds=0.06, maxiter=250, max_frames=21)
        frames = report["frames"]
        first_bad = report["first_infeasible_frame"]
        first_solver_failure = report["first_solver_failure_frame"]

        self.assertIsNotNone(first_solver_failure)
        self.assertIsNotNone(first_bad)
        self.assertLess(first_solver_failure, first_bad)
        self.assertEqual(report["counts"]["frames_solved"], first_bad + 1)
        self.assertTrue(all(f["orientation_feasible"] for f in frames[:first_bad]))
        self.assertFalse(frames[first_bad]["orientation_feasible"])
        self.assertFalse(report["all_solver_calls_success"])
        self.assertFalse(report["all_returned_iterates_feasible"])
        self.assertTrue(any(
            not f["solver_success"] and f["orientation_feasible"]
            for f in frames[:first_bad]
        ))


if __name__ == "__main__":
    unittest.main()
