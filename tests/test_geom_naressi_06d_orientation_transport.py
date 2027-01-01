"""Exact algebraic regression checks for GEOM-NARESSI-06D.

These checks validate representative-scaling and boundary determinant identities.
They do not numerically infer fibre topology or replace the proofs in the dossier.
"""
from fractions import Fraction as Q
import unittest


def f_u(point, u):
    a, b, y, w = point
    return a*a - b*b - y*y - u*w*w


def boundary_point(t):
    return ((1 + t*t) / 2, (1 - t*t) / 2, t)


def det3(p, q, r):
    return (
        p[0] * (q[1] * r[2] - q[2] * r[1])
        - p[1] * (q[0] * r[2] - q[2] * r[0])
        + p[2] * (q[0] * r[1] - q[1] * r[0])
    )


class OrientationTransportChirotopeTests(unittest.TestCase):
    def test_quadratic_sign_is_invariant_under_projective_rescaling(self):
        z = (Q(2), Q(1), Q(1), Q(3))
        for u in (Q(-2), Q(0), Q(3)):
            base = f_u(z, u)
            for lam in (Q(-3), Q(-1, 2), Q(2), Q(5)):
                self.assertEqual(f_u(tuple(lam*x for x in z), u), lam*lam*base)
                if base:
                    self.assertEqual(
                        (f_u(tuple(lam*x for x in z), u) > 0),
                        (base > 0),
                    )

    def test_boundary_rational_parametrization_lies_on_fixed_conic(self):
        for t in (Q(-3), Q(-1), Q(0), Q(1, 2), Q(2), Q(4)):
            a, b, y = boundary_point(t)
            self.assertEqual(a*a - b*b - y*y, 0)

    def test_boundary_determinant_is_exact_and_parameter_independent(self):
        ts = (Q(-2), Q(-1), Q(1), Q(3))
        points = [boundary_point(t) for t in ts]
        d = det3(points[0], points[1], points[2])
        self.assertNotEqual(d, 0)
        # The boundary coordinates and their representatives contain no u.
        for u in (Q(-7), Q(-1), Q(1), Q(9)):
            self.assertEqual(
                det3(points[0], points[1], points[2]),
                d,
            )

    def test_global_representative_sign_flip_reverses_chirotope(self):
        p, q, r = (boundary_point(Q(-1)), boundary_point(Q(0)),
                   boundary_point(Q(2)))
        d = det3(p, q, r)
        self.assertNotEqual(d, 0)
        self.assertEqual(det3(tuple(-x for x in p),
                              tuple(-x for x in q),
                              tuple(-x for x in r)), -d)


if __name__ == "__main__":
    unittest.main()
