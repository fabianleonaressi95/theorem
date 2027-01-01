import unittest

from scripts.audit_q6_binocular_listing_stereo import symmetric_fixation


class Q6BinocularListingStereoTests(unittest.TestCase):
    def test_symmetric_fixation_recovers_depth_from_calibrated_vergence(self):
        for depth in (0.25, 0.40, 0.80, 1.60, 3.0):
            result = symmetric_fixation(0.064, depth, 800.0)
            self.assertAlmostEqual(
                result["relative_rotation_angle_radians"],
                result["vergence_angle_radians"], places=12)
            self.assertAlmostEqual(result["recovered_depth"], depth, places=12)

    def test_stereo_disparity_matches_relative_rotation(self):
        result = symmetric_fixation(0.064, 0.80, 800.0)
        self.assertAlmostEqual(
            result["stereo_disparity"], result["disparity_from_Q"], places=10)

    def test_Q_alone_has_baseline_depth_scale_ambiguity(self):
        first = symmetric_fixation(0.064, 0.80, 800.0)
        scaled = symmetric_fixation(0.128, 1.60, 800.0)
        for i in range(3):
            for j in range(3):
                self.assertAlmostEqual(
                    first["relative_rotation_Q"][i][j],
                    scaled["relative_rotation_Q"][i][j], places=12)
        self.assertNotEqual(first["depth"], scaled["depth"])

    def test_listing_plane_rotation_has_no_primary_axis_component(self):
        result = symmetric_fixation(0.064, 0.80, 800.0)
        self.assertEqual(
            result["listing_plane_rotation_vector_z_components"], [0.0, 0.0])


if __name__ == "__main__":
    unittest.main()
