#!/usr/bin/env python3
"""Exact finite audit for the constant A5 cellular sheaf on Q6^(2).

All incidence arithmetic is integral. Rank lower bounds are certified over
F_p; matching topological/chain-complex upper bounds make the reported
ranks exact over Q. The script has no third-party dependencies.
"""
from __future__ import annotations

import json

N = 6
P = 1_000_003
FIBRE_RANK = 5
VERTICES = list(range(1 << N))
EDGES = [(x, i) for x in VERTICES for i in range(N) if not ((x >> i) & 1)]
EDGE_INDEX = {edge: k for k, edge in enumerate(EDGES)}
SQUARES = [
    (x, i, j)
    for x in VERTICES
    for i in range(N)
    for j in range(i + 1, N)
    if not (((x >> i) & 1) or ((x >> j) & 1))
]


def rank_mod(matrix: list[list[int]], prime: int) -> int:
    """Gaussian elimination over the finite field F_prime."""
    if not matrix:
        return 0
    a = [[value % prime for value in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank = 0
    for col in range(cols):
        pivot = next((r for r in range(rank, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, prime)
        a[rank] = [(v * inv) % prime for v in a[rank]]
        for r in range(rank + 1, rows):
            q = a[r][col]
            if q:
                a[r] = [(u - q * v) % prime for u, v in zip(a[r], a[rank])]
        rank += 1
        if rank == rows:
            break
    return rank


def fib(k: int) -> int:
    a, b = 0, 1
    for _ in range(k):
        a, b = b, a + b
    return a


def gram_a5(u: tuple[int, ...], v: tuple[int, ...]) -> int:
    """A5 root-lattice Gram form in the basis e_0-e_5,...,e_4-e_5."""
    return sum(a * b for a, b in zip(u, v)) + sum(u) * sum(v)


def main() -> None:
    assert (len(VERTICES), len(EDGES), len(SQUARES)) == (64, 192, 240)

    # Scalar cellular coboundaries: C^0 -> C^1 -> C^2.
    d0 = [[0] * 64 for _ in EDGES]
    for r, (x, i) in enumerate(EDGES):
        d0[r][x] = -1
        d0[r][x | (1 << i)] = 1

    d1 = [[0] * 192 for _ in SQUARES]
    for r, (x, i, j) in enumerate(SQUARES):
        d1[r][EDGE_INDEX[(x, i)]] += 1
        d1[r][EDGE_INDEX[(x | (1 << i), j)]] += 1
        d1[r][EDGE_INDEX[(x | (1 << j), i)]] -= 1
        d1[r][EDGE_INDEX[(x, j)]] -= 1

    # Exact integer check d1*d0=0, performed row-by-row on sparse boundaries.
    chain_identity_checks = 0
    for x, i, j in SQUARES:
        boundary = [
            (x, i, 1),
            (x | (1 << i), j, 1),
            (x | (1 << j), i, -1),
            (x, j, -1),
        ]
        vertex_boundary: dict[int, int] = {}
        for base, direction, sign in boundary:
            vertex_boundary[base] = vertex_boundary.get(base, 0) - sign
            endpoint = base | (1 << direction)
            vertex_boundary[endpoint] = vertex_boundary.get(endpoint, 0) + sign
        assert all(value == 0 for value in vertex_boundary.values())
        chain_identity_checks += 1

    rank_d0_mod_p = rank_mod(d0, P)
    rank_d1_mod_p = rank_mod(d1, P)
    # Connectedness gives rank(d0)<=63; d1*d0=0 gives rank(d1)<=192-63=129.
    assert rank_d0_mod_p == 63
    assert rank_d1_mod_p == 129

    d0_transpose = [[d0[r][c] for r in range(192)] for c in range(64)]
    hodge_one_stack_rank_mod_p = rank_mod(d1 + d0_transpose, P)
    assert hodge_one_stack_rank_mod_p == 192

    # A5-valued cochain: v_i = 6 e_i - (1,...,1), stored in first 5
    # ambient coordinates; the sixth coordinate is minus their sum.
    def v(i: int) -> tuple[int, ...]:
        return tuple(6 * int(k == i) - 1 for k in range(5)) if i < 5 else (-1,) * 5

    theta = []
    for x, i in EDGES:
        sign = -1 if x.bit_count() % 2 else 1
        theta.append(tuple(sign * z for z in v(i)))

    torsion = []
    weighted_face_sum = 0
    weighted_energy = 0
    for x, i, j in SQUARES:
        a = theta[EDGE_INDEX[(x, i)]]
        b = theta[EDGE_INDEX[(x | (1 << i), j)]]
        c = theta[EDGE_INDEX[(x | (1 << j), i)]]
        d = theta[EDGE_INDEX[(x, j)]]
        t = tuple(a[k] + b[k] - c[k] - d[k] for k in range(5))
        s = -1 if x.bit_count() % 2 else 1
        expected = tuple(12 * s * (int(k == i) - int(k == j)) for k in range(5))
        assert t == expected
        assert any(t)
        norm_sq = gram_a5(t, t)
        assert norm_sq == 288
        torsion.append(t)

        q_face = sum(fib((z.bit_count()) + 2) for z in (
            x, x | (1 << i), x | (1 << j), x | (1 << i) | (1 << j)
        ))
        weighted_face_sum += q_face
        weighted_energy += q_face * norm_sq

    theta_norm_sq = sum(gram_a5(a, a) for a in theta)
    torsion_energy = sum(gram_a5(t, t) for t in torsion)
    distinct_torsion = {t for t in torsion}

    assert len(theta) == 192
    assert theta_norm_sq == 5_760
    assert len(torsion) == 240
    assert torsion_energy == 69_120
    assert len(distinct_torsion) == 30
    assert weighted_face_sum == 5_655
    assert weighted_energy == 1_628_640

    # Constant sheaf F_A5: every stalk is A5 and every face-poset
    # restriction is the identity. All coboundary ranks multiply by 5.
    result = {
        "status": "EXACT_CERTIFICATE",
        "complex": {"vertices": 64, "edges": 192, "squares": 240},
        "sheaf": {
            "name": "constant A5 root-lattice sheaf",
            "stalk_rank": 5,
            "all_restrictions": "identity",
            "a5_gram_matrix": "I_5 + J_5",
        },
        "scalar_incidence_ranks": {
            "d0": rank_d0_mod_p,
            "d1": rank_d1_mod_p,
            "d1_d0_zero_checks": chain_identity_checks,
            "rank_field": f"F_{P}",
            "rank_d1_plus_d0_transpose": hodge_one_stack_rank_mod_p,
        },
        "sheaf_cohomology_dimensions": {
            "H0": 5,
            "H1": 0,
            "H2": 555,
        },
        "sheaf_hodge_laplacian": {
            "degree_0": {"dimension": 320, "kernel_dimension": 5, "rank": 315},
            "degree_1": {"dimension": 960, "kernel_dimension": 0, "rank": 960},
            "degree_2": {"dimension": 1200, "kernel_dimension": 555, "rank": 645},
        },
        "rank5_cochain": {
            "edge_cochain_count": len(theta),
            "theta_norm_squared": theta_norm_sq,
            "nonzero_square_defects": len(torsion),
            "distinct_square_defects": len(distinct_torsion),
            "unweighted_torsion_energy": torsion_energy,
            "weighted_face_sum": weighted_face_sum,
            "weighted_torsion_energy": weighted_energy,
            "per_face_torsion_norm_squared": 288,
        },
        "interpretation": {
            "sheaf_is_flat_constant": True,
            "cochain_is_closed": False,
            "cartan_coframe_identification": "OPEN",
            "bochner_forman_curvature": "NOT_COMPUTED",
        },
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
