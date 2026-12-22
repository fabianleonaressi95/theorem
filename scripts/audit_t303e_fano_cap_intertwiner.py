#!/usr/bin/env python3
"""T303e: exact Fano-cap incidence and S4 equivariance for both parity tetrahedra."""
from __future__ import annotations
import itertools
import json

ZERO = (0, 0, 0)
CAP = {(1, x, y) for x in (0, 1) for y in (0, 1)}
DIAGONAL_LINE = {(0, 1, 0), (0, 0, 1), (0, 1, 1)}
FANO_POINTS = CAP | DIAGONAL_LINE
LABELS = list(itertools.product((1, -1), repeat=3))
PERMS = list(itertools.permutations(range(3)))

def xor(a, b):
    return tuple(x ^ y for x, y in zip(a, b))

def parity(e):
    return e[0] * e[1] * e[2]

def complement(e):
    return tuple(-x for x in e)

def chart(e):
    return (1, (1 - e[0]) // 2, (1 - e[1]) // 2)

def channel_chart(e):
    return chart(e if parity(e) == 1 else complement(e))

def signed_permutation_apply(g, e):
    perm, signs = g
    return tuple(signs[i] * e[perm[i]] for i in range(3))

def compose_signed(g, h):
    pg, sg = g
    ph, sh = h
    return (tuple(ph[pg[i]] for i in range(3)),
            tuple(sg[i] * sh[pg[i]] for i in range(3)))

def group_elements():
    return [(p, s) for p in PERMS
            for s in itertools.product((1, -1), repeat=3)
            if s[0] * s[1] * s[2] == 1]

def mat_apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) % 2
                 for i in range(3))

def gl32_matrices():
    mats = []
    for flat in itertools.product((0, 1), repeat=9):
        m = (flat[0:3], flat[3:6], flat[6:9])
        basis_images = [mat_apply(m, e) for e in
                        ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
        if (ZERO not in basis_images and len(set(basis_images)) == 3
                and xor(xor(basis_images[0], basis_images[1]),
                        basis_images[2]) != ZERO):
            mats.append(m)
    return mats

GL32 = gl32_matrices()

def matrix_for_cap_permutation(permutation):
    for m in GL32:
        if all(mat_apply(m, p) == permutation[p] for p in CAP):
            return m
    return None

def fano_lines():
    lines = set()
    for a, b in itertools.combinations(sorted(FANO_POINTS), 2):
        lines.add(tuple(sorted((a, b, xor(a, b)))))
    return lines

LINES = fano_lines()

def audit():
    assert len(GL32) == 168
    assert len(FANO_POINTS) == 7 and ZERO not in FANO_POINTS
    assert len(LINES) == 7 and all(len(line) == 3 for line in LINES)
    assert tuple(sorted(DIAGONAL_LINE)) in LINES
    assert CAP.isdisjoint(DIAGONAL_LINE)

    by_parity, edge_rows = {}, {}
    for p in (1, -1):
        vertices = [e for e in LABELS if parity(e) == p]
        images = [channel_chart(e) for e in vertices]
        assert len(vertices) == 4 and set(images) == CAP
        key = "plus" if p == 1 else "minus"
        by_parity[key] = {
            "vertices": [list(e) for e in vertices],
            "Fano_cap_images": [list(channel_chart(e)) for e in vertices],
            "chart": "chart(epsilon)" if p == 1 else "chart(-epsilon)"
        }
        edge_map = {}
        for a, b in itertools.combinations(vertices, 2):
            u, v = channel_chart(a), channel_chart(b)
            w = xor(u, v)
            assert w in DIAGONAL_LINE
            assert tuple(sorted((u, v, w))) in LINES
            edge_map.setdefault(w, []).append((a, b))
        assert set(edge_map) == DIAGONAL_LINE
        assert all(len(edges) == 2 for edges in edge_map.values())
        for edges in edge_map.values():
            first, second = set(edges[0]), set(edges[1])
            assert first.isdisjoint(second) and first | second == set(vertices)
        edge_rows[key] = {
            "edge_completion_point_to_two_opposite_edges": [
                {"Fano_point": list(point),
                 "edges": [[list(a), list(b)] for a, b in edges]}
                for point, edges in sorted(edge_map.items())
            ]
        }

    group = group_elements()
    assert len(group) == 24
    representation = {}
    for g in group:
        perm_plus = {channel_chart(e): channel_chart(signed_permutation_apply(g, e))
                     for e in LABELS if parity(e) == 1}
        perm_minus = {channel_chart(e): channel_chart(signed_permutation_apply(g, e))
                      for e in LABELS if parity(e) == -1}
        assert set(perm_plus) == CAP and set(perm_minus) == CAP
        assert perm_plus == perm_minus
        m = matrix_for_cap_permutation(perm_plus)
        assert m is not None
        assert {mat_apply(m, x) for x in DIAGONAL_LINE} == DIAGONAL_LINE
        assert {tuple(sorted(mat_apply(m, x) for x in line)) for line in LINES} == LINES
        representation[g] = m

    assert len(set(representation.values())) == 24
    for g in group:
        for h in group:
            gh = compose_signed(g, h)
            mg, mh, mgh = representation[g], representation[h], representation[gh]
            product = tuple(tuple(sum(mg[i][k] * mh[k][j] for k in range(3)) % 2
                                  for j in range(3)) for i in range(3))
            assert product == mgh

    for e in LABELS:
        ce = complement(e)
        assert parity(ce) == -parity(e)
        assert channel_chart(ce) == channel_chart(e)

    assert not any(set(line) <= CAP for line in LINES)
    assert len([line for line in LINES if len(set(line) & CAP) == 2]) == 6

    return {
        "audit": "T303E_TWO_PARITY_TETRAHEDRA_FANO_CAP_INTERTWINER",
        "status": "PASS",
        "exact": {
            "Fano_points": 7, "Fano_lines": 7, "points_per_line": 3,
            "cap_vertices_per_parity_tetrahedron": 4,
            "tetrahedron_edges_per_parity_tetrahedron": 6,
            "diagonal_line_points": 3, "opposite_edge_pairs_per_diagonal_point": 2,
            "parity_preserving_signed_coordinate_group_order": len(group),
            "induced_GL3_2_image_order": len(set(representation.values())),
            "both_parity_actions_identical_after_complement_normalization": True,
            "complement_exchanges_channels_with_identity_on_cap_coordinates": True,
            "all_24_group_elements_preserve_Fano_incidence": True
        },
        "Fano_model": {
            "points": [list(x) for x in sorted(FANO_POINTS)],
            "diagonal_line": [list(x) for x in sorted(DIAGONAL_LINE)],
            "four_point_cap": [list(x) for x in sorted(CAP)],
            "lines": [[list(x) for x in line] for line in sorted(LINES)]
        },
        "parity_tetrahedra": by_parity, "edge_incidence": edge_rows,
        "epistemic": {
            "four_vertex_to_four_point_cap_and_edge_completion": "EXACT_COMBINATORIAL",
            "S4_equivariance_into_line_stabilizer_in_GL3_2": "EXACT_FINITE_CERTIFICATE",
            "two_channel_exchange_under_sign_complement": "EXACT_AFTER_DECLARED_CHART",
            "canonical_choice_of_diagonal_Fano_line": "NOT_CLAIMED",
            "identification_with_the_full_independent_GL3_2_x_GL3_2_Q6_action": "PARTIAL_SUBGROUP_ONLY",
            "physical_spinor_or_dynamical_interpretation": "OPEN"
        }
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
