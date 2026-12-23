import unittest

from scripts.audits.audit_fano_theorem import (
    POINTS,
    audit,
    diagonal_points,
    is_complete_quadrangle,
    line_through,
)


class FanoDiagonalPointTheoremTests(unittest.TestCase):
    def test_fano_incidence_and_all_complete_quadrangles(self):
        result = audit()
        self.assertEqual(result["points"], 7)
        self.assertEqual(result["lines"], 7)
        self.assertEqual(result["complete_quadrangles"], 7)
        self.assertEqual(result["diagonal_collinearity_checks"], 7)

    def test_each_diagonal_triple_is_collinear(self):
        from itertools import combinations

        quadrangles = [
            q for q in combinations(POINTS, 4) if is_complete_quadrangle(q)
        ]
        for a, b, c, d in quadrangles:
            x, y, z = diagonal_points(a, b, c, d)
            self.assertIn(z, line_through(x, y))

    def test_characteristic_boundary(self):
        result = audit()
        self.assertEqual(result["determinant_mod_2"], 0)
        self.assertNotEqual(result["determinant_mod_3"], 0)


if __name__ == "__main__":
    unittest.main()
