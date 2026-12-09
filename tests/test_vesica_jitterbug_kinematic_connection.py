import unittest

# Regression coverage for the path-derived rigid-panel angular velocities.

from scripts.audit_vesica_jitterbug_kinematic_connection import audit


class VesicaJitterbugKinematicConnectionTests(unittest.TestCase):
    def test_actual_panel_kinematics_reconstructs_consistently(self):
        report = audit(ds=0.02)
        self.assertEqual(report["status"], "PASS")
        self.assertLess(report["residuals"]["max_rigid_panel_velocity_fit"], 1e-3)
        self.assertLess(report["residuals"]["max_frame_derivative_vs_vertex_fit"], 1e-3)
        self.assertLess(report["residuals"]["max_shared_joint_velocity_mismatch"], 1e-3)

    def test_point_joint_constraint_leaves_three_angular_velocity_dofs(self):
        report = audit(ds=0.02)
        constraint = report["point_joint_constraint"]
        self.assertEqual(constraint["observed_rank_min"], 3)
        self.assertEqual(constraint["observed_rank_max"], 3)
        self.assertEqual(constraint["observed_nullity_min"], 3)
        self.assertEqual(constraint["observed_nullity_max"], 3)


if __name__ == "__main__":
    unittest.main()
