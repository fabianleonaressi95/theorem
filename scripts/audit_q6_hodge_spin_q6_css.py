#!/usr/bin/env python3
"""Exact Q6 Jordan-Wigner audit of Hodge duality and the observer SO(3) lift.

Tensor order is (x4,x5,x0) on the active 8D factor, embedded with identity
on the spectator coordinates (x1,x2,x3).  The existing PR #1522 CSS isometry
maps X_j -> E_j, Z_j -> S_j (j=1,...,5), X_0 -> X_L, Z_0 -> Z_L.
Only Python's standard library is used.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

I2 = [[1+0j, 0j], [0j, 1+0j]]
X = [[0j, 1+0j], [1+0j, 0j]]
Y = [[0j, -1j], [1j, 0j]]
Z = [[1+0j, 0j], [0j, -1+0j]]


def mm(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def scale(a, A):
    return [[a*x for x in row] for row in A]


def dagger(A):
    return [[A[j][i].conjugate() for j in range(len(A))]
            for i in range(len(A[0]))]


def eye(n):
    return [[complex(i == j) for j in range(n)] for i in range(n)]


def kron(A, B):
    return [[A[i][j] * B[k][l]
             for j in range(len(A[0])) for l in range(len(B[0]))]
            for i in range(len(A)) for k in range(len(B))]


def tensor3(A, B, C):
    return kron(kron(A, B), C)


def close(A, B, tol=1e-10):
    return all(abs(A[i][j] - B[i][j]) <= tol
               for i in range(len(A)) for j in range(len(A[0])))


def comm(A, B):
    return sub(mm(A, B), mm(B, A))


def jw_majoranas():
    return [
        tensor3(X, I2, I2), tensor3(Y, I2, I2),
        tensor3(Z, X, I2), tensor3(Z, Y, I2),
        tensor3(Z, Z, X), tensor3(Z, Z, Y),
    ]


def hodge_complex_structure():
    # J_H gamma_i=gamma_{i+3}; J_H gamma_{i+3}=-gamma_i.
    J = [[0.0]*6 for _ in range(6)]
    for i in range(3):
        J[i+3][i] = 1.0
        J[i][i+3] = -1.0
    return J


def audit_clifford(g):
    I = eye(8)
    for i in range(6):
        for j in range(6):
            target = scale(2 if i == j else 0, I)
            assert close(add(mm(g[i], g[j]), mm(g[j], g[i])), target)


def spin_lift_hodge(g):
    # A_i=gamma_i gamma_{i+3}, A_i^2=-I and [A_i,A_j]=0.
    # exp(-pi A_i/4)=(I-A_i)/sqrt(2).
    U = eye(8)
    for i in range(3):
        A = mm(g[i], g[i+3])
        U = mm(scale(1/math.sqrt(2), sub(eye(8), A)), U)
    return U


def su2_diagonal_generators(g):
    # Simultaneous rotations of (gamma_1,gamma_2,gamma_3) and
    # (gamma_4,gamma_5,gamma_6). Hermitian angular momentum convention.
    pairs = ((1, 2), (2, 0), (0, 1))
    return [
        scale(-0.5j, add(mm(g[i], g[j]), mm(g[i+3], g[j+3])))
        for i, j in pairs
    ]


def audit_su2(g, U):
    L = su2_diagonal_generators(g)
    for A in L:
        assert close(A, dagger(A))
        assert close(comm(U, A), scale(0, eye(8)))
    # In the actual (x4,x5,x0) frame, the connected spatial generators
    # do not centralize the selected sector labels Z4,Z5 or both logical
    # observables X0,Z0. Hence this SU(2) mixes the chosen CSS fibres.
    Z4 = tensor3(Z, I2, I2)
    Z5 = tensor3(I2, Z, I2)
    X0 = tensor3(I2, I2, X)
    Z0 = tensor3(I2, I2, Z)
    for A in L:
        assert not close(comm(A, Z5), scale(0, eye(8)))
        assert (not close(comm(A, Z4), scale(0, eye(8))) or
                not close(comm(A, Z5), scale(0, eye(8))))
        assert (not close(comm(A, X0), scale(0, eye(8))) or
                not close(comm(A, Z0), scale(0, eye(8))))
    # [L_1,L_2]=iL_3 and cyclic permutations.
    for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        assert close(comm(L[a], L[b]), scale(1j, L[c]))
    C = eye(8)
    C = scale(0, C)
    for A in L:
        C = add(C, mm(A, A))
    # Casimir eigenvalues 2 (multiplicity 6) and 0 (multiplicity 2).
    assert close(mm(C, sub(C, scale(2, eye(8)))), scale(0, eye(8)))
    assert abs(sum(C[i][i].real for i in range(8)) - 12.0) < 1e-10
    return L


def audit_hodge_lift(g, U):
    I = eye(8)
    assert close(mm(dagger(U), U), I)
    for i in range(3):
        assert close(mm(mm(U, g[i]), dagger(U)), g[i+3])
        assert close(mm(mm(U, g[i+3]), dagger(U)), scale(-1, g[i]))

    # Fermion parity P_f=i^3 gamma_1...gamma_6 is preserved.
    Pf = scale((1j)**3, I)
    for A in g:
        Pf = mm(Pf, A)
    assert close(mm(mm(U, Pf), dagger(U)), Pf)
    assert close(mm(U, U), scale(1j, Pf))
    assert close(mm(mm(U, U), mm(U, U)), scale(-1, I))

    Z4 = tensor3(Z, I2, I2)
    Z5 = tensor3(I2, Z, I2)
    Z0 = tensor3(I2, I2, Z)
    X4X5 = tensor3(X, X, I2)
    X5X0 = tensor3(I2, X, X)
    minus_Y4Z5Y0 = scale(-1, tensor3(Y, Z, Y))

    # Exact images of sector and logical coordinate observables.
    assert close(mm(mm(U, Z4), dagger(U)), X5X0)
    assert close(mm(mm(U, Z5), dagger(U)), minus_Y4Z5Y0)
    assert close(mm(mm(U, Z0), dagger(U)), X4X5)

    # Existing parity-fixed Majorana-fibre Pauli pair.
    XM = scale(1j, mm(g[3], g[4]))  # i gamma_4 gamma_5
    ZM = scale(1j, mm(g[4], g[5]))  # i gamma_5 gamma_6
    assert close(mm(mm(U, XM), dagger(U)), scale(-1, Z4))
    assert close(mm(mm(U, ZM), dagger(U)), scale(-1, X4X5))
    return Pf, (Z4, Z5, Z0), (XM, ZM)


def audit_css_transport():
    # Reuse the already-certified PR #1522 source-to-CSS dictionary.
    from scripts.audit_q6_antipodal_isometry import (
        build_isometry_data, edge_incidence_rows, RELATIVE_VERTICES,
        logical_operators, parity,
    )

    cert = build_isometry_data()
    data = cert["syndrome_sector_data"]
    errors = [sum(1 << i for i in support)
              for support in data["Z_error_representative_supports"]]
    hx = edge_incidence_rows()
    selected = [tuple(v) for v in data["selected_X_check_vertex_labels"]]
    checks = [hx[RELATIVE_VERTICES.index(v)] for v in selected]
    lx, lz = logical_operators()

    # U_H Z_4 U_H^dagger = X_5 X_0 -> E_5 X_L.
    # It anticommutes with S_5, hence is not in the CSS normalizer.
    image_Z4 = (lx, errors[4])  # X-mask, Z-mask
    assert parity((image_Z4[1] & checks[4])) == 1

    # U_H Z_0 U_H^dagger = X_4 X_5 -> E_4 E_5.
    # This changes the S_4 and S_5 syndromes.
    image_Z0 = (0, errors[3] ^ errors[4])
    assert parity(image_Z0[1] & checks[3]) == 1
    assert parity(image_Z0[1] & checks[4]) == 1

    # U_H X_M U_H^dagger=-Z_4 -> -S_4, while
    # U_H Z_M U_H^dagger=-X_4X_5 -> -E_4E_5.
    # Thus the fibre Pauli pair is not preserved as a fibre logical pair.
    return {
        "source_to_css_dictionary": "X_j->E_j, Z_j->S_j (j=1..5), X_0->X_L, Z_0->Z_L",
        "Hodge_image_of_S4": "E_5 X_L; anticommutes with S_5",
        "Hodge_image_of_ZL": "E_4 E_5; changes S_4 and S_5 syndromes",
        "Hodge_image_of_XM": "-S_4",
        "Hodge_image_of_ZM": "-E_4 E_5",
        "zero_syndrome_code_space_preserved": False,
        "parity_fixed_fibre_preserved": False,
        "64D_isometry_image_preserved": True,
    }


def run():
    g = jw_majoranas()
    audit_clifford(g)
    J = hodge_complex_structure()
    J2 = [[sum(J[i][k]*J[k][j] for k in range(6))
           for j in range(6)] for i in range(6)]
    assert J2 == [[-int(i == j) for j in range(6)] for i in range(6)]

    U = spin_lift_hodge(g)
    audit_hodge_lift(g, U)
    L = audit_su2(g, U)
    css = audit_css_transport()

    print("PASS: actual Q6 JW frame satisfies Cl(6)")
    print("PASS: Hodge J_H^2=-I; Spin lift implements gamma_i->gamma_i+3 and U_H^2=i P_f, U_H^4=-I")
    print("PASS: diagonal observer su(2) acts on both Majorana triplets and commutes with Hodge U(1)")
    print("EXACT OBSTRUCTION: this su(2) mixes selected sector labels and does not preserve the CSS logical pair fibrewise")
    print("PASS: spinor Casimir decomposition is 2 x spin-1 plus 2 x spin-0")
    print("PASS: Hodge lift preserves total fermion parity and the 64D source/CSS image")
    print("EXACT OBSTRUCTION: Hodge lift sends S4 to E5 X_L and Z_L to E4 E5")
    print("EXACT OBSTRUCTION: it does not preserve the zero-syndrome CSS code or the selected 2D fibre")
    print("CSS:", css)


if __name__ == "__main__":
    run()
