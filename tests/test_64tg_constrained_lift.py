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

if __name__ == "__main__":
    unittest.main()
