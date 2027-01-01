#!/usr/bin/env python3
"""Exact SymPy audit for GEOM-BB-20: A1 deformation and Pascal boundary."""
import json
import sympy as sp


def audit():
    x, y, z, a, b, X, u = sp.symbols("x y z a b X u")
    F = x**2 + y*z - a*x - b

    normal = sp.expand(F.subs({x: X + a/2, b: u - a**2/4}))
    assert sp.simplify(normal - (X**2 + y*z - u)) == 0
    critical_point = {x: a/2, y: 0, z: 0}
    critical_value = sp.factor(F.subs(critical_point))
    assert sp.simplify(critical_value + (a**2 + 4*b)/4) == 0

    f0 = x**2 + y*z
    jacobian_tjurina = [f0, sp.diff(f0, x), sp.diff(f0, y), sp.diff(f0, z)]
    G = sp.groebner(jacobian_tjurina, x, y, z, order="lex")
    assert {sp.expand(poly.as_expr()) for poly in G.polys} == {x, y, z}
    assert G.reduce(-x)[1] == 0
    assert G.reduce(sp.Integer(-1))[1] == -1

    M = sp.Matrix([
        [0, 0, sp.Rational(1, 2), 0],
        [0, -1, 0, 0],
        [sp.Rational(1, 2), 0, 0, 0],
        [0, 0, 0, -u],
    ])
    det_M = sp.factor(M.det())
    assert sp.simplify(det_M + u/4) == 0
    conic_M = M[:3, :3]
    assert sp.factor(conic_M.det()) == -sp.Rational(1, 4)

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
