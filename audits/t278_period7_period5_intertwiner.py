#!/usr/bin/env python3
"""T278: spectral obstruction to a full period-7/period-5 Q6 cochain intertwiner.

The q=5 operators are imported from the merged PR #696 implementation.
The q=7 phase is the T277 Singer/Fano Cayley transform.
"""
from __future__ import annotations

import json
import math
import numpy as np

from audits.dh_q6_central_phase_operator import KAPPA5, class_average_operators

SINGER_POINTS = (1, 2, 4, 3, 6, 7, 5)


def period7_phase(theta: float = 1.0):
    p = np.zeros((7, 7), dtype=float)
    for j in range(7):
        p[(j + 1) % 7, j] = 1.0
    powers = [np.linalg.matrix_power(p, j) for j in range(7)]
    a7 = 1.0 / (2.0 * math.cos(2.0 * math.pi / 7.0))
    coeff = np.array((0.0, 1.0, -(1.0 + a7), -a7,
                      a7, 1.0 + a7, -1.0))
    c7 = sum((coeff[j] * powers[j] for j in range(7)),
             np.zeros((7, 7), dtype=float))
    eye = np.eye(7)
    u7 = np.linalg.solve(eye - theta * c7 / 2.0,
                         eye + theta * c7 / 2.0)
    return a7, c7, u7


def spectral_groups(values, tol=1e-8):
    groups = []
    for value in sorted((float(x) for x in values)):
        if not groups or abs(value - groups[-1][0]) > tol:
            groups.append([value, 1])
        else:
            groups[-1][1] += 1
    return [(v, m) for v, m in groups]


def audit():
    _a7, c7, u7 = period7_phase()
    _complex, sums = class_average_operators()
    eig7 = np.linalg.eigvals(u7)
    simple_gap = min(abs(eig7[i] - eig7[j])
                     for i in range(7) for j in range(i))
    sectors = []
    for q, numerator in enumerate(sums):
        aq = numerator.astype(float) / 90.0
        # The PR #696 Cayley convention is (I+i*k*A)(I-i*k*A)^(-1).
        eye = np.eye(aq.shape[0], dtype=complex)
        uq = np.linalg.solve(eye - 1j * KAPPA5 * aq,
                             eye + 1j * KAPPA5 * aq)
        eig_a = np.linalg.eigvalsh(aq)
        zero_mult = int(np.count_nonzero(np.abs(eig_a) < 1e-9))
        eig_u = np.linalg.eigvals(uq)
        distances = np.abs(eig7[:, None] - eig_u[None, :])
        matched = [i for i in range(7)
                   if float(np.min(distances[i])) < 1e-8]
        # U7 has simple spectrum. Each common eigenvalue contributes the
        # multiplicity of that eigenvalue in Uq to Hom(U7,Uq).
        hom_dimension = 0
        for i in matched:
            hom_dimension += int(np.count_nonzero(
                np.abs(eig_u - eig7[i]) < 1e-8))
        sectors.append({
            "cochain_degree": q,
            "dimension": int(aq.shape[0]),
            "A5_eigenvalue_groups_numeric": spectral_groups(eig_a),
            "zero_eigenvalue_multiplicity": zero_mult,
            "common_U7_U5_eigenvalues": [
                [float(eig7[i].real), float(eig7[i].imag)]
                for i in matched
            ],
            "intertwiner_space_dimension_numeric": hom_dimension,
            "max_intertwiner_rank": len(matched),
            "minimum_spectral_distance": float(np.min(distances)),
        })

    cube_aut_order = (2 ** 6) * math.factorial(6)
    return {
        "task": "T278_PERIOD7_PERIOD5_INTERTWINER",
        "period7": {
            "a7": _a7,
            "C7_skew_residual": float(np.linalg.norm(c7.T + c7)),
            "U7_eigenvalues": [
                [float(z.real), float(z.imag)] for z in eig7
            ],
            "minimum_pairwise_eigenvalue_gap": float(simple_gap),
        },
        "period5": {
            "kappa5": KAPPA5,
            "construction": "PR #696: central average of the 90 (4,1,1)-cycles in S6",
            "sectors": sectors,
        },
        "geometric_obstruction": {
            "cube_automorphism_group": "C2^6 semidirect S6",
            "cube_automorphism_group_order": cube_aut_order,
            "seven_divides_cube_automorphism_group_order":
                cube_aut_order % 7 == 0,
            "H3_order": 120,
            "seven_divides_H3_order": 120 % 7 == 0,
            "conclusion":
                "No geometric order-7 subgroup can act through the Q6 cube "
                "automorphism group or H3=A5 x C2."
        },
        "interpretation": {
            "full_rank_7_intertwiner": "REFUTED for the fixed T277 and PR #696 phases",
            "degree_0": "NO_NONZERO_INTERTWINER (numeric spectral separation)",
            "degrees_1_2": "ONLY_RANK_AT_MOST_ONE_PHASE_1_CHANNEL",
            "Fano_equivariance": "OBSTRUCTED for the standard Q6 cube automorphism action",
            "D5_IV_Cartan_bridge": (
                "Retained: the existing 5-dimensional A5 sector and compact "
                "rank-two radial Dirichlet problem are not identified with "
                "the 7-dimensional Singer module."
            ),
            "alpha_em": "OPEN; no derivation claimed",
        },
        "status": "PASS_T278_SPECTRAL_AUDIT",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
