#!/usr/bin/env python3
"""Exact commutant audit for the Jitterbug mirror involution on Q6.

The state space is F_2^3 x F_2^3.  The two integer Laplacians are the
Hamming-cube Laplacian and the Fano incidence overlay Laplacian.  No
floating-point arithmetic is used.
"""
from __future__ import annotations

from itertools import product


def p3(x: int) -> int:
    """Swap the second and third coordinates of a 3-bit vector."""
    return (x & 1) | ((x & 4) >> 1) | ((x & 2) << 1)


def states() -> list[tuple[int, int]]:
    return list(product(range(8), repeat=2))


def q6_edges(xs: list[tuple[int, int]]) -> set[tuple[int, int]]:
    index = {x: i for i, x in enumerate(xs)}
    edges = set()
    for i, (a, b) in enumerate(xs):
        for bit in range(3):
            for y in ((a ^ (1 << bit), b), (a, b ^ (1 << bit))):
                j = index[y]
                if i < j:
                    edges.add((i, j))
    return edges


def fano_edges(xs: list[tuple[int, int]]) -> set[tuple[int, int]]:
    index = {x: i for i, x in enumerate(xs)}
    return {
        tuple(sorted((index[(a, 0)], index[(0, b)])))
        for a in range(1, 8)
        for b in range(1, 8)
        if ((a & b).bit_count() % 2) == 0
    }


def laplacian(n: int, edges: set[tuple[int, int]]) -> list[list[int]]:
    out = [[0] * n for _ in range(n)]
    for i, j in edges:
        out[i][i] += 1
        out[j][j] += 1
        out[i][j] -= 1
        out[j][i] -= 1
    return out


def permuted_matrix(matrix: list[list[int]], perm: list[int]) -> list[list[int]]:
    return [[matrix[perm[i]][perm[j]] for j in range(len(perm))]
            for i in range(len(perm))]


def fixed_count(perm: list[int]) -> int:
    return sum(i == j for i, j in enumerate(perm))


def audit() -> dict:
    xs = states()
    index = {x: i for i, x in enumerate(xs)}
    n = len(xs)

    swap = [index[(b, a)] for a, b in xs]
    mirror = [index[(p3(b), p3(a))] for a, b in xs]
    product_action = [index[(p3(a), p3(b))] for a, b in xs]

    q_edges = q6_edges(xs)
    f_edges = fano_edges(xs)
    lq = laplacian(n, q_edges)
    lf = laplacian(n, f_edges)

    swap_q = permuted_matrix(lq, swap) == lq
    swap_f = permuted_matrix(lf, swap) == lf
    mirror_q = permuted_matrix(lq, mirror) == lq
    mirror_f = permuted_matrix(lf, mirror) == lf

    # Since S and g commute, the four simultaneous character projectors
    # have dimensions (64 +/- tr(S) +/- tr(g) +/- tr(Sg))/4.
    tr_s = fixed_count(swap)
    tr_g = fixed_count(mirror)
    tr_sg = fixed_count(product_action)
    joint = {
        "plus_plus": (n + tr_s + tr_g + tr_sg) // 4,
        "plus_minus": (n + tr_s - tr_g - tr_sg) // 4,
        "minus_plus": (n - tr_s + tr_g - tr_sg) // 4,
        "minus_minus": (n - tr_s - tr_g + tr_sg) // 4,
    }

    return {
        "audit": "T295-JITTERBUG-MIRROR-SPECTRAL-COMMUTANT",
        "state_space": {"vertices": n, "q6_edges": len(q_edges),
                        "fano_overlay_edges": len(f_edges)},
        "actions": {
            "ordinary_exchange": "S(a,b)=(b,a)",
            "jitterbug_mirror": "g(a,b)=(P(b),P(a)), P swaps coordinates 1 and 2",
            "commute": all(swap[mirror[i]] == mirror[swap[i]] for i in range(n)),
            "g_is_involution": all(mirror[mirror[i]] == i for i in range(n)),
            "g_fixed_states": tr_g,
            "g_plus_dimension": (n + tr_g) // 2,
            "g_minus_dimension": (n - tr_g) // 2,
            "S_fixed_states": tr_s,
            "S_plus_dimension": (n + tr_s) // 2,
            "S_minus_dimension": (n - tr_s) // 2,
            "trace_Sg": tr_sg,
            "joint_eigenspace_dimensions": joint,
            "joint_dimensions_sum_to_64": sum(joint.values()) == n,
        },
        "laplacian_commutators": {
            "S_commutes_with_L_Q6": swap_q,
            "S_commutes_with_L_Fano": swap_f,
            "g_commutes_with_L_Q6": mirror_q,
            "g_commutes_with_L_Fano": mirror_f,
            "g_commutes_with_H_theta_coefficientwise": mirror_q and mirror_f,
            "S_commutes_with_H_theta_coefficientwise": swap_q and swap_f,
        },
        "exact_certificates": {
            "integer_matrix_checks": True,
            "Q6_laplacian_trace": sum(lq[i][i] for i in range(n)),
            "Fano_laplacian_trace": sum(lf[i][i] for i in range(n)),
            "Fano_overlay_degree_sequence_nonzero_vertices": sorted(
                sum(1 for edge in f_edges if i in edge)
                for i in range(n)
                if any(i in edge for edge in f_edges)
            ),
        },
        "operator": "H(theta)=L_Q6+(gamma0/theta)L_Fano; commutation holds coefficientwise for every scalar theta with theta != 0.",
        "status": {
            "EXACT_CERTIFICATE": [
                "g is an involutive Q6 automorphism",
                "g preserves the 21-edge Fano incidence overlay",
                "g commutes with both integer Laplacians and hence H(theta)",
                "the simultaneous S/g eigenspace dimensions are 24,12,12,16",
            ],
            "OPEN": [
                "closed-form characteristic polynomials of H(theta) on the four joint blocks",
                "a physical interpretation of the spectral blocks",
            ],
        },
    }


if __name__ == "__main__":
    result = audit()
    assert result["state_space"] == {
        "vertices": 64, "q6_edges": 192, "fano_overlay_edges": 21
    }
    assert result["actions"]["g_fixed_states"] == 8
    assert result["actions"]["g_plus_dimension"] == 36
    assert result["actions"]["g_minus_dimension"] == 28
    assert result["actions"]["joint_eigenspace_dimensions"] == {
        "plus_plus": 24, "plus_minus": 12,
        "minus_plus": 12, "minus_minus": 16,
    }
    assert all(result["laplacian_commutators"].values())
    assert result["exact_certificates"]["Q6_laplacian_trace"] == 384
    assert result["exact_certificates"]["Fano_laplacian_trace"] == 42
    print(result)
