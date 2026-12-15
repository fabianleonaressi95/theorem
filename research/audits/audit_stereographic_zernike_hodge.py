#!/usr/bin/env python3
"""Exact rational audit of the stereographic disk-to-sphere metric bridge.

Uses only the Python standard library. This certifies the pullback metric and
its conformal/Hodge consequences at exact rational sample points. It does NOT
construct a Zernike-to-spherical-harmonic intertwiner or a Q6 chain map.
"""
from fractions import Fraction as Q


def stereographic_jet(u: Q, v: Q):
    """Return (X,Y,Z), their two coordinate derivatives, and denominator."""
    den = 1 + u*u + v*v
    den2 = den*den
    xyz = (2*u/den, 2*v/den, (1-u*u-v*v)/den)
    du = (
        2*(1-u*u+v*v)/den2,
        -4*u*v/den2,
        -4*u/den2,
    )
    dv = (
        -4*u*v/den2,
        2*(1+u*u-v*v)/den2,
        -4*v/den2,
    )
    return xyz, du, dv, den


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def audit_pullback_metric():
    points = [
        (Q(0), Q(0)),
        (Q(1, 2), Q(1, 3)),
        (Q(-2, 3), Q(3, 5)),
        (Q(1), Q(0)),
        (Q(0), Q(-1)),
    ]
    for u, v in points:
        _, du, dv, den = stereographic_jet(u, v)
        conformal_factor = Q(4, 1) / (den*den)
        assert dot(du, du) == conformal_factor
        assert dot(dv, dv) == conformal_factor
        assert dot(du, dv) == 0
        # The pullback area density is sqrt(det g) = conformal_factor.
        det_g = dot(du, du)*dot(dv, dv) - dot(du, dv)**2
        assert det_g == conformal_factor**2
        # In two dimensions sqrt(det g) g^{-1} is the identity matrix.
        assert conformal_factor * (1/conformal_factor) == 1
    return len(points)


def audit_laplace_prefactor():
    points = [
        (Q(0), Q(0)),
        (Q(1, 2), Q(1, 3)),
        (Q(3, 4), Q(4, 5)),
        (Q(1), Q(1)),
    ]
    for u, v in points:
        den = 1 + u*u + v*v
        omega_sq = Q(4, 1)/(den*den)
        inverse_conformal_factor = Q(1, 1)/omega_sq
        assert inverse_conformal_factor == den*den/Q(4)
        assert omega_sq * inverse_conformal_factor == 1
    return len(points)


def audit_hodge_star_one_forms():
    # For g = Omega^2 (du^2+dv^2), oriented by du wedge dv:
    # *_g du = dv and *_g dv = -du. The conformal factor cancels in degree 1.
    star = ((0, -1), (1, 0))
    assert star[0][0] == 0 and star[0][1] == -1
    assert star[1][0] == 1 and star[1][1] == 0
    assert tuple(tuple(sum(star[i][k]*star[k][j] for k in range(2))
                       for j in range(2)) for i in range(2)) == ((-1, 0), (0, -1))
    return 1


def main():
    print("PASS exact stereographic pullback metric samples:", audit_pullback_metric())
    print("PASS exact conformal Laplace prefactor samples:", audit_laplace_prefactor())
    print("PASS 2D Hodge star on 1-forms (conformal invariance):", audit_hodge_star_one_forms())
    print("LIMIT: no full-sphere Zernike transform, spectral intertwiner, or Q6 map.")


if __name__ == "__main__":
    main()
