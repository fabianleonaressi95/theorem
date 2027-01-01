#!/usr/bin/env python3
"""Exact audit: the conic tangent character selects Singer Fourier sector W1."""
import sympy as sp

theta = 2 * sp.pi / 7
zeta = sp.exp(sp.I * theta)

def simp(x):
    return sp.trigsimp(sp.simplify(sp.expand_trig(x)))

def main():
    t = sp.symbols("t")
    x = sp.symbols("x")

    # Projective conic action M7 P(t)=P(zeta*t); derivative at t=0 is zeta.
    assert sp.simplify(zeta**7 - 1) == 0
    assert sp.simplify(sp.diff(zeta*t, t) - zeta) == 0

    # Real tangent matrix for multiplication by zeta.
    R = sp.Matrix([[sp.cos(theta), -sp.sin(theta)],
                   [sp.sin(theta),  sp.cos(theta)]])

    # Fourier basis c1,s1; cyclic shift is (sigma f)_j=f_(j-1).
    c = sp.Matrix([sp.cos(theta*k) for k in range(7)])
    s = sp.Matrix([sp.sin(theta*k) for k in range(7)])
    C = sp.Matrix.hstack(c, s)
    shifted = sp.Matrix.hstack(
        sp.Matrix([sp.cos(theta*(k-1)) for k in range(7)]),
        sp.Matrix([sp.sin(theta*(k-1)) for k in range(7)]))
    assert all(simp(v) == 0 for v in shifted - C*R)

    # The three sector traces are distinct algebraic numbers.
    traces = [2*sp.cos(2*sp.pi*m/7) for m in (1,2,3)]
    cubic = x**3 + x**2 - 2*x - 1
    for q in traces:
        assert sp.minimal_polynomial(q, x) == cubic
    difference_minpolys = [
        sp.minimal_polynomial(traces[i]-traces[k], x)
        for i in range(3) for k in range(i+1,3)
    ]
    assert all(sp.Poly(p, x).eval(0) != 0 for p in difference_minpolys)

    print({
        "audit": "GEOM_NARESSI_06_CONIC_TANGENT_SECTOR",
        "status": "EXACT_CERTIFICATE",
        "conic_parameter_action": "t -> zeta*t",
        "tangent_character": "zeta",
        "real_tangent_matrix": "R(2*pi/7)",
        "Fourier_shift_on_W1": "exactly R(2*pi/7)",
        "sector_traces_pairwise_distinct": True,
        "sector_trace_minimal_polynomial": str(cubic),
        "selected_sector": "W1",
        "BGTD_stalk_identification": "OPEN"
    })

if __name__ == "__main__":
    main()
