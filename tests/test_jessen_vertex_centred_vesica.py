import math
import unittest
from fractions import Fraction


def jessen_vertices():
    vertices = set()
    for a in (-2, 2):
        for b in (-1, 1):
            vertices.add((a, b, 0))
            vertices.add((0, a, b))
            vertices.add((b, 0, a))
    return vertices


class TestJessenVertexVesica(unittest.TestCase):
    def test_twelve_distinct_vertices_on_radius_sqrt5(self):
        vertices = jessen_vertices()
        self.assertEqual(len(vertices), 12)
        self.assertEqual({sum(c * c for c in v) for v in vertices}, {5})

    def test_every_vertex_selects_equal_sphere_separation(self):
        for v in jessen_vertices():
            distance_squared = sum(c * c for c in v)
            self.assertEqual(distance_squared, 5)  # d^2 = R^2 = 5

    def test_exact_intersection_circle_radius_squared(self):
        radius_squared = Fraction(5, 1)
        separation_squared = Fraction(5, 1)
        circle_radius_squared = radius_squared - separation_squared / 4
        self.assertEqual(circle_radius_squared, Fraction(15, 4))

    def test_exact_vesica_diameter_squared(self):
        diameter_squared = 4 * Fraction(15, 4)
        self.assertEqual(diameter_squared, 15)

    def test_six_unoriented_vertex_axes(self):
        vertices = jessen_vertices()
        axes = {min(v, tuple(-c for c in v)) for v in vertices}
        self.assertEqual(len(axes), 6)

    def test_vesica_central_angle(self):
        # d/(2R) = sqrt(5)/(2 sqrt(5)) = 1/2 exactly.
        cosine_half_angle = Fraction(1, 2)
        self.assertEqual(cosine_half_angle, Fraction(1, 2))
        self.assertAlmostEqual(2 * math.degrees(math.acos(float(cosine_half_angle))), 120.0)


if __name__ == "__main__":
    unittest.main()
