import unittest
import numpy as np

from src.soccerball_binocular_inflated_landmarks import (
    binocular_inflated_landmark_report,
)


class TestBinocularInflatedLandmarks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = binocular_inflated_landmark_report()

    def test_combinatorics_and_stereo_reconstruction(self):
        report = self.report
        self.assertEqual(report["model"]["combinatorial_vertices"], 60)
        self.assertEqual(report["model"]["combinatorial_edges"], 90)
        self.assertEqual(report["model"]["polygon_panels"], 32)
        stereo = report["stereo"]
        self.assertGreaterEqual(stereo["visible_corresponding_landmarks"], 4)
        self.assertLess(stereo["max_triangulation_error"], 1e-9)
        self.assertLess(stereo["material_vs_stereo_barycenter_error"], 1e-9)
        self.assertGreater(stereo["max_disparity_norm"], 0.0)

    def test_t171_moving_landmark_identity(self):
        audit = self.report["barycenter_gradient_T171"]["moving_material_landmark_audit"]
        self.assertEqual(audit["landmark_count"], 32)
        self.assertLess(audit["moving_configuration_error"], 2e-7)
        self.assertTrue(np.all(np.asarray(audit["covariance_eigenvalues"]) > -1e-10))

    def test_bulged_surface_gauss_bonnet(self):
        curvature = self.report["discrete_curvature"]
        self.assertEqual(curvature["triangulated_vertex_count"], 92)
        self.assertEqual(curvature["triangulated_face_count"], 180)
        self.assertLess(curvature["gauss_bonnet_error"], 1e-9)


if __name__ == "__main__":
    unittest.main()
