import unittest
import numpy as np

from scripts.audit_vesica_jitterbug_joint_transport import (
    audit, shortest_arc_rotation,
)


class VesicaJitterbugJointTransportTests(unittest.TestCase):
    def test_shortest_arc_maps_source_to_target(self):
        a = np.array([1.0, 0.0, 0.0])
        b = np.array([0.0, 1.0, 0.0])
        R = shortest_arc_rotation(a, b)
        self.assertLess(np.linalg.norm(R @ a - b), 1e-12)
        self.assertLess(np.linalg.norm(R.T @ R - np.eye(3)), 1e-12)
        self.assertAlmostEqual(float(np.linalg.det(R)), 1.0, places=12)

    def test_antipodal_transport_is_rejected_as_ambiguous(self):
        with self.assertRaises(ValueError):
            shortest_arc_rotation(np.array([1.0, 0.0, 0.0]),
                                  np.array([-1.0, 0.0, 0.0]))

    def test_candidate_audit_is_numerically_well_defined(self):
        report = audit(ds=0.02)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(len(report["link_records_at_initial_configuration"]), 6)
        self.assertLess(report["residuals"]["max_ray_mapping"], 1e-8)
        self.assertLess(report["residuals"]["max_rotation_orthogonality"], 1e-8)
        self.assertLess(report["residuals"]["max_rotation_determinant_error"], 1e-8)
        self.assertTrue(report["cycle_holonomy_candidate"]["not_a_telescoping_identity"])
        hol = report["cycle_holonomy_candidate"]
        self.assertLess(hol["angle_rad_initial"], 1e-7)
        self.assertGreater(hol["angle_rad_max"], 1.0)


if __name__ == "__main__":
    unittest.main()
