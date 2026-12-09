import unittest
from scripts.audit_t160_covariant_whitney_commuting_defect import build_report


class T160CovariantWhitneyCommutingDefect(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = build_report()

    def test_geometry_and_finite_nonzero_defect(self):
        for case in (self.report["supergolden"], self.report["regular_control"]):
            self.assertEqual(case["counts"], [32, 90, 60])
            values = [x["commuting_defect_RMS_per_surface_area"]
                      for x in case["finite_difference_results"]]
            self.assertTrue(all(v > 1e-6 for v in values))
            self.assertTrue(all(v < 1e3 for v in values))

    def test_finite_difference_step_stability(self):
        for case in (self.report["supergolden"], self.report["regular_control"]):
            changes = case["successive_relative_changes_normalized_by_finest"]
            self.assertLess(max(changes), 2e-3)

    def test_defect_includes_path_transport_derivatives(self):
        self.assertIn("grad(I_h^0 u)", self.report["definition"])
        self.assertIn("Q_v,T(x)", self.report["transport"])
        self.assertIn("u_b-U_ab u_a", self.report["edge_interpolant"])


if __name__ == "__main__":
    unittest.main()
