import importlib.util
import math
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_jitterbug_mo_jacobian.py"
SPEC = importlib.util.spec_from_file_location("audit_jitterbug_mo_jacobian", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class TestJitterbugOctahedralKinematics(unittest.TestCase):
    def test_eight_unit_panels_and_twelve_closed_special_joints(self):
        self.assertEqual(len(AUDIT.FACES), 8)
        self.assertEqual(len(AUDIT.special_joint_pairs()), 12)
        for t in (0.1, 0.25, 0.5, 0.75, 0.9):
            for face in AUDIT.FACES:
                vertices = AUDIT.panel_vertices(face, t)
                lengths = [
                    math.dist(vertices[i], vertices[(i + 1) % 3])
                    for i in range(3)
                ]
                for length in lengths:
                    self.assertAlmostEqual(length, 1.0, places=10)
            for f, g in AUDIT.special_joint_pairs():
                _, mismatch = AUDIT.joint_point(f, g, t)
                self.assertLess(mismatch, 1e-10)

    def test_joint_jacobian_has_one_instantaneous_degree_of_freedom(self):
        golden = (math.sqrt(5.0) - 1.0) / 2.0
        for t in (0.1, 0.25, (3.0 - math.sqrt(5.0)) / 2.0,
                  0.5, golden, 0.75, 0.9):
            result = AUDIT.audit_point(t)
            self.assertEqual((result["rows"], result["columns"]), (48, 42))
            self.assertEqual(result["rank"], 41)
            self.assertEqual(result["nullity"], 1)
            self.assertLess(result["max_joint_mismatch"], 1e-9)

    def test_explicit_mo_tangent_satisfies_all_joint_constraints(self):
        golden = (math.sqrt(5.0) - 1.0) / 2.0
        for t in (0.1, 0.25, (3.0 - math.sqrt(5.0)) / 2.0,
                  0.5, golden, 0.75, 0.9):
            result = AUDIT.audit_point(t)
            self.assertLess(result["relative_tangent_residual"], 1e-6)


if __name__ == "__main__":
    unittest.main()
