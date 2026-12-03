import unittest

from scripts.audit_vesica_jitterbug_body_pin_constraints import audit


class VesicaJitterbugBodyPinConstraintTests(unittest.TestCase):
    def test_body_pin_jacobian_has_stable_rank_and_global_rigid_modes(self):
        report = audit(ds=0.02)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["counts"]["rigid_bodies"], 8)
        self.assertEqual(report["counts"]["shared_point_joints"], 12)
        self.assertEqual(report["counts"]["twist_unknowns"], 48)
        self.assertEqual(report["counts"]["scalar_constraints"], 36)
        self.assertEqual(report["rank_range"][0], report["rank_range"][1])
        self.assertEqual(report["nullity_range"][0], report["nullity_range"][1])
        self.assertLess(report["max_global_rigid_mode_residual"], 1e-10)

    def test_gray_path_tangent_satisfies_body_pin_constraints(self):
        report = audit(ds=0.02)
        self.assertLess(report["max_path_tangent_constraint_residual"], 2e-3)
        self.assertGreaterEqual(
            report["internal_mechanism_dimension_lower_bound_range"][0], 0
        )


if __name__ == "__main__":
    unittest.main()
