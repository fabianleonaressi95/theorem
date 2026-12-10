#!/usr/bin/env python3
"""Boundary-core derived-neighbourhood lemma for the Q6 Track B filtration.

The Q6 boundary face poset is P_boundary = {mixed ambient faces}.
For a prefix W, Q_W consists of mixed faces whose republic vertices all
belong to W. K_W = Delta(Q_W) is therefore a full subcomplex of
L = Delta(P_boundary), and Q_W is nested with W.

The construction D_W = union_{F in K_W} closed_star_{sd L}(b_F)
is the standard closed derived neighbourhood of K_W in sd L.
This script checks the key star-separation lemma on the smallest local
model exhibiting the obstruction in the current boundary trace. It does
NOT identify D_W with the existing trace N_W U intersect boundary(U).
That realization/collar modification remains a separate open obligation.
"""
from itertools import combinations


def nonempty_chains(elements, less_equal):
    """All nonempty chains in a finite poset, represented as frozensets."""
    ordered = list(elements)
    out = set()
    for size in range(1, len(ordered) + 1):
        for subset in combinations(ordered, size):
            if all(less_equal(a, b) or less_equal(b, a)
                   for a, b in combinations(subset, 2)):
                out.add(frozenset(subset))
    return out


def comparable(a, b):
    return a <= b or b <= a


def boundary_posets(prefix):
    """Mixed faces of a 3-simplex with republic vertices a,b,c and x external."""
    republic = frozenset(("a", "b", "c"))
    external = frozenset(("x",))
    all_vertices = republic | external
    p_boundary = {
        frozenset(s)
        for size in range(1, len(all_vertices) + 1)
        for s in combinations(all_vertices, size)
        if set(s) & republic and set(s) & external
    }
    q_prefix = {
        face for face in p_boundary
        if (set(face) & republic) and (set(face) & republic) <= set(prefix)
    }
    return p_boundary, q_prefix


def check_barycentric_star_separation(p_boundary, q_prefix):
    """In sd(Delta(P)), nonadjacent sdK vertices have star intersection in sdK."""
    less_equal = lambda a, b: a <= b
    l_faces = nonempty_chains(p_boundary, less_equal)
    k_faces = nonempty_chains(q_prefix, less_equal)

    checked_pairs = 0
    common_star_vertices = 0
    for f, g in combinations(k_faces, 2):
        if comparable(f, g):
            continue  # adjacent vertices of sd(K)
        checked_pairs += 1
        for h in l_faces:
            if comparable(h, f) and comparable(h, g):
                common_star_vertices += 1
                assert h in k_faces, (
                    "A common vertex of the two closed stars escaped sd(K)",
                    f, g, h,
                )
    return {
        "sdK_vertices": len(k_faces),
        "nonadjacent_pairs_checked": checked_pairs,
        "common_star_vertices_checked": common_star_vertices,
        "all_nonadjacent_star_intersections_inside_sdK": True,
    }


def check_original_obstruction(p_boundary, q_prefix):
    """The unsplit order complex has the known outside-core common coface."""
    q_a = frozenset(("a", "x"))
    q_b = frozenset(("b", "x"))
    outside = frozenset(("a", "b", "c", "x"))
    assert q_a in q_prefix and q_b in q_prefix
    assert outside in p_boundary and outside not in q_prefix
    assert q_a <= outside and q_b <= outside
    return True


def build_report():
    previous = set()
    rows = []
    for prefix in (("a",), ("a", "b"), ("a", "b", "c")):
        p_boundary, q_prefix = boundary_posets(prefix)
        assert previous <= q_prefix
        previous = q_prefix
        check = check_barycentric_star_separation(p_boundary, q_prefix)
        rows.append({
            "prefix": list(prefix),
            "P_boundary_faces": len(p_boundary),
            "Q_prefix_faces": len(q_prefix),
            **check,
        })

    p_boundary, q_prefix = boundary_posets(("a", "b"))
    obstruction = check_original_obstruction(p_boundary, q_prefix)
    return {
        "status": "EXACT_LOCAL_MODEL_PASS_BOUNDARY_DERIVED_STAR_SEPARATION",
        "original_boundary_star_obstruction_reproduced": obstruction,
        "prefixes_checked": rows,
        "general_lemma": (
            "For K full in L, in sd(L), closed stars of nonadjacent vertices "
            "of sd(K) intersect only in sd(K)."
        ),
        "q6_scope": (
            "For Q_W = {mixed faces sigma: sigma intersect Gamma is nonempty "
            "and contained in W}, K_W=Delta(Q_W) is a full subcomplex of "
            "L=Delta(P_boundary). The derived neighbourhood D_W in sd(L) "
            "is a regular neighbourhood of K_W and is nested in W."
        ),
        "not_certified": (
            "D_W is not identified with the existing trace N_W U intersect "
            "boundary(U); a compatible collar/metro modification is still open."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(build_report(), indent=2))
    print("Q6 BOUNDARY DERIVED-NEIGHBOURHOOD LOCAL MODEL: PASS")
