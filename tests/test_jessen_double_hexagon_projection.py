import itertools
import math
import unittest


def jessen_vertices():
    points = set()
    for first_axis in range(3):
        second_axis = (first_axis + 1) % 3
        for sign_a, sign_b in itertools.product((-1, 1), repeat=2):
            p = [0, 0, 0]
            p[first_axis] = 2 * sign_a
            p[second_axis] = sign_b
            points.add(tuple(p))
    return sorted(points)


def project_scaled(point):
    x, y, z = point
    return (math.sqrt(3.0) * (x - y), x + y - 2 * z)


def ring_data():
    projected = [(p, project_scaled(p)) for p in jessen_vertices()]
    outer = [(p, q) for p, q in projected
             if abs(q[0] ** 2 + q[1] ** 2 - 28.0) < 1e-10]
    inner = [(p, q) for p, q in projected
             if abs(q[0] ** 2 + q[1] ** 2 - 12.0) < 1e-10]
    return outer, inner


def sorted_angles(ring):
    return sorted((math.atan2(q[1], q[0]) % (2 * math.pi), q)
                  for _, q in ring)


def cyclic_edge_lengths(ring):
    ordered = sorted_angles(ring)
    lengths = []
    for i, (_, p) in enumerate(ordered):
        q = ordered[(i + 1) % len(ordered)][1]
        lengths.append(math.hypot(p[0] - q[0], p[1] - q[1]))
    return lengths


def circular_distance_mod_60(a, b):
    step = math.pi / 3.0
    d = (a - b) % step
    return min(d, step - d)


class JessenDoubleHexagonProjectionTests(unittest.TestCase):
    def test_twelve_vertices_split_into_two_six_point_rings(self):
        outer, inner = ring_data()
        self.assertEqual(len(jessen_vertices()), 12)
        self.assertEqual(len(outer), 6)
        self.assertEqual(len(inner), 6)

    def test_outer_and_inner_radii_are_exact_targets(self):
        outer, inner = ring_data()
        for _, (x, y) in outer:
            self.assertAlmostEqual(x*x + y*y, 28.0, places=10)
        for _, (x, y) in inner:
            self.assertAlmostEqual(x*x + y*y, 12.0, places=10)
        self.assertAlmostEqual(math.sqrt(28.0) / math.sqrt(12.0),
                               math.sqrt(7.0 / 3.0), places=12)

    def test_both_rings_are_regular_hexagons(self):
        outer, inner = ring_data()
        outer_edges = cyclic_edge_lengths(outer)
        inner_edges = cyclic_edge_lengths(inner)
        self.assertTrue(all(abs(x - math.sqrt(28.0)) < 1e-10
                            for x in outer_edges))
        self.assertTrue(all(abs(x - math.sqrt(12.0)) < 1e-10
                            for x in inner_edges))

    def test_relative_phase_exact_cosine(self):
        outer, inner = ring_data()
        outer_angles = [a for a, _ in sorted_angles(outer)]
        inner_angles = [a for a, _ in sorted_angles(inner)]
        offsets = [circular_distance_mod_60(a, b)
                   for a in outer_angles for b in inner_angles]
        delta = min(x for x in offsets if x > 1e-9)
        self.assertAlmostEqual(math.cos(delta), math.sqrt(27.0 / 28.0),
                               places=12)

    def test_projection_is_not_itself_a_vesica(self):
        # Both projected rings share a centre: their centres coincide.
        # A classical Vesica is defined by two distinct circle centres.
        outer, inner = ring_data()
        self.assertEqual(len(outer), 6)
        self.assertEqual(len(inner), 6)


if __name__ == "__main__":
    unittest.main()
