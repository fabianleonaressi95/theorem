#!/usr/bin/env python3
"""GEOM-BB-31 exact audit: binocular compensator and invariant 4-form."""
from itertools import combinations
import sympy as sp

I2, I3, I4, I6 = sp.eye(2), sp.eye(3), sp.eye(4), sp.eye(6)
Z3 = sp.zeros(3)
M = sp.Matrix([[-1, -4, 8], [-4, -7, -4], [8, -4, -1]]) / 9
E = Z3.row_join(M).col_join((-M).row_join(Z3))
c1 = sp.Matrix([1, 0, 0, 0, 0, 0])
c2 = E * c1
C = c1.row_join(c2)
P = C * C.T
A = sp.Matrix([[0, 1], [-1, 0]])
B = C.T * E * C
G = sp.kronecker_product(A, B)
v = sp.Matrix([0, 1, 1, 0])

Hminus = {(0, 1, 2): sp.Integer(1), (3, 4, 5): sp.Integer(-1)}
Hplus = {(0, 1, 2): sp.Integer(1), (3, 4, 5): sp.Integer(1)}
c1_form = {(0,): sp.Integer(1)}
c2_form = {(3,): sp.Rational(1, 9), (4,): sp.Rational(4, 9), (5,): sp.Rational(-8, 9)}


def wedge_forms(left, right):
    out = {}
    for I, a in left.items():
        for J, b in right.items():
            if set(I).intersection(J):
                continue
            seq = list(I) + list(J)
            inversions = sum(
                1 for i in range(len(seq)) for j in range(i + 1, len(seq))
                if seq[i] > seq[j]
            )
            key = tuple(sorted(seq))
            out[key] = out.get(key, 0) + a * b * (-1) ** inversions
    return {k: sp.simplify(x) for k, x in out.items() if x}


def exterior_form_action(matrix, form):
    out = {}
    degree = len(next(iter(form)))
    for source, coeff in form.items():
        for target in combinations(range(6), degree):
            minor = matrix.extract(list(target), list(source)).det()
            if minor:
                out[target] = sp.simplify(out.get(target, 0) + coeff * minor)
    return {k: x for k, x in out.items() if x}


def mask_indices(mask):
    return [i for i in range(6) if mask & (1 << i)]


def exterior_action_matrix(matrix):
    U = sp.zeros(64)
    for source_mask in range(64):
        cols = mask_indices(source_mask)
        for target_mask in range(64):
            rows = mask_indices(target_mask)
            if len(rows) == len(cols):
                U[target_mask, source_mask] = (
                    matrix.extract(rows, cols).det() if rows else 1
                )
    return U


def wedge_operator(form):
    L = sp.zeros(64)
    for source_mask in range(64):
        occupied = set(mask_indices(source_mask))
        for left, coeff in form.items():
            if occupied.intersection(left):
                continue
            seq = list(left) + sorted(occupied)
            inversions = sum(
                1 for i in range(len(seq)) for j in range(i + 1, len(seq))
                if seq[i] > seq[j]
            )
            target_mask = sum(1 << i for i in sorted(seq))
            L[target_mask, source_mask] += coeff * (-1) ** inversions
    return L


def audit():
    assert M.T == M and M * M == I3 and M.det() == 1
    assert E.T == -E and E * E == -I6 and E.det() == 1
    assert (c1.T * c1)[0] == 1 and (c2.T * c2)[0] == 1
    assert (c1.T * c2)[0] == 0
    assert E * c1 == c2 and E * c2 == -c1
    assert C.T * C == I2
    assert B == -A and B * B == -I2
    assert P.T == P and P * P == P and P.rank() == 2
    assert E * P * E.T == P
    assert G * G == I4 and G * v == v
    assert v != sp.zeros(4, 1)
    assert (I4 + G).rank() == 2 and (I4 - G).rank() == 2

    # Wedge image of the invariant tensor:
    # Hminus wedge c2 + Hplus wedge c1.
    Xi = wedge_forms(Hminus, c2_form)
    for key, coeff in wedge_forms(Hplus, c1_form).items():
        Xi[key] = Xi.get(key, 0) + coeff
    Xi = {k: sp.simplify(x) for k, x in Xi.items() if x}
    expected_Xi = {
        (0, 1, 2, 3): sp.Rational(1, 9),
        (0, 1, 2, 4): sp.Rational(4, 9),
        (0, 1, 2, 5): sp.Rational(-8, 9),
        (0, 3, 4, 5): sp.Integer(-1),
    }
    assert Xi == expected_Xi
    assert exterior_form_action(E, Xi) == Xi
    assert Xi

    # Fock-space operator K(Xi)=wedge(Xi)+wedge(Xi)^*.
    U = exterior_action_matrix(E)
    L = wedge_operator(Xi)
    K = L + L.T
    assert U.T * U == sp.eye(64)
    assert K == K.T and K != sp.zeros(64)
    assert U * K * U.T == K
    parity_checks = 0
    for i in range(64):
        for j in range(64):
            if K[i, j] != 0:
                assert len(mask_indices(i)) % 2 == len(mask_indices(j)) % 2
                parity_checks += 1

    # Connection projection and nonzero normal coupling witness.
    basis = [
        sp.Matrix([[0, 0, 0], [0, 0, -1], [0, 1, 0]]),
        sp.Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]]),
        sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]]),
    ]
    projected_checks = 0
    normal_coupling_witness = False
    for XL in basis:
        for XR in basis:
            W = sp.zeros(6)
            W[:3, :3] = XL
            W[3:, 3:] = XR
            assert C.T * W * C == sp.zeros(2)
            if (I6 - P) * W * C != sp.zeros(6, 2):
                normal_coupling_witness = True
            projected_checks += 1
    assert normal_coupling_witness

    return {
        "status": "PASS",
        "M_E_exact_checks": True,
        "baseline_compensator_frame_orthonormal": True,
        "compensator_action": "B=-A; B^2=-I2",
        "tensor_action_square": "I4",
        "fixed_tensor_nonzero": True,
        "fixed_tensor": "Hminus tensor c2 + Hplus tensor c1",
        "projector_exchange_invariant": True,
        "wedge_image_nonzero": True,
        "Xi_coefficients": {
            "e0123": "1/9", "e0124": "4/9", "e0125": "-8/9", "e0345": "-1"
        },
        "Lambda4E_Xi_equals_Xi": True,
        "Fock_operator_dimension": 64,
        "K_Xi_self_adjoint": True,
        "K_Xi_exchange_invariant": True,
        "K_Xi_parity_even_nonzero_entries": parity_checks,
        "block_connection_projected_generator_checks": projected_checks,
        "projected_connection_coefficients_zero_in_adapted_frame": True,
        "normal_second_fundamental_form_nonzero_witness": normal_coupling_witness,
        "exact_arithmetic": "SymPy Rational",
    }


if __name__ == "__main__":
    print(audit())
