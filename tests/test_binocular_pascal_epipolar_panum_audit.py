import unittest
import numpy as np

from scripts.audits.binocular_pascal_epipolar_panum_audit import (
    angular_coordinates, apply_homography_affine, fundamental_parallel_cameras,
    pascal_hexagon_residual, planar_homography_parallel, project_point,
    projective_transform_points,
    retinal_jacobian_forward_z, sampson_residual,
)


class BinocularPascalEpipolarPanumTests(unittest.TestCase):
    def setUp(self):
        self.CL = np.array([-0.06, 0., 0.])
        self.CR = np.array([0.06, 0., 0.])
        ts = np.array([0.0, 0.7, 1.8, 2.7, 4.1, 5.5])
        self.scene = np.array([[0.70*np.cos(t), 0.45*np.sin(t), 4.0] for t in ts])
        self.left = np.array([project_point(X, self.CL) for X in self.scene])
        self.right = np.array([project_point(X, self.CR) for X in self.scene])
        self.F = fundamental_parallel_cameras(self.CL, self.CR)

    def test_pascal_holds_in_each_eye_image(self):
        rL, _ = pascal_hexagon_residual(self.left)
        rR, _ = pascal_hexagon_residual(self.right)
        self.assertLess(rL, 1e-12)
        self.assertLess(rR, 1e-12)

    def test_known_scene_plane_induces_exact_left_to_right_homography(self):
        H = planar_homography_parallel(self.CL, self.CR, 4.0)
        predicted = apply_homography_affine(H, self.left)
        self.assertLess(float(np.max(np.abs(predicted-self.right))), 1e-14)

    def test_labelled_pairs_satisfy_epipolar_constraint(self):
        for l, r in zip(self.left, self.right):
            self.assertLess(sampson_residual(l, r, self.F), 1e-20)

    def test_pascal_incidence_survives_independent_image_projectivities(self):
        HL = np.array([[1.1, .08, .03], [-.04, .95, .02], [.05, -.03, 1.]])
        HR = np.array([[.92, -.06, .01], [.07, 1.04, -.02], [-.02, .04, 1.]])
        l2 = projective_transform_points(HL, self.left)
        r2 = projective_transform_points(HR, self.right)
        self.assertLess(pascal_hexagon_residual(l2)[0], 1e-12)
        self.assertLess(pascal_hexagon_residual(r2)[0], 1e-12)

    def test_epipolar_constraint_is_covariant_under_image_projectivities(self):
        HL = np.array([[1.1, .08, .03], [-.04, .95, .02], [.05, -.03, 1.]])
        HR = np.array([[.92, -.06, .01], [.07, 1.04, -.02], [-.02, .04, 1.]])
        l2 = projective_transform_points(HL, self.left)
        r2 = projective_transform_points(HR, self.right)
        F2 = np.linalg.inv(HR).T @ self.F @ np.linalg.inv(HL)
        for l, r in zip(l2, r2):
            self.assertLess(sampson_residual(l, r, F2), 1e-20)

    def test_forward_camera_chart_uses_positive_z_as_optical_axis(self):
        np.testing.assert_allclose(angular_coordinates([0.0, 0.0, 1.0]),
                                   [0.0, 0.0], atol=1e-14)
        np.testing.assert_allclose(angular_coordinates([0.0, 1.0, 1.0]),
                                   [0.0, np.pi/4], atol=1e-14)

    def test_forward_camera_jacobian_matches_finite_differences(self):
        X = self.scene[2]
        B = np.array([[1., 0.], [0., 1.], [0., 0.]])
        h = 1e-6
        for C in (self.CL, self.CR):
            J = retinal_jacobian_forward_z(X, C, B)
            Jfd = np.empty((2, 2))
            for k in range(2):
                dp = angular_coordinates(X + h*B[:, k] - C)
                dm = angular_coordinates(X - h*B[:, k] - C)
                da = (dp[0]-dm[0]+np.pi) % (2*np.pi) - np.pi
                Jfd[:, k] = [da, dp[1]-dm[1]]
            Jfd /= (2*h)
            self.assertLess(float(np.max(np.abs(J-Jfd))), 2e-7)

    def test_forward_camera_orientation_pullback_recovers_scene_tangent(self):
        X = self.scene[2]
        B = np.array([[1., 0.], [0., 1.], [0., 0.]])
        eta = np.array([-0.70*np.sin(1.8), 0.45*np.cos(1.8)])
        for C in (self.CL, self.CR):
            J = retinal_jacobian_forward_z(X, C, B)
            recovered = np.linalg.solve(J, J @ eta)
            angle = np.arctan2(recovered[1], recovered[0])
            expected = np.arctan2(eta[1], eta[0])
            difference = (angle-expected+np.pi/2) % np.pi - np.pi/2
            self.assertLess(abs(difference), 1e-10)

    def test_pascal_does_not_accept_six_arbitrary_points(self):
        perturbed = self.left.copy()
        perturbed[2, 0] += 0.03
        residual, _ = pascal_hexagon_residual(perturbed)
        self.assertGreater(residual, 1e-6)


if __name__ == "__main__":
    unittest.main()
