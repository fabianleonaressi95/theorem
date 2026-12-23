#!/usr/bin/env python3
"""Exact GF(2) audit of the tetrahedral parity incidence in Q6."""
from __future__ import annotations

import json
from itertools import product

N = set(range(1, 8))
P = 0b111  # nonzero covector x -> x_1+x_2+x_3


def rank_span(vectors: tuple[int, ...]) -> int:
    span = {0}
    for vector in vectors:
        span |= {x ^ vector for x in tuple(span)}
    return len(span)


def gl3_2() -> list[tuple[int, int, int]]:
    matrices = []
    for rows in product(range(8), repeat=3):
        columns = tuple(sum(((row >> j) & 1) << i for i, row in enumerate(rows))
                        for j in range(3))
        if rank_span(columns) == 8:
            matrices.append(rows)
    return matrices


def act(matrix: tuple[int, int, int], vector: int) -> int:
    return sum(((row & vector).bit_count() & 1) << i
               for i, row in enumerate(matrix))


def parity(vector: int) -> int:
    return vector.bit_count() & 1


def orbits(points: set[tuple[int, ...]], group) -> list[set[tuple[int, ...]]]:
    unseen = set(points)
    result = []
    while unseen:
        seed = min(unseen)
        orbit = {g(seed) for g in group}
        if not orbit <= unseen:
            raise AssertionError("Computed orbits overlap without being equal")
        result.append(orbit)
        unseen -= orbit
    return result


def audit() -> dict:
    G = gl3_2()
    assert len(G) == 168

    # Stabilizer of p=(1,1,1): p(Ax)=p(x), equivalently XOR of rows is p.
    H = [A for A in G if A[0] ^ A[1] ^ A[2] == P]
    assert len(H) == 24

    even = {x for x in N if parity(x) == 0}
    odd = {x for x in N if parity(x) == 1}
    assert len(even) == 3 and len(odd) == 4
    assert {act(A, x) for A in H for x in even} == even
    assert {act(A, x) for A in H for x in odd} == odd

    # The four-point action is faithful, hence H is isomorphic to S4.
    odd_permutations = {tuple(act(A, x) for x in sorted(odd)) for A in H}
    assert len(odd_permutations) == 24

    point_orbits = orbits({(x,) for x in N},
        [lambda item, A=A: (act(A, item[0]),) for A in H])
    assert sorted(map(len, point_orbits)) == [3, 4]

    mixed = {(a, b) for a in N for b in N}
    product_group = [
        lambda pair, A=A, B=B: (act(A, pair[0]), act(B, pair[1]))
        for A in H for B in H
    ]
    mixed_orbits = orbits(mixed, product_group)
    assert sorted(map(len, mixed_orbits)) == [9, 12, 12, 16]

    expected_blocks = {
        (0, 0): {(a, b) for a in even for b in even},
        (0, 1): {(a, b) for a in even for b in odd},
        (1, 0): {(a, b) for a in odd for b in even},
        (1, 1): {(a, b) for a in odd for b in odd},
    }
    assert {frozenset(o) for o in mixed_orbits} == {
        frozenset(block) for block in expected_blocks.values()
    }

    incidence_matrix = [[len(expected_blocks[(i, j)]) for j in (0, 1)]
                        for i in (0, 1)]
    assert incidence_matrix == [[9, 12], [12, 16]]
    assert incidence_matrix[0][0] * incidence_matrix[1][1] == incidence_matrix[0][1] * incidence_matrix[1][0]

    degrees_left = [sum(len(expected_blocks[(i, j)]) for j in (0, 1))
                    for i in (0, 1)]
    degrees_right = [sum(len(expected_blocks[(i, j)]) for i in (0, 1))
                     for j in (0, 1)]
    assert degrees_left == [21, 28]
    assert degrees_right == [21, 28]
    assert sum(map(len, expected_blocks.values())) == 49

    # In {-1,+1}^3 the tetrahedron has |det(edge vectors)|=16:
    # V_tet=16/6=8/3, V_cube=8, ratio=1/3.
    vertices = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
    v0 = vertices[0]
    a, b, c = [tuple(v[k] - v0[k] for k in range(3)) for v in vertices[1:]]
    determinant = (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )
    assert abs(determinant) == 16

    return {
        "status": "PASS_EXACT_TETRAHEDRAL_PARITY_INCIDENCE",
        "field": "GF(2)",
        "GL3_2_order": len(G),
        "covector_stabilizer_order": len(H),
        "covector_stabilizer_is_S4_by_faithful_4_point_action": True,
        "nonzero_Fano_points": 7,
        "Fano_line_kernel_nonzero_points": sorted(even),
        "complement_affine_plane_points": sorted(odd),
        "point_orbit_sizes": sorted(map(len, point_orbits)),
        "mixed_states": 49,
        "mixed_orbit_sizes_under_S4xS4": sorted(map(len, mixed_orbits)),
        "incidence_matrix_even_odd": incidence_matrix,
        "left_tetrahedron_degrees": degrees_left,
        "right_tetrahedron_degrees": degrees_right,
        "incidence_matrix_rank_over_Q": 1,
        "tetrahedron_to_cube_volume_ratio": "1/3",
        "scope": "covector-dependent parity incidence; not a canonical GL(3,2)-invariant split",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
