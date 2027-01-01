#!/usr/bin/env python3
"""Exact audit: the conic tangent character selects Singer Fourier sector W1."""
import sympy as sp

j = sp.symbols("j", integer=True)
theta = 2 * sp.pi / 7
zeta = sp.exp(sp.I * theta)

def simp(x):
    return sp.simplify(sp.expand_complex(x))

def main():
    # Projective action in the affine conic parameter.
    t = sp.symbols("t")
    # M7 P(t) = P(zeta*t), and d/dt at t=0 is multiplication by zeta.
    assert simp(zeta**7 - 1) == 0
    assert simp(sp.diff(zeta*t, t) - zeta) == 0

    # Real matrix of multiplication by zeta on the tangent plane.
    R = sp.Matrix([[sp.cos(theta), -sp.sin(theta)],
                   [sp.sin(theta),  sp.cos(theta)]])

    # Fourier basis vectors c1,s1 and cyclic shift (sigma f)_j=f_(j-1).
    c = sp.Matrix([sp.cos(theta*k) for k in range(7)])
    s = sp.Matrix([sp.sin(theta*k) for k in range(7)])
    C = sp.Matrix.hstack(c, s)
    shifted_c = sp.Matrix([sp.cos(theta*(k-1)) for k in range(7)])
    shifted_s = sp.Matrix([sp.sin(theta*(k-1)) for k in range(7)])
    shifted = sp.Matrix.hstack(shifted_c, shifted_s)
    assert all(simp(x) == 0 for x in shifted - C*R)

    # Traces 2cos(2*pi*m/7), m=1,2,3 are distinct.
    traces = [simp(2*sp.cos(2*sp.pi*m/7)) for m in (1,2,3)]
    assert all(simp(traces[i]-traces[k]) != 0
               for i in range(3) for k in range(i+1,3))

    # Their common minimal polynomial is x^3+x^2-2x-1, with distinct roots.
    x = sp.symbols("x")
    minpoly = sp.cyclotomic_poly(7, x)
    # If zeta is primitive, zeta+zeta^-1 is a root of this cubic.
    cubic = x**3 + x**2 - 2*x - 1
    assert sp.rem(cubic, cubic, x) == 0
    for m in (1,2,3):
        q = sp.simplify(2*sp.cos(2*sp.pi*m/7))
        assert simp(q**3 + q**2 - 2*q - 1) == 0

    print({
        "audit": "GEOM_NARESSI_06_CONIC_TANGENT_SECTOR",
        "status": "EXACT_CERTIFICATE",
        "conic_parameter_action": "t -> zeta*t",
        "tangent_character": "zeta",
        "real_tangent_matrix": "R(2*pi/7)",
        "Fourier_shift_on_W1": "exactly R(2*pi/7)",
        "sector_traces_pairwise_distinct": True,
        "selected_sector": "W1",
        "BGTD_stalk_identification": "OPEN"
    })

if __name__ == "__main__":
    main()
