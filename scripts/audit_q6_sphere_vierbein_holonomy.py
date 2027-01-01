#!/usr/bin/env python3
"""Numerical 8x8 Clifford audit of the spherical Q6 latitude holonomy.

The Cartan connection and holonomy formula are derived analytically in
research/Q6_SPHERE_VIERBEIN_HOLONOMY.md. This script checks the finite
Clifford/Fock representation and representative loop values without
claiming to derive a spacetime metric from dynamics.
"""
from __future__ import annotations

import json
import math


def zeros(n):
    return [[0j for _ in range(n)] for _ in range(n)]


def eye(n):
    out = zeros(n)
    for i in range(n):
        out[i][i] = 1+0j
    return out


def mm(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def kron(a, b):
    out = zeros(len(a)*len(b))
    for i in range(len(a)):
        for j in range(len(a[0])):
            for k in range(len(b)):
                for ell in range(len(b[0])):
                    out[i*len(b)+k][j*len(b[0])+ell] = a[i][j]*b[k][ell]
    return out


def add(a, b):
    return [[a[i][j]+b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def scale(s, a):
    return [[s*a[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def dagger(a):
    return [[a[j][i].conjugate() for j in range(len(a))]
            for i in range(len(a[0]))]


def max_error(a, b):
    return max(abs(a[i][j]-b[i][j])
               for i in range(len(a)) for j in range(len(a[0])))


def pauli():
    I = [[1+0j, 0j], [0j, 1+0j]]
    X = [[0j, 1+0j], [1+0j, 0j]]
    Y = [[0j, -1j], [1j, 0j]]
    Z = [[1+0j, 0j], [0j, -1+0j]]
    return I, X, Y, Z


def clifford6():
    I, X, Y, Z = pauli()
    return [
        kron(kron(X, I), I),
        kron(kron(Y, I), I),
        kron(kron(Z, X), I),
        kron(kron(Z, Y), I),
        kron(kron(Z, Z), X),
        kron(kron(Z, Z), Y),
    ]


def spin_rotation(alpha, b12, b45, identity):
    # exp(alpha Lz), with Lz = -(b12+b45)/2 and b12^2=b45^2=-I.
    c = math.cos(alpha/2)
    s = -math.sin(alpha/2)
    f12 = add(scale(c, identity), scale(s, b12))
    f45 = add(scale(c, identity), scale(s, b45))
    return mm(f12, f45)


def run():
    gamma = clifford6()
    I8 = eye(8)
    clifford_errors = []
    for i in range(6):
        for j in range(6):
            lhs = add(mm(gamma[i], gamma[j]), mm(gamma[j], gamma[i]))
            rhs = scale(2 if i == j else 0, I8)
            clifford_errors.append(max_error(lhs, rhs))

    b12 = mm(gamma[0], gamma[1])
    b45 = mm(gamma[3], gamma[4])
    commute_error = max_error(mm(b12, b45), mm(b45, b12))
    square12_error = max_error(mm(b12, b12), scale(-1, I8))
    square45_error = max_error(mm(b45, b45), scale(-1, I8))

    # U(theta) = exp[-2 pi cos(theta) Lz].
    def latitude(theta):
        alpha = -2*math.pi*math.cos(theta)
        return spin_rotation(alpha, b12, b45, I8)

    U_equator = latitude(math.pi/2)
    U_north_limit = latitude(0.0)
    U_sample = latitude(math.pi/3)
    U_cap_sample = spin_rotation(math.pi, b12, b45, I8)

    unitary_error = max_error(mm(dagger(U_sample), U_sample), I8)
    sample_nontrivial = max_error(U_sample, I8)
    cap_equivalence_error = max_error(U_sample, U_cap_sample)

    result = {
        "clifford_anticommutator_max_error": max(clifford_errors),
        "bivector_commutator_error": commute_error,
        "bivector_12_square_plus_identity_error": square12_error,
        "bivector_45_square_plus_identity_error": square45_error,
        "equatorial_holonomy_identity_error": max_error(U_equator, I8),
        "north_limit_holonomy_identity_error": max_error(U_north_limit, I8),
        "sample_theta_pi_over_3_unitarity_error": unitary_error,
        "sample_theta_pi_over_3_nontrivial_distance": sample_nontrivial,
        "sample_vs_cap_flux_holonomy_error": cap_equivalence_error,
        "latitude_connection": "Omega_Q6 = cos(theta) L_z dphi",
        "latitude_holonomy": "exp(-2*pi*cos(theta0)*L_z)",
        "cap_flux_equivalent": "exp(2*pi*(1-cos(theta0))*L_z)",
        "geometry_analytic_in_dossier": True,
    }
    tol = 1e-10
    assert result["clifford_anticommutator_max_error"] < tol
    assert commute_error < tol and square12_error < tol and square45_error < tol
    assert result["equatorial_holonomy_identity_error"] < tol
    assert result["north_limit_holonomy_identity_error"] < tol
    assert unitary_error < tol
    assert sample_nontrivial > 1e-6
    assert cap_equivalence_error < tol
    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
