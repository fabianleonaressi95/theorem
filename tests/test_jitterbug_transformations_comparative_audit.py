import math
import unittest


class TestComparativeJitterbugMilestones(unittest.TestCase):
    def setUp(self):
        self.tau = (1.0 + math.sqrt(5.0)) / 2.0

    def test_gray_icosahedral_panel_angle(self):
        gamma = math.degrees(math.acos(self.tau**2 / (2.0 * math.sqrt(2.0))))
        self.assertAlmostEqual(gamma, 22.23875609, places=7)

    def test_gray_dodecahedral_panel_angle(self):
        cosine = 3.0 * (self.tau + 1.0 / 3.0) / (2.0 * math.sqrt(2.0) * self.tau**2)
        gamma = math.degrees(math.acos(cosine))
        self.assertAlmostEqual(gamma, 37.76124392, places=7)

    def test_gray_dodecahedral_ellipse_sweep(self):
        theta = math.degrees(math.acos(math.sqrt(5.0 / 6.0)))
        self.assertAlmostEqual(theta, 24.09484255, places=7)

    def test_icosahedral_scale_factor_identity(self):
        # sqrt(3)/sqrt(1+tau^4) = 1/tau follows from tau^2=tau+1.
        lhs = math.sqrt(3.0) / math.sqrt(1.0 + self.tau**4)
        rhs = 1.0 / self.tau
        self.assertAlmostEqual(lhs, rhs, places=14)

    def test_dodecahedral_five_jitterbug_cover_count(self):
        # Gray's symmetric construction: five 12-vertex Jitterbugs.
        self.assertEqual(5 * 12, 60)
        self.assertNotEqual(5 * 12, 60 + 0)  # kept explicit as incidence count, not C60 graph identity

    def test_truncated_icosahedron_combinatorics(self):
        vertices, edges = 60, 90
        pentagons, hexagons = 12, 20
        faces = pentagons + hexagons
        self.assertEqual(vertices - edges + faces, 2)
        self.assertEqual(5 * pentagons + 6 * hexagons, 2 * edges)
        self.assertEqual(3 * vertices, 2 * edges)

    def test_ten_threefold_axes_from_twenty_hexagons(self):
        self.assertEqual(20 // 2, 10)


if __name__ == "__main__":
    unittest.main()
