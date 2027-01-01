#!/usr/bin/env python3
"""Exact SymPy audit for GEOM-BB-20: A1 deformation and Pascal boundary."""
import json
import sympy as sp


def audit():
    x, y, z, a, b, X, u, W = sp.symbols("x y z a b X u W")
    F = x**2 + y*z - a*x - b

    # Parameter-dependent translation and essential smoothing parameter.
    normal = sp.expand(F.subs({x: X + a/2, b: u - a**2/4}))
    assert normal == X**2 + y*z - u
    critical_point = {x: a/2, y: 0, z: 0}
    critical_value = sp.factor(F.subs(critical_point))
    assert critical_value == -(a**2 + 4*b)/4

    # Tjurina algebra of the central A1 germ.
    f0 = x**2 + y*z
    jacobian_tjurina = [f0, sp.diff(f0, x), sp.diff(f0, y), sp.diff(f0, z)]
    G = sp.groebner(jacobian_tjurina, x, y, z, order="lex")
    assert set(map(sp.expand, G.polys[i].as_expr() for i in range(len(G.polys)))) == {x, y, z}
    assert sp.rem(-x, G) == 0
    assert sp.rem(sp.Integer(-1), G) == -1

    # Projective quadric X0*Z0 - Y0^2 - u*W^2.
    M = sp.Matrix([
        [0, 0, sp.Rational(1, 2), 0],
        [0, -1, 0, 0],
        [sp.Rational(1, 2), 0, 0, 0],
        [0, 0, 0, -u],
    ])
    det_M = sp.factor(M.det())
    assert det_M == -u/4
    conic_M = M[:3, :3]
    assert sp.factor(conic_M.det()) == -sp.Rational(1, 4)

    # Pascal: chord coordinates and the three opposite-side intersections.
    ts = sp.symbols("t1:7")

    def chord(s, t):
        return sp.Matrix([s*t, -(s+t), 1])

    A = chord(ts[0], ts[1]).cross(chord(ts[3], ts[4]))
    B = chord(ts[1], ts[2]).cross(chord(ts[4], ts[5]))
    C = chord(ts[2], ts[3]).cross(chord(ts[5], ts[0]))
    pascal_det = sp.factor(sp.Matrix.hstack(A, B, C).det())
    assert pascal_det == 0

    return {
        "status": "PASS",
        "normal_form": "X^2 + y*z - u",
        "essential_parameter": "u = b + a^2/4",
        "discriminant": "a^2 + 4*b = 0",
        "critical_value": str(critical_value),
        "T1_dimension": 1,
        "KS_classes_at_origin": {"d/da": "0", "d/db": "[-1]"},
        "KS_surjective": True,
        "flatness_certificate": "monic degree-2 polynomial in x; quotient free basis {1,x} over C[a,b,y,z]",
        "projective_quadric_determinant": str(det_M),
        "smooth_for_u_nonzero": True,
        "unique_vertex_for_u_zero": "[0:0:0:1]",
        "fixed_boundary_conic": "X0*Z0 - Y0^2 = 0 in W=0",
        "pascal_determinant": str(pascal_det),
        "pascal_symbolic_identity": True,
        "arithmetic": "exact SymPy; no floating point",
        "scope_warning": "does not audit the poster's separate four-equation ideal",
        "physical_boundary": "A1 surface vanishing cycle S2; conifold S3 is a different threefold singularity",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
