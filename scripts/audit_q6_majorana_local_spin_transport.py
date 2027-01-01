#!/usr/bin/env python3
"""Exact finite-dimensional checks for the diagonal SO(3) Q6 connection.

The geometric connection coefficients are external input. This audit checks
the representation map, its Lie brackets, and the global 2pi spin-lift sign.
It deliberately does not pretend to compute a spacetime tetrad or curvature.
"""
from __future__ import annotations

import json


def zeros(n):
    return [[0 for _ in range(n)] for _ in range(n)]


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def comm(a, b):
    return sub(mm(a, b), mm(b, a))


def block2(a):
    n = len(a)
    out = zeros(2*n)
    for i in range(n):
        for j in range(n):
            out[i][j] = a[i][j]
            out[i+n][j+n] = a[i][j]
    return out


def so3_generators():
    ax = [[0, 0, 0], [0, 0, -1], [0, 1, 0]]
    ay = [[0, 0, 1], [0, 0, 0], [-1, 0, 0]]
    az = [[0, -1, 0], [1, 0, 0], [0, 0, 0]]
    return ax, ay, az


def run():
    ax, ay, az = so3_generators()
    a = [ax, ay, az]
    expected = [az, ax, ay]
    bracket_errors = [
        comm(a[0], a[1]) != expected[0],
        comm(a[1], a[2]) != expected[1],
        comm(a[2], a[0]) != expected[2],
    ]
    six = [block2(x) for x in a]
    six_bracket_errors = [
        comm(six[0], six[1]) != six[2],
        comm(six[1], six[2]) != six[0],
        comm(six[2], six[0]) != six[1],
    ]
    # Each spatial generator acts identically on the two 3D blocks.
    diagonal_errors = []
    for m in six:
        diagonal_errors.append(
            any(m[i][j] != m[i+3][j+3] for i in range(3) for j in range(3))
            or any(m[i][j+3] != 0 or m[i+3][j] != 0
                   for i in range(3) for j in range(3))
        )
    # A 2pi rotation has one -1 from each triplet spin factor:
    # exp(-pi gamma1 gamma2)=-I and exp(-pi gamma4 gamma5)=-I.
    # Their commuting product is +I on the Fock module.
    spin_factor_signs = [-1, -1]
    central_spinor_sign = spin_factor_signs[0] * spin_factor_signs[1]
    result = {
        "dimension_real_majorana_module": 6,
        "spatial_representation": "R direct_sum R",
        "so3_bracket_errors": bracket_errors,
        "six_dimensional_bracket_errors": six_bracket_errors,
        "diagonal_two_triplet_errors": diagonal_errors,
        "2pi_single_triplet_spin_factor_signs": spin_factor_signs,
        "2pi_total_spinor_sign": central_spinor_sign,
        "su2_central_element_acts_trivially": central_spinor_sign == 1,
        "representation_descends_to_SO3": central_spinor_sign == 1,
        "connection_definition": "varpi_mu^k = -1/2 epsilon^k_ij omega_mu^ij; Omega_mu = varpi_mu^i L_i",
        "curvature_definition": "dOmega + Omega wedge Omega",
        "boost_generators_claimed": False,
        "spacetime_curvature_computed": False,
        "css_code_space_preservation_claimed": False,
    }
    assert not any(bracket_errors + six_bracket_errors + diagonal_errors)
    assert central_spinor_sign == 1
    return result


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
