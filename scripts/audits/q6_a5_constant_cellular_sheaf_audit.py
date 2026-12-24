#!/usr/bin/env python3
"""Exact finite audit for the constant A5 cellular sheaf on Q6^(2).

All incidence arithmetic is integral. Rank lower bounds are certified over
F_p; matching topological/chain-complex upper bounds make the reported
ranks exact over Q. The script has no third-party dependencies.
"""
from __future__ import annotations

import json
from math import comb

N = 6
P = 1_000_003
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

    # Build H_1 = D0 D0^T + D1^T D1 exactly over Z.
    h1 = [[0] * 192 for _ in range(192)]
    for vertex in VERTICES:
        incident = []
        for edge_number, (base, direction) in enumerate(EDGES):
            if base == vertex:
                incident.append((edge_number, -1))
            elif (base | (1 << direction)) == vertex:
                incident.append((edge_number, 1))
        for a, ca in incident:
            for b, cb in incident:
                h1[a][b] += ca * cb
    for face_row in d1:
        boundary_edges = [(k, value) for k, value in enumerate(face_row) if value]
        for a, ca in boundary_edges:
            for b, cb in boundary_edges:
                h1[a][b] += ca * cb

    # For every cubical edge: 2 lower neighbours, 5 upper cofaces,
    # 10 transverse neighbours, and 5 parallel neighbours.
    lower_counts = []
    upper_counts = []
    transverse_counts = []
    parallel_counts = []
    forman_values = []
    for edge_number, edge in enumerate(EDGES):
        lower = {
            k for k, other in enumerate(EDGES)
            if k != edge_number
            and bool(set((edge[0], edge[0] | (1 << edge[1]))).intersection(
                (other[0], other[0] | (1 << other[1]))
            ))
        }
        upper = {
            k for k in range(192)
            if k != edge_number and any(
                d1[face][edge_number] and d1[face][k] for face in range(240)
            )
        }
        transverse = lower & upper
        parallel = lower ^ upper
        lower_counts.append(len(lower))
        upper_counts.append(len(upper))
        transverse_counts.append(len(transverse))
        parallel_counts.append(len(parallel))

        diagonal = h1[edge_number][edge_number]
        absolute_off_diagonal_sum = sum(
            abs(h1[edge_number][k]) for k in range(192) if k != edge_number
        )
        nonzero_off_diagonal = [
            h1[edge_number][k] for k in range(192) if k != edge_number and h1[edge_number][k]
        ]
        assert diagonal == 7
        assert absolute_off_diagonal_sum == 5
        assert len(nonzero_off_diagonal) == 5
        assert set(nonzero_off_diagonal) == {-1}
        assert (len(lower), len(upper), len(transverse), len(parallel)) == (10, 15, 10, 5)
        expected_parallel = {
            EDGE_INDEX[(edge[0] ^ (1 << j), edge[1])]
            for j in range(N) if j != edge[1]
        }
        actual_parallel = {
            k for k in range(192) if k != edge_number and h1[edge_number][k] != 0
        }
        assert actual_parallel == expected_parallel
        # Definition 3.1: F_ee = H_ee - sum_{e' != e} |H_ee'|.
        forman_values.append(diagonal - absolute_off_diagonal_sum)

    assert set(forman_values) == {2}
    # The Bochner part B has off-diagonal H_ee' and diagonal sum |H_ee'|.
    # It is symmetric, has nonpositive off-diagonal entries, and is weakly
    # diagonally dominant, hence positive semidefinite.
    for i in range(192):
        assert h1[i][i] - forman_values[i] == sum(
            abs(h1[i][j]) for j in range(192) if i != j
        )
        for j in range(192):
            assert h1[i][j] == h1[j][i]
            if i != j:
                assert h1[i][j] <= 0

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

    result = {
        "status": "EXACT_CERTIFICATE",
        "complex": {"vertices": 64, "edges": 192, "squares": 240},
        "sheaf": {
            "name": "constant A5 root-lattice sheaf",
            "stalk_rank": 5,
            "all_restrictions": "identity",
            "a5_gram_matrix": "I_5 + J_5",
            "B6_equivariant_stalk_action": "(-1)^wt(b) * P_sigma",
        },
        "scalar_incidence_ranks": {
            "d0": rank_d0_mod_p,
            "d1": rank_d1_mod_p,
            "d1_d0_zero_checks": chain_identity_checks,
            "rank_field": f"F_{P}",
            "rank_d1_plus_d0_transpose": hodge_one_stack_rank_mod_p,
        },
        "sheaf_cohomology_dimensions": {"H0": 5, "H1": 0, "H2": 555},
        "sheaf_hodge_laplacian": {
            "degree_0": {"dimension": 320, "kernel_dimension": 5, "rank": 315},
            "degree_1": {"dimension": 960, "kernel_dimension": 0, "rank": 960},
            "degree_2": {"dimension": 1200, "kernel_dimension": 555, "rank": 645},
        },
        "degree_one_forman_curvature": {
            "edge_count": 192,
            "lower_neighbours_each": sorted(set(lower_counts)),
            "upper_cofaces_each": sorted(set(upper_counts)),
            "transverse_neighbours_each": sorted(set(transverse_counts)),
            "parallel_neighbours_each": sorted(set(parallel_counts)),
            "hodge_diagonal_each": sorted(set(h1[k][k] for k in range(192))),
            "absolute_off_diagonal_sum_each": sorted(set(
                sum(abs(h1[k][j]) for j in range(192) if j != k) for k in range(192)
            )),
            "forman_block_each": "2 * I_5",
            "bochner_scalar_spectrum": [
                {"eigenvalue": 2 * k, "multiplicity": 6 * comb(5, k)}
                for k in range(6)
            ],
            "bochner_sheaf_spectrum": [
                {"eigenvalue": 2 * k, "multiplicity": 30 * comb(5, k)}
                for k in range(6)
            ],
            "hodge_degree_one_spectrum": [
                {"eigenvalue": 2 + 2 * k, "multiplicity": 30 * comb(5, k)}
                for k in range(6)
            ],
            "hodge_degree_one_spectral_gap": 2,
            "forman_positive_definite": True,
            "bochner_part_positive_semidefinite": True,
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
        },
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
