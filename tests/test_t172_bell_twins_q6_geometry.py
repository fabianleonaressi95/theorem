import unittest
from fractions import Fraction
from itertools import combinations, product

from scripts.audit_t172_bell_twins_q6_geometry import (
    SIGNS, profiles, mixed_moments, twin_vertices, local_facet_values,
    stochastic_facet_values, q6_vertices, q6_edges, q6_squares,
    diagonal_profiles, paired_move_edges, antipodal_classes,
    quotient_edge_pairs, quotient_triangle_holonomies, gram_determinant, audit,
)


class TestT172BellTwinsQ6Geometry(unittest.TestCase):
    def test_eight_profiles_project_to_four_tetrahedron_vertices(self):
        ps = profiles()
        vertices = twin_vertices()
        self.assertEqual(len(ps), 8)
        self.assertEqual(len(vertices), 4)
        for v in vertices:
            self.assertEqual(v[0] * v[1] * v[2], 1)
            self.assertEqual(sum(mixed_moments(c) == v for c in ps), 2)

    def test_local_deterministic_facets(self):
        for c in profiles():
            values = local_facet_values(mixed_moments(c))
            self.assertTrue(all(v >= -1 for v in values))

    def test_stochastic_local_facets_exact_rational_grid(self):
        grid = [Fraction(k, 2) for k in range(-2, 3)]
        for m in product(grid, repeat=3):
            self.assertTrue(all(v >= -1 for v in stochastic_facet_values(m)))

    def test_antipodal_quotient_is_four_classes(self):
        classes = antipodal_classes()
        self.assertEqual(len(classes), 4)
        self.assertTrue(all(len(c) == 2 for c in classes))
        self.assertEqual(set().union(*classes), set(profiles()))

    def test_q6_f_vector(self):
        vertices = q6_vertices()
        self.assertEqual(len(vertices), 64)
        self.assertEqual(len(q6_edges(vertices)), 192)
        self.assertEqual(len(q6_squares()), 240)

    def test_diagonal_has_no_induced_q6_edges(self):
        diagonal = diagonal_profiles()
        self.assertEqual(len(diagonal), 8)
        self.assertTrue(all(
            sum(a != b for a, b in zip(x, y)) != 1
            for x, y in combinations(diagonal, 2)
        ))

    def test_twin_preserving_moves_form_q3(self):
        moves = paired_move_edges()
        self.assertEqual(len(moves), 12)
        for (c, _), (d, _) in moves:
            self.assertEqual(sum(x != y for x, y in zip(c, d)), 1)
            q6_c = c + c
            q6_d = d + d
            self.assertEqual(sum(x != y for x, y in zip(q6_c, q6_d)), 2)

    def test_quotient_move_graph_is_k4_with_double_edge_cover(self):
        quotient = quotient_edge_pairs()
        self.assertEqual(len(quotient), 6)
        self.assertEqual(set(quotient.values()), {2})

    def test_descended_so3_connection_has_four_pi_triangle_holonomies(self):
        rows = quotient_triangle_holonomies()
        self.assertEqual(len(rows), 4)
        for row in rows:
            self.assertEqual(row["trace"], "-1")
            self.assertEqual(row["determinant"], "1")
            self.assertTrue(row["squared_is_identity"])
            self.assertTrue(row["is_orthogonal"])

    def test_elliptope_and_strict_inclusions_witnesses(self):
        self.assertAlmostEqual(gram_determinant(-0.5, -0.5, -0.5), 0.0)
        self.assertLess(gram_determinant(1.0, 1.0, -1.0), 0.0)
        for v in twin_vertices():
            self.assertGreaterEqual(gram_determinant(*v), -1e-12)

    def test_complete_audit(self):
        result = audit()
        self.assertEqual(result["q6"]["vertices"], 64)
        self.assertEqual(result["q6"]["edges"], 192)
        self.assertEqual(result["q6"]["square_2_faces"], 240)
        self.assertTrue(result["quotient_connection"]["all_holonomies_exact_pi_rotations"])
        self.assertEqual(result["stochastic_locality"]["exact_rational_grid_points"], 125)


if __name__ == "__main__":
    unittest.main()
