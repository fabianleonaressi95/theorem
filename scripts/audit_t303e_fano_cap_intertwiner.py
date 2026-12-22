#!/usr/bin/env python3
"""T303e: frame-derived canonical Fano cap and S4-equivariant parity charts.

The cap is no longer selected by an arbitrary coordinate chart. It is read
from the exact sign pattern of the Jitterbug panel normal
n_(a,b,c)=(-bc,-ac,-ab): its three sign bits have odd parity. The remaining
three nonzero vectors of even parity form the diagonal Fano line.
"""
from __future__ import annotations
import itertools
import json

ZERO = (0, 0, 0)
LABELS = list(itertools.product((1, -1), repeat=3))
PERMS = list(itertools.permutations(range(3)))
ODD_CAP = {x for x in itertools.product((0, 1), repeat=3)
           if sum(x) % 2 == 1}
DIAGONAL_LINE = {x for x in itertools.product((0, 1), repeat=3)
                 if sum(x) % 2 == 0 and x != ZERO}
FANO_POINTS = ODD_CAP | DIAGONAL_LINE


def xor(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def sign_parity(e):
    return e[0] * e[1] * e[2]


def complement(e):
    return tuple(-x for x in e)


def normal_signs(e):
    a, b, c = e
    return (-b * c, -a * c, -a * b)


def normal_bits(e):
    """Convert the three components of the oriented panel normal to F2 bits."""
    return tuple(0 if s == 1 else 1 for s in normal_signs(e))


def signed_permutation_apply(g, e):
    perm, sign_bits = g
    signs = tuple(1 if bit == 0 else -1 for bit in sign_bits)
    return tuple(signs[i] * e[perm[i]] for i in range(3))


def compose_signed(g, h):
    """Composition g after h."""
    pg, tg = g
    ph, th = h
    return (tuple(ph[pg[i]] for i in range(3)),
            tuple(tg[i] ^ th[pg[i]] for i in range(3)))


def group_elements():
    return [(p, t) for p in PERMS
            for t in itertools.product((0, 1), repeat=3)
            if sum(t) % 2 == 0]


def mat_apply(m, v):
    return tuple(sum(m[i][j] * v[j] for j in range(3)) % 2
                 for i in range(3))


def induced_linear_matrix(g):
    """Extend x -> permute(x) + t*sum(x) linearly to all F2^3.

    On the odd-parity affine plane this is the normal-bit action induced by
    the signed coordinate permutation. On the even-parity plane it is just
    the coordinate permutation, so it preserves the diagonal Fano line.
    """
    perm, t = g
    return tuple(tuple((1 if perm[i] == j else 0) ^ t[i]
                       for j in range(3)) for i in range(3))


def fano_lines():
    lines = set()
    for a, b in itertools.combinations(sorted(FANO_POINTS), 2):
        lines.add(tuple(sorted((a, b, xor(a, b)))))
    return lines


LINES = fano_lines()


def audit():
    assert len(ODD_CAP) == 4
    assert len(DIAGONAL_LINE) == 3
    assert len(FANO_POINTS) == 7 and ZERO not in FANO_POINTS
    assert len(LINES) == 7 and all(len(line) == 3 for line in LINES)
    assert tuple(sorted(DIAGONAL_LINE)) in LINES

    by_parity, edge_rows = {}, {}
    for p in (1, -1):
        vertices = [e for e in LABELS if sign_parity(e) == p]
        images = [normal_bits(e) for e in vertices]
        assert len(vertices) == 4 and len(set(images)) == 4
        assert set(images) == ODD_CAP
        key = "plus" if p == 1 else "minus"
        by_parity[key] = {
            "vertices": [list(e) for e in vertices],
            "panel_normal_signs": [list(normal_signs(e)) for e in vertices],
            "Fano_cap_images": [list(normal_bits(e)) for e in vertices],
            "chart": "normal-sign bits of (-epsilon_2 epsilon_3, "
                     "-epsilon_1 epsilon_3, -epsilon_1 epsilon_2)"
        }
        edge_map = {}
        for a, b in itertools.combinations(vertices, 2):
            u, v = normal_bits(a), normal_bits(b)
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

    # The normal map factors through epsilon ~ -epsilon, and the two
    # parity tetrahedra are the two complementary sections of this quotient.
    for e in LABELS:
        assert normal_bits(e) == normal_bits(complement(e))
    assert {normal_bits(e) for e in LABELS if sign_parity(e) == 1} == ODD_CAP
    assert {normal_bits(e) for e in LABELS if sign_parity(e) == -1} == ODD_CAP

    group = group_elements()
    assert len(group) == 24
    representation = {}
    for g in group:
        m = induced_linear_matrix(g)
        # Directly compare the linear extension with the geometric normal map.
        for e in LABELS:
            assert mat_apply(m, normal_bits(e)) == normal_bits(
                signed_permutation_apply(g, e))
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

    # Complement exchanges the parity channels and is the identity on the
    # frame-derived Fano point because the panel normal is complement-even.
    for e in LABELS:
        ce = complement(e)
        assert sign_parity(ce) == -sign_parity(e)
        assert normal_bits(ce) == normal_bits(e)

    assert not any(set(line) <= ODD_CAP for line in LINES)
    assert len([line for line in LINES if len(set(line) & ODD_CAP) == 2]) == 6

    return {
        "audit": "T303E_FRAME_DERIVED_CANONICAL_FANO_CAP",
        "status": "PASS",
        "exact": {
            "Fano_points": 7, "Fano_lines": 7, "points_per_line": 3,
            "cap_vertices_per_parity_tetrahedron": 4,
            "tetrahedron_edges_per_parity_tetrahedron": 6,
            "diagonal_line_points": 3, "opposite_edge_pairs_per_diagonal_point": 2,
            "panel_normal_formula": "(-epsilon_2 epsilon_3,-epsilon_1 epsilon_3,-epsilon_1 epsilon_2)",
            "normal_sign_bit_parity": 1,
            "normal_map_is_complement_invariant": True,
            "two_channel_exchange_under_sign_complement": True,
            "both_parity_tetrahedra_map_bijectively_to_same_normal_cap": True,
            "parity_preserving_signed_coordinate_group_order": len(group),
            "induced_GL3_2_image_order": len(set(representation.values())),
            "all_24_group_elements_preserve_Fano_incidence": True,
            "all_24_squared_group_laws_verified": True
        },
        "Fano_model": {
            "points": [list(x) for x in sorted(FANO_POINTS)],
            "diagonal_line": [list(x) for x in sorted(DIAGONAL_LINE)],
            "four_point_cap": [list(x) for x in sorted(ODD_CAP)],
            "lines": [[list(x) for x in line] for line in sorted(LINES)]
        },
        "parity_tetrahedra": by_parity,
        "edge_incidence": edge_rows,
        "epistemic": {
            "cap_and_diagonal_line_from_panel_normal_sign_relation": "EXACT_COMBINATORIAL",
            "S4_equivariance_into_line_stabilizer_in_GL3_2": "EXACT_FINITE_CERTIFICATE",
            "two_channel_exchange_under_sign_complement": "EXACT",
            "normal_formula_origin": "EXACT_SIGN_FORMULA_OF_PANEL_FRAME_CONSTRUCTION",
            "extension_to_full_independent_GL3_2_x_GL3_2_Q6_action": "OPEN",
            "physical_spinor_or_dynamical_interpretation": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
