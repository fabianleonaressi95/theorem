#!/usr/bin/env python3
"""Exact algebraic audit for the Double-Zernike/Fano covariance interface.

This is a structural audit only. It does not model measured ocular aberrations,
derive a physical optical transport, or claim that all local S4 rotations preserve
a finite Zernike truncation.
"""
from __future__ import annotations

import sympy as sp


def angular_block(m: int, angle):
    """Real (cos mθ, sin mθ) block for an axis-preserving disk rotation."""
    c, s = sp.cos(m * angle), sp.sin(m * angle)
    return sp.Matrix([[c, s], [-s, c]])


def assert_zero_matrix(matrix):
    assert all(sp.trigsimp(x) == 0 for x in matrix)


def audit_angular_representation():
    a, b = sp.symbols("a b", real=True)
    for m in range(0, 7):
        Da, Db = angular_block(m, a), angular_block(m, b)
        assert_zero_matrix(Da.T * Da - sp.eye(2))
        assert_zero_matrix(Da * Db - angular_block(m, a + b))
    return {"modes_checked": list(range(7)), "composition": "EXACT"}


def audit_double_index_representation():
    a, b, c, d = sp.symbols("a b c d", real=True)
    # Pupil and field angular actions act on separate tensor factors.
    for mp, mf in ((1, 1), (1, 2), (2, 1), (2, 2), (3, 2)):
        U1 = sp.kronecker_product(angular_block(mp, a), angular_block(mf, b))
        U2 = sp.kronecker_product(angular_block(mp, c), angular_block(mf, d))
        expected = sp.kronecker_product(
            angular_block(mp, a + c), angular_block(mf, b + d)
        )
        assert_zero_matrix(U1 * U2 - expected)
        assert_zero_matrix(U1.T * U1 - sp.eye(4))
    return {"pupil_field_pairs_checked": 5, "tensor_product_law": "EXACT"}


def audit_transport_and_gram_covariance():
    # Exact orthogonal modal-frame changes. These are algebraic test matrices,
    # not asserted to be calibrated representations of all Fano S4 frames.
    UL = sp.Matrix([[0, -1], [1, 0]])
    UR = sp.Matrix([[0, 1], [-1, 0]])
    assert UL.T * UL == sp.eye(2)
    assert UR.T * UR == sp.eye(2)

    T = sp.Matrix([[2, 1], [-1, 3]])
    aL = sp.Matrix([3, -2])
    aR = sp.Matrix([1, 4])
    e = aL - T * aR

    Tp = UL * T * UR.T
    aLp = UL * aL
    aRp = UR * aR
    ep = aLp - Tp * aRp
    assert ep == UL * e

    # 64-state residual matrix, with exact integer entries.
    E = sp.Matrix([[((q + 1) * (j + 2) + q * j) % 7 - 3
                    for j in range(2)] for q in range(64)])
    P = sp.zeros(64)
    for q in range(64):
        P[(q + 1) % 64, q] = 1

    K = E * E.T
    Ep = P * E * UL.T
    Kp = Ep * Ep.T
    assert Kp == P * K * P.T
    # PSD certificate: K = E E^T, so x^T K x = ||E^T x||² >= 0.
    assert K == K.T
    assert K.rank() <= 2

    # General positive coefficient metric G and its isometry condition.
    G = sp.diag(2, 3)
    assert UL.T * G * UL != G  # non-isometric for this metric: do not claim covariance.
    # With the invariant Euclidean metric, the same action is an isometry.
    assert UL.T * sp.eye(2) * UL == sp.eye(2)
    return {
        "transport_covariance": "EXACT",
        "state_kernel_covariance": "EXACT",
        "kernel_shape": [64, 64],
        "kernel_rank_upper_bound": 2,
        "metric_warning": "non-Euclidean coefficient metrics require their own isometry audit",
    }


def main():
    report = {
        "angular": audit_angular_representation(),
        "double_index": audit_double_index_representation(),
        "transport_gram": audit_transport_and_gram_covariance(),
        "scope": "STRUCTURAL_ONLY_NO_OCULAR_DATA_NO_FULL_S4_OPTICAL_CERTIFICATE",
    }
    print("DOUBLE_ZERNIKE_EQUIVARIANCE_AUDIT=PASS")
    for key, value in report.items():
        print(f"{key}={value}")


if __name__ == "__main__":
    main()
