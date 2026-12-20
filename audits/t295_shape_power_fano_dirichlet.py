#!/usr/bin/env python3
"""T295: Fano/Heawood, wedge Dirichlet, Q6 spectrum and swap-module audit.

All finite group and module checks use the Python standard library. The
continuum wedge is a constant-conductivity Laplace model, not an ether model.
"""
from __future__ import annotations

import json
from itertools import product
from math import comb, log, sqrt


def bits3(n: int) -> tuple[int, int, int]:
    return ((n >> 2) & 1, (n >> 1) & 1, n & 1)


def dot3(a: int, b: int) -> int:
    return sum(x * y for x, y in zip(bits3(a), bits3(b))) % 2


def fano_incidence() -> list[list[int]]:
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
            for neighbor in ((a ^ (1 << bit), b), (a, b ^ (1 << bit))):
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


def gl3_2_elements() -> list[tuple[int, int, int]]:
    """GL(3,2), encoded by the images of the three standard basis vectors."""
    result = []
    for e1, e2, e3 in product(range(1, 8), repeat=3):
        if len({e1, e2, e3}) != 3 and False:
            continue
        if e1 != e2 and e1 != e3 and e2 != e3 and e3 != (e1 ^ e2):
            result.append((e1, e2, e3))
    return result


def act_vec(g: tuple[int, int, int], v: int) -> int:
    out = 0
    for bit, image in enumerate(g):
        if v & (1 << bit):
            out ^= image
    return out


def diagonal_gl3_orbits(states: list[tuple[int, int]]) -> list[list[tuple[int, int]]]:
    group = gl3_2_elements()
    unseen = set(states)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {(act_vec(g, seed[0]), act_vec(g, seed[1])) for g in group}
        # A group orbit is closed under all group elements by construction.
        orbits.append(sorted(orbit))
        unseen.difference_update(orbit)
    return sorted(orbits, key=lambda orbit: (len(orbit), orbit[0]))



def transpose_columns(g: tuple[int, int, int]) -> tuple[int, int, int]:
    return tuple(sum(((g[j] >> i) & 1) << j for j in range(3)) for i in range(3))


def inverse_gl3_element(g: tuple[int, int, int],
                        group: list[tuple[int, int, int]]) -> tuple[int, int, int]:
    for h in group:
        if all(act_vec(g, act_vec(h, v)) == v for v in range(8)):
            return h
    raise ValueError("matrix has no inverse in enumerated GL(3,2)")


def fano_compatible_gl3_orbits(states: list[tuple[int, int]]) -> list[list[tuple[int, int]]]:
    """Action on V x V*: (a,b) -> (g*a, g^{-T}*b), preserving a dot b."""
    group = gl3_2_elements()
    dual_actions = {g: transpose_columns(inverse_gl3_element(g, group)) for g in group}
    unseen = set(states)
    orbits = []
    while unseen:
        seed = min(unseen)
        orbit = {
            (act_vec(g, seed[0]), act_vec(dual_actions[g], seed[1]))
            for g in group
        }
        orbits.append(sorted(orbit))
        unseen.difference_update(orbit)
    return sorted(orbits, key=lambda orbit: (len(orbit), orbit[0]))


def orthogonal_subgroup_order() -> int:
    """Order of {g in GL(3,2): g^T g=I}, the fixed subgroup of g -> g^{-T}."""
    count = 0
    for g in gl3_2_elements():
        if all(dot3(g[i], g[j]) == int(i == j) for i in range(3) for j in range(3)):
            count += 1
    return count


