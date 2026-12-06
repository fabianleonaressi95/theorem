#!/usr/bin/env python3
"""T172 exact audit: Bell twin tetrahedron, quantum elliptope, and Q6 quotient."""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
import json


SIGNS = (-1, 1)


def profiles():
    return list(product(SIGNS, repeat=3))


def mixed_moments(c):
    c1, c2, c3 = c
    return (c1*c2, c1*c3, c2*c3)


def twin_vertices():
    return sorted(set(mixed_moments(c) for c in profiles()))


def local_facet_values(xyz):
    x, y, z = xyz
    return (x+y+z, x-y-z, -x+y-z, -x-y+z)


def stochastic_facet_values(m):
    """Exact per-hidden-variable moments from rational conditional means."""
    m1, m2, m3 = map(Fraction, m)
    xyz = (m1*m2, m1*m3, m2*m3)
    return local_facet_values(xyz)


def q6_vertices():
    return list(product(SIGNS, repeat=6))


def hamming(x, y):
    return sum(a != b for a, b in zip(x, y))


def q6_edges(vertices):
    return [(x, y) for x, y in combinations(vertices, 2) if hamming(x, y) == 1]


def q6_squares():
    # Choose two free coordinates and fix the other four.
    out = []
    for free in combinations(range(6), 2):
        fixed = [i for i in range(6) if i not in free]
        for values in product(SIGNS, repeat=4):
            base = [None] * 6
            for i, value in zip(fixed, values):
                base[i] = value
            corners = []
            for u, v in product(SIGNS, repeat=2):
                q = base.copy()
                q[free[0]], q[free[1]] = u, v
                corners.append(tuple(q))
            out.append(tuple(corners))
    return out


def diagonal_profiles():
    return [(c, c) for c in profiles()]


def paired_move_edges():
    """Twin-preserving moves; each flips one coordinate in both registers."""
    rows = []
    for c in profiles():
        for i in range(3):
            d = list(c)
            d[i] *= -1
            d = tuple(d)
            if c < d:
                rows.append(((c, c), (d, d)))
    return rows


def antipodal_classes():
    unseen = set(profiles())
    classes = []
    while unseen:
        c = min(unseen)
        opposite = tuple(-x for x in c)
        classes.append(frozenset((c, opposite)))
        unseen.remove(c)
        unseen.remove(opposite)
    return classes


def quotient_edge_pairs():
    """Map Q3 paired-move edges to unordered antipodal classes."""
    classes = antipodal_classes()
    class_of = {}
    for i, cls in enumerate(classes):
        for c in cls:
            class_of[c] = i
    multiplicity = {}
    for (c, _), (d, _) in paired_move_edges():
        edge = tuple(sorted((class_of[c], class_of[d])))
        multiplicity[edge] = multiplicity.get(edge, 0) + 1
    return multiplicity


def mat_identity():
    return tuple(tuple(Fraction(int(i == j)) for j in range(3)) for i in range(3))


def mat_add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(3)) for i in range(3))


def mat_scale(q, a):
    return tuple(tuple(q * a[i][j] for j in range(3)) for i in range(3))


def mat_mul(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(3)), Fraction(0))
                       for j in range(3)) for i in range(3))


def mat_transpose(a):
    return tuple(tuple(a[j][i] for j in range(3)) for i in range(3))


