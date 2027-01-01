#!/usr/bin/env python3
"""GEOM-BB-31 exact audit: binocular baseline generates the compensator plane."""
import sympy as sp

I2, I3, I4, I6 = sp.eye(2), sp.eye(3), sp.eye(4), sp.eye(6)
Z3 = sp.zeros(3)
M = sp.Matrix([[-1, -4, 8], [-4, -7, -4], [8, -4, -1]]) / 9
E = Z3.row_join(M).col_join((-M).row_join(Z3))
u = sp.Matrix([1, 0, 0])
c1 = sp.Matrix([1, 0, 0, 0, 0, 0])
c2 = E * c1
C = c1.row_join(c2)
P = C * C.T
A = sp.Matrix([[0, 1], [-1, 0]])
B = C.T * E * C
G = sp.kronecker_product(A, B)
v = sp.Matrix([1, 0, 0, 1])


def audit():
    assert M.T == M and M * M == I3 and M.det() == 1
    assert E.T == -E and E * E == -I6 and E.det() == 1
    assert (c1.T * c1)[0] == 1
    assert (c2.T * c2)[0] == 1
    assert (c1.T * c2)[0] == 0
    assert E * c1 == c2
    assert E * c2 == -c1
    assert C.T * C == I2
    assert B == A and B * B == -I2
    assert P.T == P and P * P == P and P.rank() == 2
    assert E * P * E.T == P
    assert G * G == I4
    assert G * v == v
    assert v != sp.zeros(4, 1)
    assert (I4 + G).rank() == 2
    assert (I4 - G).rank() == 2

    # For any block-diagonal so(3)+so(3) connection generator,
    # the projected so(2) coefficient on this split-channel plane vanishes.
    # This does not imply the plane is parallel: W can map c1/c2 into C-perp.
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
            induced = C.T * W * C
            assert induced == sp.zeros(2)
            normal = (I6 - P) * W * C
            if normal != sp.zeros(6, 2):
                normal_coupling_witness = True
            projected_checks += 1
    assert normal_coupling_witness

    return {
        "status": "PASS",
        "M_symmetric_involution_det": True,
        "E_skew_orthogonal_square_minus_I_det_plus": True,
        "baseline_u": [1, 0, 0],
        "c1": list(c1),
        "c2": list(c2),
        "orthonormal_compensator_frame": True,
        "E_action_on_C": "B=A=[[0,1],[-1,0]], B^2=-I2",
        "projector_rank": 2,
        "projector_exchange_invariant": True,
        "tensor_action_square": "I4",
        "fixed_tensor_nonzero": True,
        "plus_minus_eigenspace_dimensions": [2, 2],
        "block_connection_projected_generator_checks": projected_checks,
        "projected_connection_coefficients_zero_in_adapted_frame": True,
        "normal_second_fundamental_form_nonzero_witness": normal_coupling_witness,
        "exact_arithmetic": "SymPy Rational",
    }


if __name__ == "__main__":
    print(audit())
