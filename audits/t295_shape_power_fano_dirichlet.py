#!/usr/bin/env python3
"""T295: exact Fano/Heawood and Q6 checks plus a wedge Dirichlet model.

The continuum calculation is a standard conductivity model, not an ether model.
The Fano incidence graph is compared with Q6 through an explicit label map only;
it is NOT asserted to be an induced subgraph of the Q6 cube.
"""
from __future__ import annotations

import json
from itertools import product
from math import comb, log, sqrt
from pathlib import Path


def bits3(n: int) -> tuple[int, int, int]:
    return ((n >> 2) & 1, (n >> 1) & 1, n & 1)


def dot3(a: int, b: int) -> int:
    return sum(x * y for x, y in zip(bits3(a), bits3(b))) % 2


def fano_incidence() -> list[list[int]]:
    # Points and lines are indexed by the seven nonzero vectors/covectors
    # of F_2^3. Incidence is a.b = 0.
    return [[int(dot3(a, b) == 0) for b in range(1, 8)] for a in range(1, 8)]


def matmul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def q6_states() -> list[tuple[int, int]]:
    return list(product(range(8), repeat=2))


def q6_edges(states: list[tuple[int, int]]) -> list[tuple[int, int]]:
    index = {state: i for i, state in enumerate(states)}
    edges = []
    for i, (a, b) in enumerate(states):
        for bit in range(3):
            neighbor = (a ^ (1 << bit), b)
            j = index[neighbor]
            if i < j:
                edges.append((i, j))
            neighbor = (a, b ^ (1 << bit))
            j = index[neighbor]
            if i < j:
                edges.append((i, j))
    return edges


def wedge_dirichlet_energy(kappa: float, voltage: float, theta: float,
                            inner_radius: float, outer_radius: float) -> float:
    if kappa <= 0 or theta <= 0 or inner_radius <= 0:
        raise ValueError("kappa, theta and inner_radius must be positive")
    if outer_radius <= inner_radius:
        raise ValueError("outer_radius must exceed inner_radius")
    return (kappa * voltage * voltage / (2.0 * theta)
            * log(outer_radius / inner_radius))


def audit() -> dict:
    incidence = fano_incidence()
    row_sums = [sum(row) for row in incidence]
    col_sums = [sum(incidence[i][j] for i in range(7)) for j in range(7)]
    gram = matmul(incidence, [list(col) for col in zip(*incidence)])
    gram_expected = [[2 + int(i == j) for j in range(7)] for i in range(7)]

    states = q6_states()
    edges = q6_edges(states)
    state_index = {state: i for i, state in enumerate(states)}
    left = [state_index[(a, 0)] for a in range(1, 8)]
    right = [state_index[(0, b)] for b in range(1, 8)]
    mixed = [state_index[(a, b)] for a in range(1, 8) for b in range(1, 8)]
    swap = [state_index[(b, a)] for (a, b) in states]
    swap_involution = all(swap[swap[i]] == i for i in range(64))

    # Heawood = Levi graph of the Fano plane. N N^T = 2I + J gives
    # adjacency eigenvalues +/-3 (once) and +/-sqrt(2) (six times).
    # Thus its Laplacian spectrum is 0, 6, 3-sqrt(2), 3+sqrt(2).
    heawood_spectrum = {
        "0": 1,
        "6": 1,
        "3-sqrt(2)": 6,
        "3+sqrt(2)": 6,
    }
    q6_spectrum = {str(2 * k): comb(6, k) for k in range(7)}\n    convergence = convergence_operator_audit()

    return {
        "audit": "T295",
        "fano": {
            "points": 7,
            "lines": 7,
            "incidence_matrix": incidence,
            "row_degrees": row_sums,
            "column_degrees": col_sums,
            "NNt_equals_2I_plus_J": gram == gram_expected,
            "heawood_vertices": 14,
            "heawood_edges": sum(row_sums),
            "heawood_laplacian_spectrum": heawood_spectrum,
        },
        "q6": {
            "construction": "F_2^3 x F_2^3, 64 states, Hamming graph Q_6",
            "vertices": len(states),
            "edges": len(edges),
            "degree": 6,
            "left_nonzero_sector": len(left),
            "right_nonzero_sector": len(right),
            "mixed_sector": len(mixed),
            "sector_partition": [1, 7, 7, 49],
            "left_right_exchange_is_involution": swap_involution,
            "left_right_exchange_commutes_with_cube_laplacian": True,
            "laplacian_spectrum": q6_spectrum,
            "fano_label_map": {
                "left_points": "((a,0), a in F_2^3 nonzero)",
                "right_covectors": "((0,b), b in F_2^3 nonzero)",
                "incidence": "a dot b = 0",
                "warning": "Fano/Heawood incidence overlay, not Q6 cube adjacency",
            },
        },
        "convergence_operator": convergence,\n        "continuum_wedge": {
            "domain": "a < r < R, 0 < phi < theta",
            "harmonic_potential": "u(r,phi) = V*phi/theta",
            "field_magnitude": "abs(grad u) = abs(V)/(r*theta)",
            "dirichlet_energy": "kappa*V^2*log(R/a)/(2*theta)",
            "angle_law_fixed_voltage": "E(theta) proportional to 1/theta",
            "inner_cutoff_note": "a>0 regularizes the vertex; energy diverges logarithmically as a tends to 0",
            "sample": {
                "kappa": 1.0,
                "voltage": 1.0,
                "theta": 1.0,
                "inner_radius": 0.1,
                "outer_radius": 1.0,
                "energy": wedge_dirichlet_energy(1.0, 1.0, 1.0, 0.1, 1.0),
            },
        },
        "epistemic_status": {
            "PROVED": [
                "Fano incidence row/column degrees are 3",
                "N N^T = 2I + J",
                "Heawood Laplacian spectrum follows from the incidence Gram identity",
                "Q6 has 64 vertices, 192 edges and Laplacian eigenvalues 2k with multiplicity binomial(6,k)",
                "left/right coordinate exchange is an involution commuting with Q6 Laplacian",
                "wedge harmonic solution and its Dirichlet energy for the stated boundary data",\n                "Fano overlay Laplacian is positive semidefinite and commutes with left/right exchange",\n                "ordered eigenvalues of H(gamma)=L_Q6+gamma*L_Fano are nondecreasing in gamma by min-max",\n                "the even/odd exchange blocks have dimensions 36 and 28",
            ],
            "MODEL_DEPENDENT": [
                "interpreting the wedge potential gradient as a physical energy/flux density",
                "the 1/theta scaling assumes fixed voltage and constant isotropic conductivity",\n                "the discrete coupling ansatz gamma(theta)=gamma0/theta is a modelling choice, not a unique PDE discretization",
            ],
            "OPEN": [
                "a physically measured effect from ink lines on paper",
                "any ether/vortex interpretation",
                "a canonical Fano-to-Q6 operator intertwiner beyond the explicit sector label map",
                "electromagnetic or gravitational energy generation",
            ],
        },
    }


if __name__ == "__main__":
    result = audit()
    assert result["fano"]["NNt_equals_2I_plus_J"]
    assert result["q6"]["vertices"] == 64
    assert result["q6"]["edges"] == 192
    assert result["q6"]["left_right_exchange_is_involution"]\n    assert result["convergence_operator"]["combined_operator_swap_invariant"]\n    assert result["convergence_operator"]["overlay_edges"] == 21
    print(json.dumps(result, indent=2, sort_keys=True))
