#!/usr/bin/env python3
"""Exact SymPy audit for the Naressi A1 quadric deformation and conic boundary."""
import sympy as sp

def audit():
    x, y, z, w, a, b = sp.symbols("x y z w a b")
    F = x**2 + y*z - a*x - b
    grad = sp.Matrix([sp.diff(F, q) for q in (x, y, z)])
    critical = {x: a/2, y: 0, z: 0}
    critical_value = sp.factor(F.subs(critical))
    assert grad.subs(critical) == sp.zeros(3, 1)
    assert sp.simplify(critical_value + (a**2 + 4*b)/4) == 0

    hessian = sp.hessian(F, (x, y, z))
    assert hessian == sp.Matrix([[2,0,0],[0,0,1],[0,1,0]])
    assert hessian.det() == -2

    Fh = x**2 + y*z - a*x*w - b*w**2
    Q = sp.Matrix([
        [1,0,0,-a/2], [0,0,sp.Rational(1,2),0],
        [0,sp.Rational(1,2),0,0], [-a/2,0,0,-b]
    ])
    X = sp.Matrix([x,y,z,w])
    assert sp.expand((X.T*Q*X)[0] - Fh) == 0
    assert sp.simplify(Q.det() - (a**2 + 4*b)/16) == 0
    assert sp.expand(Fh.subs(w,0) - (x**2+y*z)) == 0

    ts = sp.symbols("t1:7")
    def chord(i,j):
        s,t = ts[i-1],ts[j-1]
        return sp.Matrix([s+t,1,-s*t])
    def tangent(i):
        t=ts[i-1]
        return sp.Matrix([2*t,1,-t**2])
    def meet_chords(i,j,k,l):
        return chord(i,j).cross(chord(k,l))

    A=meet_chords(1,2,4,5)
    B=meet_chords(2,3,5,6)
    C=meet_chords(3,4,6,1)
    pascal=sp.factor(sp.Matrix.hstack(A,B,C).det())
    assert pascal == 0

    def vertex(i,j):
        return tangent(i).cross(tangent(j))
    def connector(i,j,k,l):
        return vertex(i,j).cross(vertex(k,l))
    d1=connector(1,2,4,5)
    d2=connector(2,3,5,6)
    d3=connector(3,4,6,1)
    brianchon=sp.factor(sp.Matrix.hstack(d1,d2,d3).det())
    assert brianchon == 0

    xp=sp.symbols("xp")
    reduced=sp.expand(F.subs(x,xp+a/2))
    assert sp.expand(reduced-(xp**2+y*z-(b+a**2/4))) == 0

    return {
        "critical_point": (a/2,0,0),
        "critical_value": str(critical_value),
        "discriminant": "a**2 + 4*b",
        "affine_hessian_det": str(hessian.det()),
        "projective_quadric_det": str(sp.factor(Q.det())),
        "fixed_conic_at_infinity": "X**2 + Y*Z = 0",
        "pascal_six_parameter_determinant": str(pascal),
        "brianchon_six_parameter_determinant": str(brianchon),
        "translation_normal_form": "xp**2 + y*z - (b + a**2/4)",
        "status": "PASS"
    }

if __name__ == "__main__":
    print(audit())
