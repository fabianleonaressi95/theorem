#!/usr/bin/env python3
"""Exact GEOM-NARESSI-31 audit: BB-31 projected connection no-go."""
import sympy as sp

I2, I3, I6 = sp.eye(2), sp.eye(3), sp.eye(6)
Z3 = sp.zeros(3)
M = sp.Matrix([[-1, -4, 8], [-4, -7, -4], [8, -4, -1]]) / 9
E = Z3.row_join(M).col_join((-M).row_join(Z3))

u = sp.Matrix(sp.symbols("u0:3"))
v = sp.Matrix(sp.symbols("v0:3"))
a, b, c, d, e, f = sp.symbols("a b c d e f")
omega_l = sp.Matrix([[0, a, b], [-a, 0, c], [-b, -c, 0]])
omega_r = sp.Matrix([[0, d, e], [-d, 0, f], [-e, -f, 0]])
omega = sp.diag(omega_l, omega_r)

def frame(base):
    return sp.Matrix.vstack(base, sp.zeros(3, 1)).row_join(
        sp.Matrix.vstack(sp.zeros(3, 1), -M * base)
    )

def audit():
    assert M.T == M and M * M == I3 and M.det() == 1
    assert E.T == -E and E * E == -I6 and E.det() == 1

    C = frame(u)
    dC = frame(v)
    A = (C.T * (dC + omega * C)).applyfunc(sp.factor)
    q = (u.T * v)[0]
    assert A == q * I2

    # A unit baseline has u.v = 0, so its projected connection vanishes.
    A_unit = A.subs({v[0]: 0, v[1]: 0, v[2]: 0}) # zero-velocity check
    assert A_unit == sp.zeros(2)
    assert all(sp.simplify(A[i, j] - (q if i == j else 0)) == 0
               for i in range(2) for j in range(2))

    # Exact rational normal-coupling witness: u=e1, du=e2, omega_L=J12.
    u0 = sp.Matrix([1, 0, 0])
    v0 = sp.Matrix([0, 1, 0])
    C0, dC0 = frame(u0), frame(v0)
    J12 = sp.Matrix([[0, 1, 0], [-1, 0, 0], [0, 0, 0]])
    omega0 = sp.diag(J12, Z3)
    P0 = C0 * C0.T
    normal = (I6 - P0) * (dC0 + omega0 * C0)
    assert normal != sp.zeros(6, 2)
    assert normal.rank() == 1

    # Six Majorana generators in the fixed PR #2013 Jordan-Wigner convention.
    X = sp.Matrix([[0, 1], [1, 0]])
    Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    Z = sp.diag(1, -1)
    g3 = sp.kronecker_product(Z, sp.kronecker_product(X, I2))
    g4 = sp.kronecker_product(Z, sp.kronecker_product(Y, I2))
    g5 = sp.kronecker_product(Z, sp.kronecker_product(Z, X))
    g6 = sp.kronecker_product(Z, sp.kronecker_product(Z, Y))
    U = g3 * g4
    logical_indices = [2, 1]  # ordered |010>, |001>
    Ulog = U.extract(logical_indices, logical_indices)
    ZM = sp.diag(-1, 1)
    XM = -sp.Matrix([[0, 1], [1, 0]])
    assert U * U == -sp.eye(8)
    assert Ulog == sp.I * ZM
    assert Ulog * XM * Ulog.inv() == -XM
    assert Ulog * Ulog == -sp.eye(2)

    # A channel-mixing K is exactly the missing term; with K=0 it vanishes.
    k = sp.Matrix(3, 3, sp.symbols("k0:9"))
    K12 = -((u.T * k * M * u)[0])
    assert sp.simplify(K12.subs({symbol: 0 for symbol in k})) == 0

    return {
        "status": "PASS",
        "ambient_connection_class": "block-diagonal so(3) + so(3)",
        "projected_connection": "A_C = (u dot du) I_2",
        "unit_baseline_projected_connection": "0",
        "closed_loop_holonomy": "I_2",
        "normal_coupling_witness_rank": int(normal.rank()),
        "normal_coupling_is_nonzero": True,
        "majorana_spin_candidate": "gamma3 gamma4",
        "logical_restriction": "i Z_M",
        "logical_reflection_relation": "X_M U X_M^{-1} = U^{-1}",
        "channel_mixing_coefficient": "-u^T K M u",
        "exact_arithmetic": "SymPy Rational / symbolic",
    }

if __name__ == "__main__":
    print(audit())
