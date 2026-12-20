import math
import unittest


class VesicaPentagonHexagonJessenTests(unittest.TestCase):
    def test_pentagon_diagonal_to_side_is_golden_ratio(self):
        side = 2.0 * math.sin(math.pi / 5.0)
        diagonal = 2.0 * math.sin(2.0 * math.pi / 5.0)
        phi = (1.0 + math.sqrt(5.0)) / 2.0
        self.assertAlmostEqual(diagonal / side, phi, places=12)

    def test_hexagon_side_equals_circumradius(self):
        side_over_radius = 2.0 * math.sin(math.pi / 6.0)
        self.assertAlmostEqual(side_over_radius, 1.0, places=12)

    def test_canonical_vesica_intersection_chord(self):
        radius = 1.0
        center_distance = 1.0
        chord = 2.0 * math.sqrt(radius**2 - center_distance**2 / 4.0)
        self.assertAlmostEqual(chord, math.sqrt(3.0), places=12)

    def test_pentagon_and_hexagon_angular_steps_differ(self):
        pentagon_step = 2.0 * math.pi / 5.0
        hexagon_step = 2.0 * math.pi / 6.0
        self.assertNotAlmostEqual(pentagon_step, hexagon_step, places=12)

    def test_golden_and_jessen_shape_ratio_landmarks_are_distinct(self):
        phi = (1.0 + math.sqrt(5.0)) / 2.0
        jessen_ratio = 2.0
        self.assertNotAlmostEqual(phi, jessen_ratio, places=12)


if __name__ == "__main__":
    unittest.main()
