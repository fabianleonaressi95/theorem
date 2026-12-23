import unittest
import numpy as np

from scripts.audit_t148_original_q6_plaquette_curvature import (
    so3_angle, su2_spin_angle, summarize,
)


class T148PlaquetteCurvatureTests(unittest.TestCase):
    def test_identity_angles(self):
        self.assertAlmostEqual(so3_angle(np.eye(3)), 0.0, places=12)
        self.assertAlmostEqual(su2_spin_angle(np.eye(2)), 0.0, places=12)

    def test_near_identity_angles_are_stable(self):
        theta = 1e-7
        c, s = np.cos(theta), np.sin(theta)
        r = np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])
        u = np.diag([np.exp(-0.5j*theta), np.exp(0.5j*theta)])
        self.assertAlmostEqual(so3_angle(r), theta, delta=1e-12)
        self.assertAlmostEqual(su2_spin_angle(u), theta/2, delta=1e-12)

    def test_nontrivial_rotation_and_spin_lift(self):
        theta = 0.73
        c, s = np.cos(theta), np.sin(theta)
        r = np.array([[c, -s, 0.0], [s, c, 0.0], [0.0, 0.0, 1.0]])
        # SU(2) lift about sigma_3; its trace is 2 cos(theta/2).
        u = np.diag([np.exp(-0.5j*theta), np.exp(0.5j*theta)])
        self.assertAlmostEqual(so3_angle(r), theta, places=12)
        self.assertAlmostEqual(su2_spin_angle(u), theta/2, places=12)

    def test_central_minus_identity_is_projectively_flat_not_lift_identity(self):
        minus_identity = -np.eye(2, dtype=complex)
        alpha = su2_spin_angle(minus_identity)
        self.assertAlmostEqual(alpha, np.pi, places=12)
        self.assertAlmostEqual(min(alpha, np.pi-alpha), 0.0, places=12)

    def test_summary_counts_flat_values(self):
        result = summarize([0.0, 0.2, 0.4], tol=1e-10)
        self.assertEqual(result["count"], 3)
        self.assertEqual(result["flat_count"], 1)


if __name__ == "__main__":
    unittest.main()
