#!/usr/bin/env python3
"""Exact finite combinatorial audit for the G1 Q6 boundary atlas.

Only Python's standard library is used.  The 3-sphere is C_516 * C'_516.
The 258 deleted tetrahedra are paired into 129 S^2 x I tubes.
"""
from itertools import combinations
from collections import Counter

N = 516
VERTICES = tuple(range(2 * N))  # a_i = i, b_j = N+j
BASE_TETRAHEDRA = N * N
REMOVED_BALLS = 258
TUBES = 129
PRISM_TETS_PER_TUBE = 12


def selected_ball(k: int) -> tuple[int, int, int, int]:
    """The tetrahedron {a_2k,a_2k+1,b_2k,b_2k+1}."""
    assert 0 <= k < REMOVED_BALLS
    return (2 * k, 2 * k + 1, N + 2 * k, N + 2 * k + 1)


def selected_balls():
    return tuple(selected_ball(k) for k in range(REMOVED_BALLS))


def staircase_prism_tetrahedra(face, end_map):
    """Three tetrahedra triangulating [x0,x1,x2] x I."""
    x0, x1, x2 = sorted(face)
    y0, y1, y2 = (end_map[x0], end_map[x1], end_map[x2])
    return (
        (x0, x1, x2, y2),
        (x0, x1, y1, y2),
        (x0, y0, y1, y2),
    )


def tube_tetrahedra(ball_a, ball_b):
    """Return the 12 prism tetrahedra for one paired pair of 3-balls.

    The endpoint map is the odd permutation swapping the first two
    vertices of the lexicographically ordered tetrahedron.
    """
    a = tuple(sorted(ball_a))
    b = tuple(sorted(ball_b))
    end_map = dict(zip(a, (b[1], b[0], b[2], b[3])))
    result = []
    for face in combinations(a, 3):
        result.extend(staircase_prism_tetrahedra(face, end_map))
    return tuple(tuple(sorted(t)) for t in result)


def tube_boundary_triangles(ball_a, ball_b):
    """Return boundary 2-faces of the triangulated S^2 x I tube."""
    counts = Counter()
    for tet in tube_tetrahedra(ball_a, ball_b):
        for face in combinations(tet, 3):
            counts[tuple(sorted(face))] += 1
    assert all(value in (1, 2) for value in counts.values())
    return {face for face, value in counts.items() if value == 1}

def audit():
    balls = selected_balls()
    used = set()
    for ball in balls:
        assert len(set(ball)) == 4
        assert not (used & set(ball)), "deleted 3-balls are not vertex-disjoint"
        used.update(ball)

    all_tube_tets = []
    for r in range(TUBES):
        tets = tube_tetrahedra(balls[2 * r], balls[2 * r + 1])
        assert len(tets) == PRISM_TETS_PER_TUBE
        assert len(set(tets)) == PRISM_TETS_PER_TUBE
        expected_boundary = {
            tuple(sorted(face))
            for ball in (balls[2 * r], balls[2 * r + 1])
            for face in combinations(ball, 3)
        }
        assert tube_boundary_triangles(balls[2 * r], balls[2 * r + 1]) == expected_boundary
        all_tube_tets.extend(tets)

    assert len(all_tube_tets) == TUBES * PRISM_TETS_PER_TUBE
    assert len(set(all_tube_tets)) == len(all_tube_tets)
    final_tetrahedra = BASE_TETRAHEDRA - REMOVED_BALLS + len(all_tube_tets)
    assert final_tetrahedra == 267546

    return {
        "base_s3_vertices": len(VERTICES),
        "base_s3_tetrahedra": BASE_TETRAHEDRA,
        "deleted_pairwise_vertex_disjoint_balls": len(balls),
        "tube_count": TUBES,
        "tetrahedra_per_tube": PRISM_TETS_PER_TUBE,
        "tube_tetrahedra_total": len(all_tube_tets),
        "boundary_atlas_tetrahedra": final_tetrahedra,
        "all_checks": "PASS",
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")
