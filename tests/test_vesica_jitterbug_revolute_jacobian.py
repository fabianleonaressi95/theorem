import unittest
import numpy as np

from scripts.audit_vesica_jitterbug_revolute_jacobian import (
    audit, audit_sample, configuration, jacobian_at,
)


class HeurekaRevoluteJacobianTests(unittest.TestCase):
    def test_body_and_joint_counts(self):
        poses, joints = configuration(0.5)
        self.assertEqual(len(poses), 20)
        self.assertEqual(len(joints), 24)

    def test_jacobian_dimensions_and_finite_entries(self):
        J, _, _ = jacobian_at(0.5)
        self.assertEqual(J.shape, (120, 120))
        self.assertTrue(np.all(np.isfinite(J)))

    def test_branch_tangent_is_admissible(self):
        for t in (0.25, 0.3819660112501051, 0.5, 0.6180339887498949, 0.75):
            result = audit_sample(t)
            self.assertLess(result["branch_tangent_relative_constraint_residual"], 2e-5)
            self.assertLess(result["branch_tangent_after_SE3_quotient_relative_residual"], 2e-5)

    def test_expected_one_internal_degree_of_freedom(self):
        for t in (0.25, 0.3819660112501051, 0.5, 0.6180339887498949, 0.75):
            result = audit_sample(t)
            self.assertEqual(result["nullity"], 7, msg=f"t={t}: {result}")
            self.assertTrue(result["expected_special_mobility_check"]["matches_one_internal_dof"])

    def test_aggregate_audit(self):
        self.assertEqual(audit()["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
