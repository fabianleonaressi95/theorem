import math
import unittest

from scripts.sphere_two_hemisphere_rim_intersections import solve_projected_intersections


class TestTwoHemisphereRims(unittest.TestCase):
    def test_coincident_rims_are_flagged_as_nonisolated(self):
        result = solve_projected_intersections(
            R=1.0, translation=(0.0, 0.0, 0.0), angles=(0.0, 0.0, 0.0)
        )
        self.assertEqual(result["status"], "DEGENERATE_NON_ISOLATED")
        self.assertIsNone(result["intersection_count"])

    def test_translated_equal_circles_have_two_intersections(self):
        d = 0.8
        result = solve_projected_intersections(
            R=1.0, translation=(d, 0.0, 0.0), angles=(0.0, 0.0, 0.0)
        )
        self.assertEqual(result["intersection_count"], 2)
        expected_y = math.sqrt(1.0 - d * d / 4.0)
        ys = sorted(hit["xy"][1] for hit in result["hits"])
        self.assertAlmostEqual(ys[0], -expected_y, places=7)
        self.assertAlmostEqual(ys[1], expected_y, places=7)
        for hit in result["hits"]:
            self.assertLess(hit["spatial_rim_gap"], 1e-7)

    def test_tilted_rim_gives_projected_ellipse(self):
        beta = 0.35
        result = solve_projected_intersections(
            R=1.0, translation=(0.0, 0.0, 0.0),
            angles=(0.0, beta, 0.0)
        )
        self.assertEqual(result["intersection_count"], 2)
        for hit in result["hits"]:
            self.assertLess(hit["spatial_rim_gap"], 1e-7)


if __name__ == "__main__":
    unittest.main()