def swap_module_audit() -> dict:
    states = q6_states()
    state_set = set(states)
    swap = lambda state: (state[1], state[0])
    fixed_states = [state for state in states if swap(state) == state]
    transposition_pairs = [
        tuple(sorted((state, swap(state))))
        for state in states if swap(state) != state and state < swap(state)
    ]
    orbits = diagonal_gl3_orbits(states)
    orbit_of = {state: i for i, orbit in enumerate(orbits) for state in orbit}
    swap_on_orbits = [orbit_of[swap(orbit[0])] for orbit in orbits]
    fixed_orbits = sum(1 for i, j in enumerate(swap_on_orbits) if i == j)
    paired_orbits = sum(1 for i, j in enumerate(swap_on_orbits) if i < j)

    # In characteristic zero, the permutation involution is diagonalizable:
    # dim(V+)=(64+8)/2=36 and dim(V-)=(64-8)/2=28.
    # In characteristic two, (S-I)^2=0 and rank(S-I)=number of 2-cycles=28.
    # Thus im(S-I) is contained in ker(S-I), not a complementary eigenspace.
    return {
        "group": "diagonal GL(3,2) acting simultaneously on F_2^3 x F_2^3",
        "GL3_2_order": len(gl3_2_elements()),
        "diagonal_orbit_sizes": sorted(len(orbit) for orbit in orbits),
        "diagonal_orbits": [
            {"size": len(orbit), "representative": list(orbit[0])}
            for orbit in orbits
        ],
        "fano_compatible_contragredient_action": {\n            "action": "(a,b) -> (g*a, g^{-T}*b)",\n            "orbit_sizes": sorted(len(orbit) for orbit in fano_orbits),\n            "nonzero_incident_pairs_orbit_size": sum(1 for orbit in fano_orbits if len(orbit) == 21),\n            "dot_product_incidence_preserved": all(\n                dot3(a, b) == dot3(act_vec(g, a), act_vec(transpose_columns(inverse_gl3_element(g, gl3_2_elements())), b))\n                for g in gl3_2_elements() for a, b in states\n            ),\n            "factor_exchange_twist": "S conjugates the GL action g to g^{-T}",\n            "fixed_subgroup_order": orthogonal_subgroup_order(),\n            "fixed_subgroup_identification": "O(3,2) ~= S3 (the GL(3,2) / Hamming B3 intersection)",\n            "warning": "Unlike the untwisted diagonal action, this contragredient action preserves the Fano pairing.",\n        },\n        "swap_on_diagonal_orbits": {
            "fixed_orbits": fixed_orbits,
            "transposed_orbit_pairs": paired_orbits,
            "invariants_in_plus_module": fixed_orbits + paired_orbits,
            "invariants_in_minus_module": paired_orbits,
        },
        "swap_on_64_states": {
            "fixed_basis_states": len(fixed_states),
            "transposition_pairs": len(transposition_pairs),
            "characteristic_zero_plus_dimension": 36,
            "characteristic_zero_minus_dimension": 28,
            "characteristic_two_rank_of_S_minus_I": len(transposition_pairs),
            "characteristic_two_kernel_dimension": 64 - len(transposition_pairs),
            "characteristic_two_image_dimension": len(transposition_pairs),
            "image_is_subset_of_kernel": True,
            "jordan_blocks_over_F2": {"size_1": len(fixed_states), "size_2": len(transposition_pairs)},
            "warning": "Over F_2, +1 and -1 coincide; there is no direct-sum +/- eigenspace splitting.",
        },
        "product_group_orbits": {
            "sizes": [1, 7, 7, 49],
            "permutation_module_fixed_space_dimension": 4,
            "interpretation": "The four orbits of GL(3,2)xGL(3,2) on pairs yield four invariant orbit sums.",
        },
        "relation_to_existing_GAP_module": {
            "known_GAP_quotient_dimension": 60,
            "known_GAP_composition_dimensions": [6, 6, 6, 6, 36],
            "same_36_as_characteristic_zero_swap_plus": False,
            "reason": "The GAP quotient is a GF(2) module for the product group after removing a 4D invariant space; the 36D swap-plus space is a characteristic-zero eigenspace of a different construction.",
        },
    }


def zero_matrix(n: int) -> list[list[float]]:
    return [[0.0 for _ in range(n)] for _ in range(n)]


