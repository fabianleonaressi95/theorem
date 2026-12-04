import unittest

from audits.audit_64tg_constrained_lift_multistart import _problem


class ConstrainedLiftMultistartTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = _problem(ds=0.06, eps=1e-5, target_frame=2, collapse_tol=0.03)

    def test_audit_reaches_requested_sample(self):
        self.assertEqual(self.report["target_frame"], 2)
        self.assertEqual(len(self.report["prelude"]), 2)
        self.assertEqual(len(self.report["starts"]), 6)

    def test_problem_dimensions_match_full_64tg_lift(self):
        p = self.report["problem"]
        self.assertEqual(p["vertices"], 63)
        self.assertEqual(p["anchors"], 12)
        self.assertEqual(p["interior_vertices"], 51)
        self.assertEqual(p["fcc_edges"], 240)
        self.assertEqual(p["orientation_constraints"], 168)

    def test_optimizer_failure_is_not_promoted_to_geometric_no_go(self):
        self.assertTrue(self.report["failure_is_not_a_geometric_no_go"])
        self.assertEqual(
            self.report["epistemic_status"]["global_geometric_nonexistence"],
            "NOT_PROVED",
        )
        self.assertEqual(
            self.report["epistemic_status"]["full_path_immersion"],
            "NOT_ESTABLISHED",
        )


if __name__ == "__main__":
    unittest.main()