def mat_det(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def cross_int(a, b):
    return (a[1]*b[2]-a[2]*b[1],
            a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def skew(v):
    x, y, z = v
    return ((Fraction(0), -z, y),
            (z, Fraction(0), -x),
            (-y, x, Fraction(0)))


def quotient_edge_transport(s, t):
    """Exact SO(3) transport U(s,-t), for distinct product-positive reps."""
    minus_t = tuple(-x for x in t)
    dot = sum(x*y for x, y in zip(s, minus_t))
    if dot != 1:
        raise ValueError("Distinct representatives in S+ must give adjacent lift dot=1")
    cross = cross_int(s, minus_t)
    k = skew(tuple(Fraction(x, 3) for x in cross))
    return mat_add(mat_add(mat_identity(), k), mat_scale(Fraction(3, 4), mat_mul(k, k)))


def quotient_triangle_holonomies():
    reps = [s for s in profiles() if s[0]*s[1]*s[2] == 1]
    rows = []
    for s, t, u in combinations(reps, 3):
        h = mat_mul(quotient_edge_transport(u, s),
                    mat_mul(quotient_edge_transport(t, u),
                            quotient_edge_transport(s, t)))
        h2 = mat_mul(h, h)
        rows.append({
            "triangle": [s, t, u],
            "matrix": [[str(x) for x in row] for row in h],
            "trace": str(sum(h[i][i] for i in range(3))),
            "determinant": str(mat_det(h)),
            "squared_is_identity": h2 == mat_identity(),
            "is_orthogonal": mat_mul(mat_transpose(h), h) == mat_identity(),
        })
    return rows


def gram_determinant(x, y, z):
    return 1 + 2*x*y*z - x*x - y*y - z*z


def audit():
    p = profiles()
    verts = twin_vertices()
    d = diagonal_profiles()
    q6 = q6_vertices()
    edges = q6_edges(q6)
    squares = q6_squares()
    paired = paired_move_edges()
    qclasses = antipodal_classes()
    quotient = quotient_edge_pairs()

    # Every stochastic local point satisfies all four facets exactly.
    rational_grid = [Fraction(k, 2) for k in range(-2, 3)]
    stochastic_cases = 0
    min_facet = None
    for m in product(rational_grid, repeat=3):
        values = stochastic_facet_values(m)
        stochastic_cases += 1
        local_min = min(values)
        min_facet = local_min if min_facet is None else min(min_facet, local_min)
        assert local_min >= -1

    # Every deterministic profile maps to one tetrahedral vertex, twice.
    multiplicities = {v: sum(mixed_moments(c) == v for c in p) for v in verts}
    assert len(verts) == 4 and set(multiplicities.values()) == {2}
    assert all(v[0]*v[1]*v[2] == 1 for v in verts)

    # Q6 exact f-vector and twin-sector graph facts.
    assert len(q6) == 64
    assert len(edges) == 192
    assert len(squares) == 240
    assert len(d) == 8
    assert all(hamming(d[i], d[j]) != 1 for i, j in combinations(range(8), 2))
    assert len(paired) == 12
    assert len(qclasses) == 4
    assert len(quotient) == 6 and set(quotient.values()) == {2}

    # Exact SO(3) connection on the antipodal quotient K4 and its four faces.
    quotient_holonomies = quotient_triangle_holonomies()
    assert len(quotient_holonomies) == 4
    assert all(row["trace"] == "-1" and row["determinant"] == "1"
               and row["squared_is_identity"] and row["is_orthogonal"]
               for row in quotient_holonomies)

    # Quantum examples: a valid Gram point outside the local tetrahedron,
    # and a no-signalling-cube point outside the elliptope.
    q_inside = gram_determinant(-0.5, -0.5, -0.5)
    ns_outside = gram_determinant(1.0, 1.0, -1.0)
    assert q_inside == 0.0
    assert ns_outside < 0.0
    assert all(gram_determinant(*v) >= -1e-12 for v in verts)

    return {
        "audit": "T172_BELL_TWINS_Q6_GEOMETRY",
        "sign_profiles": len(p),
        "bell_tetrahedron": {
            "vertices": [list(v) for v in verts],
            "preimage_multiplicities": {str(v): n for v, n in multiplicities.items()},
            "all_vertices_product_plus_one": True,
        },
        "stochastic_locality": {
            "exact_rational_grid_points": stochastic_cases,
            "minimum_facet_value_on_grid": str(min_facet),
            "analytic_identity": "2(1+uv+uw+vw)=(1+u)(1+v)(1+w)+(1-u)(1-v)(1-w)",
            "status": "PROVED_BY_IDENTITY_AND_CONVEXITY",
        },
        "q6": {
            "vertices": len(q6),
            "edges": len(edges),
            "square_2_faces": len(squares),
            "twin_diagonal_vertices": len(d),
            "induced_standard_q6_edges_on_diagonal": 0,
            "twin_preserving_paired_moves": len(paired),
            "antipodal_classes": len(qclasses),
            "quotient_simple_edges": len(quotient),
            "q3_edge_multiplicity_per_tetrahedron_edge": sorted(set(quotient.values())),
        },
        "quotient_connection": {
            "graph": "K4",
            "edge_transport": "Ubar_[s][t] = U(s,-t)",
            "triangle_count": len(quotient_holonomies),
            "all_holonomies_exact_pi_rotations": True,
            "triangles": quotient_holonomies,
            "arithmetic": "EXACT_FRACTIONS",
        },
        "quantum_elliptope": {
            "determinant_formula": "1+2XYZ-X^2-Y^2-Z^2",
            "quantum_point_outside_local_tetrahedron": [-0.5, -0.5, -0.5],
            "quantum_point_gram_determinant": q_inside,
            "cube_point_outside_elliptope": [1.0, 1.0, -1.0],
            "cube_point_gram_determinant": ns_outside,
        },
        "epistemic_status": {
            "local_tetrahedron": "PROVED",
            "quantum_elliptope_for_three_symmetric_correlators": "PROVED_BY_GRAM_REPRESENTATION",
            "q6_counts_and_twin_quotient": "EXACT_COMBINATORIAL_CERTIFICATE",
            "physical_jitterbug_state_map": "OPEN",
            "connection_and_holonomy_compatibility": "OPEN",
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