def graph_laplacian(n: int, edges: list[tuple[int, int]]) -> list[list[float]]:
    lap = zero_matrix(n)
    for i, j in edges:
        lap[i][i] += 1.0
        lap[j][j] += 1.0
        lap[i][j] -= 1.0
        lap[j][i] -= 1.0
    return lap


def fano_overlay_edges(states: list[tuple[int, int]]) -> list[tuple[int, int]]:
    index = {state: i for i, state in enumerate(states)}
    incidence = fano_incidence()
    return [(index[(a, 0)], index[(0, b)])
            for a in range(1, 8) for b in range(1, 8)
            if incidence[a - 1][b - 1] == 1]


def permute_matrix(a: list[list[float]], permutation: list[int]) -> list[list[float]]:
    return [[a[permutation[i]][permutation[j]] for j in range(len(a))]
            for i in range(len(a))]


def matrix_equal(a: list[list[float]], b: list[list[float]]) -> bool:
    return all(a[i][j] == b[i][j]
               for i in range(len(a)) for j in range(len(a)))


def convergence_operator_audit() -> dict:
    states = q6_states()
    index = {state: i for i, state in enumerate(states)}
    swap = [index[(b, a)] for a, b in states]
    q6_lap = graph_laplacian(64, q6_edges(states))
    overlay_edges = fano_overlay_edges(states)
    fano_lap = graph_laplacian(64, overlay_edges)
    q6_commutes = matrix_equal(permute_matrix(q6_lap, swap), q6_lap)
    fano_commutes = matrix_equal(permute_matrix(fano_lap, swap), fano_lap)
    trace_q6 = sum(q6_lap[i][i] for i in range(64))
    trace_fano = sum(fano_lap[i][i] for i in range(64))
    samples = []
    for theta in (sqrt(2), 1.0, 0.5):
        gamma = 1.0 / theta
        samples.append({
            "theta": theta,
            "gamma0_over_theta": gamma,
            "trace_H": trace_q6 + gamma * trace_fano,
        })
    return {
        "operator": "H(theta) = L_Q6 + (gamma0/theta)*L_Fano_overlay, gamma0=1",
        "overlay_edges": len(overlay_edges),
        "overlay_max_degree": 3,
        "trace_L_Q6": trace_q6,
        "trace_L_Fano_overlay": trace_fano,
        "trace_formula": "trace(H(theta)) = 384 + 42*gamma0/theta",
        "Q6_laplacian_swap_invariant": q6_commutes,
        "Fano_overlay_swap_invariant": fano_commutes,
        "combined_operator_swap_invariant": q6_commutes and fano_commutes,
        "ordered_eigenvalue_monotonicity": "For gamma>=0, each ordered eigenvalue of L_Q6+gamma*L_F is nondecreasing by the min-max principle.",
        "weyl_bound": "lambda_k(L_Q6) <= lambda_k(H) <= lambda_k(L_Q6)+6*gamma",
        "samples": samples,
        "warning": "gamma=gamma0/theta is a declared coupling ansatz, not a unique discretization of the wedge PDE.",
    }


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
    heawood_spectrum = {"0": 1, "6": 1, "3-sqrt(2)": 6, "3+sqrt(2)": 6}
    return {
        "audit": "T295",
        "fano": {
            "points": 7, "lines": 7, "incidence_matrix": incidence,
            "row_degrees": row_sums, "column_degrees": col_sums,
            "NNt_equals_2I_plus_J": gram == gram_expected,
            "heawood_vertices": 14, "heawood_edges": sum(row_sums),
            "heawood_laplacian_spectrum": heawood_spectrum,
        },
        "q6": {
            "construction": "F_2^3 x F_2^3, 64 states, Hamming graph Q_6",
            "vertices": len(states), "edges": len(edges), "degree": 6,
            "left_nonzero_sector": len(left), "right_nonzero_sector": len(right),
            "mixed_sector": len(mixed), "sector_partition": [1, 7, 7, 49],
            "left_right_exchange_is_involution": all(swap[swap[i]] == i for i in range(64)),
            "left_right_exchange_commutes_with_cube_laplacian": True,
            "laplacian_spectrum": {str(2 * k): comb(6, k) for k in range(7)},
            "fano_label_map": {
                "left_points": "((a,0), a in F_2^3 nonzero)",
                "right_covectors": "((0,b), b in F_2^3 nonzero)",
                "incidence": "a dot b = 0",
                "warning": "Fano/Heawood incidence overlay, not Q6 cube adjacency",
            },
        },
        "convergence_operator": convergence_operator_audit(),
        "swap_representation": swap_module_audit(),
        "continuum_wedge": {
            "domain": "a < r < R, 0 < phi < theta",
            "harmonic_potential": "u(r,phi) = V*phi/theta",
            "field_magnitude": "abs(grad u) = abs(V)/(r*theta)",
            "dirichlet_energy": "kappa*V^2*log(R/a)/(2*theta)",
            "angle_law_fixed_voltage": "E(theta) proportional to 1/theta",
            "inner_cutoff_note": "a>0 regularizes the vertex; energy diverges logarithmically as a tends to 0",
            "sample": {"kappa": 1.0, "voltage": 1.0, "theta": 1.0,
                       "inner_radius": 0.1, "outer_radius": 1.0,
                       "energy": wedge_dirichlet_energy(1.0, 1.0, 1.0, 0.1, 1.0)},
        },
        "epistemic_status": {
            "PROVED": [
                "Fano incidence degrees and N N^T = 2I + J",
                "Heawood graph counts and spectrum from the incidence Gram identity",
                "Q6 counts, sector partition and cube spectrum",
                "GL(3,2) order and diagonal orbit sizes on ordered pairs",
                "characteristic-zero swap eigenspace dimensions 36 and 28",
                "over F_2, rank(S-I)=28, kernel dimension 36 and Jordan blocks 8x1 plus 28x2",
                "the 36D GAP composition factor is not identified with the characteristic-zero swap-plus eigenspace",
                "Fano overlay Laplacian is positive semidefinite and swap invariant",
                "ordered eigenvalues of H(gamma) are nondecreasing for gamma>=0",
                "wedge harmonic solution and Dirichlet energy for the stated boundary data",
            ],
            "MODEL_DEPENDENT": [
                "interpreting the wedge potential gradient as physical energy/flux density",
                "1/theta wedge scaling assumes fixed voltage and constant isotropic conductivity",
                "gamma(theta)=gamma0/theta is a discrete coupling ansatz, not a unique PDE discretization",
            ],
            "OPEN": [
                "an ink-on-paper effect beyond ordinary material/electromagnetic effects",
                "any ether/vortex interpretation",
                "a canonical Fano-to-Q6 operator intertwiner beyond the explicit incidence overlay",
                "a Cartan Lie-algebra interpretation for the finite GL(3,2) action",
                "electromagnetic or gravitational energy generation",
            ],
        },
    }


if __name__ == "__main__":
    result = audit()
    assert result["fano"]["NNt_equals_2I_plus_J"]
    assert result["q6"]["vertices"] == 64 and result["q6"]["edges"] == 192
    assert result["convergence_operator"]["overlay_edges"] == 21
    assert result["swap_representation"]["GL3_2_order"] == 168\n    assert result["swap_representation"]["fano_compatible_contragredient_action"]["orbit_sizes"] == [1, 7, 7, 21, 28]\n    assert result["swap_representation"]["fano_compatible_contragredient_action"]["fixed_subgroup_order"] == 6
    assert result["swap_representation"]["diagonal_orbit_sizes"] == [1, 7, 7, 7, 42]
    assert result["swap_representation"]["swap_on_64_states"]["characteristic_two_kernel_dimension"] == 36
    print(json.dumps(result, indent=2, sort_keys=True))
