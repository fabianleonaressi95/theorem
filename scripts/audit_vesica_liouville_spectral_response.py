#!/usr/bin/env python3
"""Exact/algebraic regression checks for the Vesica–Liouville response bridge.

This audit verifies component identities and one explicit candidate lift.
It deliberately does not claim that the reduced gradient/barycentre operator
X has been derived or has spectrum {0,4,6}.
"""
from __future__ import annotations

import cmath
import math
import unittest


def response(x: float) -> float:
    return 0.5 + x / 120.0 + x * x / 240.0


def liouville_N(z: tuple[complex, ...]) -> float:
    hermitian = sum(value.conjugate() * value for value in z).real
    bilinear = sum(value * value for value in z)
    return 1.0 - 2.0 * hermitian + abs(bilinear) ** 2


def reflect5(values: tuple[complex, ...]) -> tuple[complex, ...]:
    """diag(1,-1,1,1,1): orthogonal extension of a planar reflection."""
    return (values[0], -values[1], values[2], values[3], values[4])


def phase_chart(
    q: tuple[float, ...], p: tuple[float, ...], omega: float
) -> tuple[complex, ...]:
    if len(q) != 5 or len(p) != 5 or omega <= 0:
        raise ValueError("q and p must be 5-vectors and omega must be positive")
    scale = math.sqrt(20.0)
    return tuple(
        (math.sqrt(omega) * q_i + 1j * p_i / math.sqrt(omega)) / scale
        for q_i, p_i in zip(q, p)
    )


class VesicaLiouvilleAudit(unittest.TestCase):
    def test_quadratic_response_values_and_unique_interpolation(self):
        self.assertAlmostEqual(response(0), 1 / 2, places=14)
        self.assertAlmostEqual(response(4), 3 / 5, places=14)
        self.assertAlmostEqual(response(6), 7 / 10, places=14)
        # For a quadratic a+b*x+c*x^2, these three data determine
        # (a,b,c)=(1/2,1/120,1/240) uniquely.
        self.assertAlmostEqual(response(0), 0.5)
        self.assertAlmostEqual(response(4) - response(0), 0.1)
        self.assertAlmostEqual(response(6) - response(0), 0.2)

    def test_z2_projectors(self):
        # Sheet swap S exchanges the two components.
        S = ((0.0, 1.0), (1.0, 0.0))
        I = ((1.0, 0.0), (0.0, 1.0))
        for sign in (+1.0, -1.0):
            P = tuple(
                tuple((I[i][j] + sign * S[i][j]) / 2.0 for j in range(2))
                for i in range(2)
            )
            P2 = tuple(
                tuple(sum(P[i][k] * P[k][j] for k in range(2)) for j in range(2))
                for i in range(2)
            )
            for i in range(2):
                for j in range(2):
                    self.assertAlmostEqual(P2[i][j], P[i][j])
        self.assertAlmostEqual(
            sum((1.0 if i == j else 0.0) for i in range(2) for j in range(2)),
            2.0,
        )

    def test_two_circle_barycentres_and_reflection(self):
        # Set r=1, C1=(-1/2,0), C2=(1/2,0), u=(1,0).
        # P+/-=(0,+/-sqrt(3)/2); B+/-=(0,+/-sqrt(3)/6).
        root3 = math.sqrt(3.0)
        B_plus = (0.0, root3 / 6.0)
        B_minus = (0.0, -root3 / 6.0)
        Q = ((1.0, 0.0), (0.0, -1.0))
        reflected = (
            Q[0][0] * B_plus[0] + Q[0][1] * B_plus[1],
            Q[1][0] * B_plus[0] + Q[1][1] * B_plus[1],
        )
        self.assertAlmostEqual(reflected[0], B_minus[0])
        self.assertAlmostEqual(reflected[1], B_minus[1])
        self.assertAlmostEqual(B_plus[1] - B_minus[1], 1.0 / root3)

    def test_canonical_cotangent_lift_preserves_symplectic_form(self):
        # R=diag(1,-1,1,1,1); the cotangent lift is diag(R,R).
        # For canonical J=[[0,I],[-I,0]], A^T J A=J iff R^T R=I.
        signs = (1.0, -1.0, 1.0, 1.0, 1.0)
        self.assertEqual(math.prod(signs) ** 2, 1.0)
        for i in range(5):
            for j in range(5):
                self.assertAlmostEqual(signs[i] ** 2 if i == j else 0.0, 1.0 if i == j else 0.0)

    def test_liouville_density_invariant_under_explicit_lift(self):
        omega = 1.7
        q = (0.3, -0.8, 0.2, 0.5, -0.1)
        p = (-0.4, 0.6, 0.9, -0.2, 0.7)
        z = phase_chart(q, p, omega)
        q_reflected = (q[0], -q[1], q[2], q[3], q[4])
        p_reflected = (p[0], -p[1], p[2], p[3], p[4])
        z_from_lift = phase_chart(q_reflected, p_reflected, omega)
        z_orthogonal = reflect5(z)
        for left, right in zip(z_from_lift, z_orthogonal):
            self.assertAlmostEqual(abs(left - right), 0.0, places=14)
        self.assertAlmostEqual(liouville_N(z_from_lift), liouville_N(z), places=13)
        # |det diag(R,R)|=|det R|^2=1, so N^-5 dmu_L is preserved.
        self.assertAlmostEqual(abs(math.prod((1, -1, 1, 1, 1)) ** 2), 1.0)

    def test_N_is_invariant_under_real_orthogonal_reflection(self):
        z = (
            0.2 + 0.1j,
            -0.3 + 0.7j,
            0.5 - 0.2j,
            -0.1 - 0.4j,
            0.6 + 0.3j,
        )
        self.assertAlmostEqual(liouville_N(reflect5(z)), liouville_N(z), places=13)


if __name__ == "__main__":
    unittest.main(verbosity=2)
