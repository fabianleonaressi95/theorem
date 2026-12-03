import importlib.util
from pathlib import Path
import unittest

import numpy as np


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_jitterbug_mt_full_revolute_jacobian.py"
SPEC = importlib.util.spec_from_file_location("audit_jitterbug_mt_full_revolute_jacobian", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestJitterbugMTFullRevoluteJacobian(unittest.TestCase):
    def test_full_heureka_model_dimensions_and_rank(self):
        for parameter in (0.1, 1.0 / 3.0, 0.4):
            report = MODULE.audit(parameter)
            self.assertEqual(report["body_count"], 20)
            self.assertEqual(report["revolute_joint_count"], 24)
            self.assertEqual(report["constraint_jacobian_shape"], (120, 120))
            self.assertEqual(report["rank"], 113)
            self.assertEqual(report["nullity"], 7)

    def test_stachel_special_joint_angle_and_panel_rigidity(self):
        report = MODULE.audit(1.0 / 3.0)
        self.assertAlmostEqual(report["joint_axis_dot_min"], 1.0 / 3.0, places=10)
        self.assertAlmostEqual(report["joint_axis_dot_max"], 1.0 / 3.0, places=10)
        self.assertLess(report["panel_side_length_max_error"], 1e-10)
        self.assertLess(report["max_joint_point_mismatch"], 1e-10)

    def test_internal_branch_tangent_satisfies_all_24_revolute_joints(self):
        report = MODULE.audit(1.0 / 3.0)
        self.assertLess(report["tangent_relative_constraint_residual"], 1e-7)
        self.assertLess(report["global_SE3_constraint_residual"], 1e-10)
        self.assertGreater(report["internal_tangent_norm_after_SE3_quotient"], 1e-3)

    def test_does_not_claim_electromagnetic_coupling(self):
        report = MODULE.audit(1.0 / 3.0)
        self.assertEqual(report["maxwell_or_alpha_coupling"], "OPEN; NOT DERIVED BY THIS MECHANICAL MODEL")


if __name__ == "__main__":
    unittest.main()
