import unittest

from audits.audit_64tg_constrained_lift import audit


class Constrained64TGLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit(ds=0.08, maxiter=180, max_frames=3)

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

    def test_report_does_not_overclaim_global_embedding(self):
        self.assertEqual(self.report["epistemic_status"]["global_injectivity"], "NOT_TESTED")
        self.assertEqual(self.report["epistemic_status"]["physical_elasticity"], "NOT_CLAIMED")

    def test_known_continuation_failure_is_reported_not_conflated(self):
        # Regression for the documented ds=0.06 run: SLSQP may report a
        # line-search failure while still returning feasible iterates before
        # frame 20. The first genuinely infeasible iterate is frame 20.
        report = audit(ds=0.06, maxiter=250, max_frames=21)
        self.assertEqual(report["counts"]["frames_solved"], 21)
        self.assertEqual(report["first_infeasible_frame"], 20)
        self.assertEqual(report["first_solver_failure_frame"], 13)
        self.assertTrue(all(f["orientation_feasible"] for f in report["frames"][:20]))
        self.assertFalse(report["frames"][20]["orientation_feasible"])
        self.assertFalse(report["all_solver_calls_success"])
        self.assertFalse(report["all_returned_iterates_feasible"])


if __name__ == "__main__":
    unittest.main()
