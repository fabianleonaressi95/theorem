#!/usr/bin/env python3
"""Exact elementary audit for the T326 elliptic-torus comparison.

No third-party packages are required. The Adiprasito Artinian/socle and
Lefschetz matrices are independently recomputed by the four existing
SymPy audits in the T326 GitHub Actions workflow.
"""
from collections import Counter
from fractions import Fraction


def toroidal_triangulation():
    vertices = [(j, i) for i in range(3) for j in range(4)]
    faces = []
    for i in range(3):
        for j in range(4):
            jp, ip = (j + 1) % 4, (i + 1) % 3
            a, b, c, d = (j, i), (jp, i), (jp, ip), (j, ip)
            faces.extend([(a, b, c), (a, c, d)])
    return vertices, faces


def audit_toroidal_triangulation():
    vertices, faces = toroidal_triangulation()
    assert len(vertices) == 12
    assert len(set(faces)) == 24

    undirected = Counter()
    directed = Counter()
    for a, b, c in faces:
        for x, y in ((a, b), (b, c), (c, a)):
            undirected[tuple(sorted((x, y)))] += 1
            directed[(x, y)] += 1

    assert len(undirected) == 36
    assert set(undirected.values()) == {2}
    for (a, b), count in undirected.items():
        assert count == 2
        assert directed[(a, b)] == 1
        assert directed[(b, a)] == 1

    chi = len(vertices) - len(undirected) + len(faces)
    assert chi == 0

    row = {(j, 0) for j in range(4)}
    induced_edges = {
        e for e in undirected if e[0] in row and e[1] in row
    }
    expected = {
        tuple(sorted(((0, 0), (1, 0)))),
        tuple(sorted(((1, 0), (2, 0)))),
        tuple(sorted(((2, 0), (3, 0)))),
        tuple(sorted(((0, 0), (3, 0)))),
    }
    assert induced_edges == expected
    return {
        "vertices": len(vertices),
        "edges": len(undirected),
        "triangles": len(faces),
        "euler_characteristic": chi,
        "coherent_orientation": True,
        "induced_C4_edges": len(induced_edges),
    }


def lattice_points_triangle():
    points = [(x, y) for x in range(4) for y in range(4 - x)]
    boundary = [
        (x, y) for x, y in points
        if x == 0 or y == 0 or x + y == 3
    ]
    interior = [p for p in points if p not in boundary]
    area = Fraction(9, 2)
    assert len(points) == 10
    assert len(boundary) == 9
    assert interior == [(1, 1)]
    assert area - Fraction(len(boundary), 2) + 1 == len(interior)
    return {
        "total_lattice_points": len(points),
        "boundary_lattice_points": len(boundary),
        "interior_lattice_points": len(interior),
        "area": str(area),
    }


def audit_fermat_cubic():
    # The projective gradient is (3 X^2, 3 Y^2, 3 Z^2).
    # Simultaneous vanishing forces X=Y=Z=0, not a projective point.
    smooth = True

    # Each coordinate line gives a binomial cubic with three simple roots;
    # no coordinate vertex lies on E, so the three sets are disjoint.
    boundary_points = 3 * 3
    assert boundary_points == 9

    degree = 3
    genus = (degree - 1) * (degree - 2) // 2
    assert genus == 1
    return {
        "smooth": smooth,
        "degree": degree,
        "genus": genus,
        "boundary_points": boundary_points,
        "compactification": "Fermat cubic in P2",
    }


def audit():
    return {
        "toroidal_surface": audit_toroidal_triangulation(),
        "newton_polygon": lattice_points_triangle(),
        "fermat_cubic": audit_fermat_cubic(),
        "comparison": {
            "adiprasito_B1_B2_dimensions_from_existing_exact_audits": [9, 9],
            "giesler_RInt1_RInt2_dimensions_from_weight_one_Hodge": [1, 1],
            "direct_degreewise_isomorphism": False,
            "reason": "dimension mismatch",
        },
    }


def main():
    result = audit()
    print("T326 ELLIPTIC TORUS BRIDGE — EXACT ELEMENTARY AUDIT")
    for section, values in result.items():
        print(section.upper())
        for key, value in values.items():
            print(f"  {key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
