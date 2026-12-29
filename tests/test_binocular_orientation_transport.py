import math
import unittest
import numpy as np

from scripts.audits.binocular_orientation_transport import (
    angular_chart, finite_difference_jacobian, projective_angle_difference,
    pullback_orientation, retinal_jacobian, retinal_orientation, unit,
)


class BinocularOrientationTransportTests(unittest.TestCase):
    def setUp(self):
        self.X = np.array([0.35, 0.20, 4.0])
        self.B = np.array([[1., 0.], [0., 1.], [0., 0.]])
        self.CL = np.array([-0.06, 0., 0.])
        self.CR = np.array([0.06, 0., 0.])

    def test_analytic_jacobian_matches_central_difference(self):
        for C in (self.CL, self.CR):
            J = retinal_jacobian(self.X, C, self.B)
            Jfd = finite_difference_jacobian(self.X, C, self.B)
            self.assertLess(float(np.max(np.abs(J-Jfd))), 2e-7)

    def test_projective_line_is_invariant_under_sign_and_scale(self):
        J = retinal_jacobian(self.X, self.CL, self.B)
        eta = np.array([1.0, 0.7])
        a = retinal_orientation(J, eta, unoriented=True)
        b = retinal_orientation(J, -9.0*eta, unoriented=True)
        self.assertLess(projective_angle_difference(a, b), 1e-12)

    def test_oriented_vector_retains_pi_flip(self):
        J = retinal_jacobian(self.X, self.CL, self.B)
        a = retinal_orientation(J, [1.0, 0.7], unoriented=False)
        b = retinal_orientation(J, [-1.0, -0.7], unoriented=False)
        self.assertAlmostEqual(projective_angle_difference(a, b, unoriented=False), math.pi)

    def test_left_and_right_retinal_angles_need_not_match(self):
        eta = unit([1.0, 0.7])
        JL = retinal_jacobian(self.X, self.CL, self.B)
        JR = retinal_jacobian(self.X, self.CR, self.B)
        a = retinal_orientation(JL, eta)
        b = retinal_orientation(JR, eta)
        self.assertGreater(projective_angle_difference(a, b), 1e-5)

    def test_pullback_recovers_common_scene_direction(self):
        eta = np.array([1.0, 0.7])
        for C in (self.CL, self.CR):
            J = retinal_jacobian(self.X, C, self.B)
            recovered = pullback_orientation(J, J @ eta)
            self.assertLess(projective_angle_difference(
                math.atan2(recovered[1], recovered[0]),
                math.atan2(eta[1], eta[0])), 1e-10)

    def test_vertical_pole_chart_is_rejected(self):
        with self.assertRaises(ValueError):
            angular_chart([0.0, 0.0, 1.0])


if __name__ == "__main__":
    unittest.main()
