import unittest

from scripts.audit_vesica_jitterbug_mt_revolute_jacobian import audit, audit_sample


class StachelMTRevoluteJacobianTests(unittest.TestCase):
    def test_jacobian_shape_and_body_joint_counts(self):
        report = audit_sample(1.0 / 3.0)
        self.assertEqual(report["jacobian_shape"], [120, 120])
        self.assertEqual(report["body_count"], 20)
        self.assertEqual(report["joint_count"], 24)
        self.assertEqual(report["scalar_constraint_count"], 120)

    def test_branch_tangent_satisfies_all_revolute_constraints(self):
        for lam in (0.1, 0.2, 1.0 / 3.0, 0.4, 0.49):
            report = audit_sample(lam)
            self.assertLess(report["branch_tangent_relative_constraint_residual"], 2e-5)
            self.assertLess(
                report["branch_tangent_after_SE3_quotient_relative_residual"], 2e-5
            )
            self.assertGreater(report["branch_tangent_nonrigid_norm"], 1e-7)

    def test_one_internal_degree_of_freedom(self):
        for lam in (0.1, 0.2, 1.0 / 3.0, 0.4, 0.49):
            self.assertTrue(audit_sample(lam)["matches_one_internal_dof"])

    def test_full_sampled_audit(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(len(report["samples"]), 5)


if __name__ == "__main__":
    unittest.main()
