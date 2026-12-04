"""Tests for local HEUREKA DAP-frame reconstruction and second-order audit."""
import unittest
from scripts.audit_vesica_jitterbug_case3_second_order import second_order_test


class Case3SecondOrderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = second_order_test()

    def test_nonlinear_revolute_closure_is_satisfied(self):
        self.assertLess(self.report["closure"]["residual_norm"], 1e-10)
        self.assertEqual(self.report["model"]["bodies"], 20)
        self.assertEqual(self.report["model"]["revolute_joints"], 24)
        self.assertEqual(self.report["model"]["scalar_constraints"], 120)

    def test_nonlinear_jacobian_reconciles_with_legacy_tangent_matrix(self):
        jac = self.report["jacobian"]
        self.assertEqual(jac["rank"], 113)
        self.assertEqual(jac["legacy_rank"], 113)
        self.assertTrue(jac["analytic_derivative"])
        self.assertLess(jac["direct_signed_jacobian_relative_gap"], 1e-8)
        self.assertLess(jac["analytic_vs_numeric_relative_gap"], 1e-8)
        self.assertLess(jac["row_space_projector_gap"], 1e-5)
        self.assertLess(jac["internal_tangent_residual"], 1e-6)

    def test_directional_hessian_projection_is_finite_and_refined(self):
        vals = self.report["second_order"]["directional_hessian"]
        self.assertEqual(set(vals), {"0.002", "0.001", "0.0005"})
        projections = [value["norm_left_null_projection"] for value in vals.values()]
        self.assertGreater(self.report["second_order"]["analytic_left_null_projection_norm"], 0.05)
        self.assertGreater(min(projections), 0.05)
        self.assertLess((max(projections) - min(projections)) / min(projections), 1e-5)
        for value in vals.values():
            self.assertTrue(value["norm_Hvv"] >= 0.0)
            self.assertLess(value["analytic_vs_fd_relative_gap"], 1e-6)
        self.assertTrue(self.report["second_order"]["analytic_directional_hessian"])


if __name__ == "__main__":
    unittest.main()
