import unittest
from itertools import combinations

from scripts.audit_q6_g1_boundary_atlas import (
    BASE_TETRAHEDRA,
    N,
    REMOVED_BALLS,
    TUBES,
    audit,
    selected_balls,
    tube_tetrahedra,
    tube_boundary_triangles,
)


class TestQ6G1BoundaryAtlas(unittest.TestCase):
    def test_base_sphere_counts(self):
        self.assertEqual(N * N, 266256)
        self.assertEqual(BASE_TETRAHEDRA, 266256)

    def test_deleted_balls_are_vertex_disjoint(self):
        balls = selected_balls()
        self.assertEqual(len(balls), REMOVED_BALLS)
        vertices = [v for ball in balls for v in ball]
        self.assertEqual(len(vertices), len(set(vertices)))

    def test_each_tube_has_twelve_tetrahedra(self):
        balls = selected_balls()
        for r in range(TUBES):
            self.assertEqual(
                len(tube_tetrahedra(balls[2*r], balls[2*r+1])),
                12,
            )

    def test_tube_boundary_is_exactly_the_two_end_spheres(self):
        balls = selected_balls()
        for r in range(TUBES):
            expected = {
                tuple(sorted(face))
                for ball in (balls[2*r], balls[2*r+1])
                for face in combinations(ball, 3)
            }
            self.assertEqual(
                tube_boundary_triangles(balls[2*r], balls[2*r+1]),
                expected,
            )
    def test_global_exact_counts(self):
        result = audit()
        self.assertEqual(result["boundary_atlas_tetrahedra"], 267546)
        self.assertEqual(result["tube_tetrahedra_total"], 1548)
        self.assertEqual(result["all_checks"], "PASS")


if __name__ == "__main__":
    unittest.main()
