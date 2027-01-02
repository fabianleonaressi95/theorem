#!/usr/bin/env python3
"""Exact audit of the BB-31 projective/Mobius baseline transition."""
import sympy as sp

I2, I3, I6 = sp.eye(2), sp.eye(3), sp.eye(6)
Z3 = sp.zeros(3)
M = sp.Matrix([[-1, -4, 8], [-4, -7, -4], [8, -4, -1]]) / 9

def C(u):
    return sp.Matrix.vstack(u, sp.zeros(3, 1)).row_join(
        sp.Matrix.vstack(sp.zeros(3, 1), -M*u)
    )

def audit():
    assert M.T == M and M*M == I3 and M.det() == 1
    s = sp.symbols("s", real=True)
    u = sp.Matrix([sp.cos(sp.pi*s), sp.sin(sp.pi*s), 0])
    du = sp.diff(u, s)
    assert sp.simplify((u.T*u)[0] - 1) == 0
    assert sp.simplify((u.T*du)[0]) == 0
    C0, C1 = C(u.subs(s, 0)), C(u.subs(s, 1))
    assert C1 == -C0
    assert C0.T*C0 == I2
    assert C1.T*C1 == I2
    transition = sp.simplify(C0.T*C1)
    assert transition == -I2
    assert transition.det() == 1
    assert transition.trace() == -2

    # Along the lift, C^T dC=(u^T du) I_2=0.
    A = sp.simplify(C(u).T * sp.diff(C(u), s))
    assert A == sp.zeros(2)

    # Six Majorana generators in the fixed PR #2013 Jordan-Wigner convention.
    X = sp.Matrix([[0, 1], [1, 0]])
    Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    Z = sp.diag(1, -1)
    g3 = sp.kronecker_product(Z, sp.kronecker_product(X, I2))
    g4 = sp.kronecker_product(Z, sp.kronecker_product(Y, I2))
    U = g3*g4
    logical_indices = [2, 1]  # ordered |010>, |001>
    Ulog = U.extract(logical_indices, logical_indices)
    ZM = sp.diag(-1, 1)
    assert U*U == -sp.eye(8)
    assert Ulog == sp.I*ZM

    # Since (gamma3 gamma4)^2=-I, exp((pi/2) gamma3 gamma4)=gamma3 gamma4.
    # This is the exact half-angle Spin lift of the vector rotation by pi.
    return {
        "status": "PASS",
        "base_loop": "generator of pi_1(RP^2)=Z2; lift ends at -u(0)",
        "local_projected_connection": "0",
        "frame_transition": "-I_2",
        "vector_plane_holonomy": "rotation by pi",
        "spin_lift": "+/- gamma3 gamma4",
        "chosen_logical_spin_lift": "i Z_M",
        "spin_lift_square": "-I",
        "exact_arithmetic": "SymPy symbolic / Rational",
    }

if __name__ == "__main__":
    print(audit())
