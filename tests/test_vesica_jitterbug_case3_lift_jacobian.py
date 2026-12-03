"""Tests for the special Case-3 static lift and its mechanical tangent."""
import unittest
from scripts.audit_vesica_jitterbug_case3_lift_jacobian import audit

class Case3LiftJacobianTests(unittest.TestCase):
    def test_exact_static_panel_and_dap_constraints(self):
        r = audit()
        self.assertEqual(r["status"], "PASS")
        self.assertLess(r["static_lift"]["max_panel_plane_residual"], 1e-12)
        self.assertLess(r["static_lift"]["max_unit_side_squared_residual"], 1e-12)
        self.assertLess(r["static_lift"]["max_DAP_axis_cosine_residual"], 1e-12)
        self.assertEqual(r["static_lift"]["distinct_panel_planes"], 8)

    def test_full_20_body_24_joint_jacobian(self):
        r = audit()["full_mechanical_jacobian"]
        self.assertEqual(r["shape"], [120, 120])
        self.assertEqual(r["rank"], 113)
        self.assertEqual(r["nullity_including_SE3"], 7)
        self.assertEqual(r["instantaneous_internal_nullity"], 1)
        self.assertLess(r["internal_tangent_constraint_residual"], 1e-10)

    def test_case3_graph_tangent_does_not_lift_at_candidate(self):
        r = audit()["case3_graph_tangent"]
        self.assertEqual(r["internal_graph_modes_modulo_SO3"], 2)
        self.assertEqual(r["independent_parameter_tangent_rank"], 2)
        self.assertFalse(r["case3_quotient_tangent_lifted"])
        self.assertGreater(min(r["normal_identification_pair_rate_mismatch"].values()), 1e-3)

    def test_candidate_is_explicitly_flagged_as_degenerate(self):
        r = audit()["static_lift"]
        self.assertEqual(r["coincident_DAP_joint_center_pair_count"], 3)

if __name__ == "__main__":
    unittest.main()
