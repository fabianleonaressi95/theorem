#!/usr/bin/env python3
"""T323 exact symbolic finite-motion certificate for Stachel's M_T branch.

The regular physical interval is 0 < r < 1/2.  Four tetrahedral face
planes carry two complementary equilateral panels each.  The 12 shared
edge-division points support the 24 revolute incidences (two panel axes
per DAP).  All calculations are exact SymPy algebra; no sampling.
"""
from __future__ import annotations

import itertools
import json

import sympy as sp

r = sp.symbols("r", real=True)
q = 3*r**2 - 3*r + 1
sqrt2, sqrt3 = sp.sqrt(2), sp.sqrt(3)

RAW = [
    sp.Matrix((1, 1, 1)),
    sp.Matrix((1, -1, -1)),
    sp.Matrix((-1, 1, -1)),
    sp.Matrix((-1, -1, 1)),
]


def simpvec(v):
    return sp.Matrix([sp.simplify(x) for x in v])


def zero(expr):
    return sp.simplify(sp.together(expr)) == 0


def oriented_faces(vertices):
    """Return outward-oriented tetrahedron face cycles, indexed by omission."""
    faces = []
    for omitted in range(4):
        ids = [i for i in range(4) if i != omitted]
        a, b, c = (vertices[i] for i in ids)
        signed = sp.simplify((b-a).cross(c-a).dot(vertices[omitted]))
        if signed.is_negative:
            ids[1], ids[2] = ids[2], ids[1]
        elif signed.is_positive:
            pass
        else:
            raise AssertionError("face orientation could not be decided exactly")
        faces.append((omitted, tuple(ids)))
    return faces


def panel_triangle(a, b, c, fraction):
    return [
        simpvec((1-fraction)*a + fraction*b),
        simpvec((1-fraction)*b + fraction*c),
        simpvec((1-fraction)*c + fraction*a),
    ]


def audit():
    # A regular tetrahedron of edge length L=1/sqrt(q(r)).
    vertices = [v/(2*sqrt2*sp.sqrt(q)) for v in RAW]
    faces = oriented_faces(vertices)
    assert len(faces) == 4

    panels = {}
    joint_records = {}
    panel_side_checks = 0
    panel_normal_checks = 0

    for omitted, ids in faces:
        a, b, c = (vertices[i] for i in ids)
        outward = simpvec(RAW[omitted]/sqrt3)
        for tag, fraction, normal_sign in (
            ("plus", r, 1),
            ("minus", 1-r, -1),
        ):
            tri = panel_triangle(a, b, c, fraction)
            cross = simpvec((tri[1]-tri[0]).cross(tri[2]-tri[0]))
            # Every panel is equilateral with side exactly one, so |cross|=sqrt(3)/2.
            assert zero(cross.dot(cross) - sp.Rational(3, 4))
            normal = simpvec(normal_sign * 2*cross/sqrt3)
            target_normal = simpvec(normal_sign*outward)
            assert all(zero(normal[i]-target_normal[i]) for i in range(3))
            panel_normal_checks += 1

            for i, j in ((0, 1), (1, 2), (2, 0)):
                assert zero((tri[i]-tri[j]).dot(tri[i]-tri[j])-1)
                panel_side_checks += 1

            panels[(omitted, tag)] = {
                "vertices": tri,
                "normal": normal,
                "centroid": simpvec(sum(tri, sp.zeros(3, 1))/3),
            }

            # Vertex k lies on directed tetrahedron edge ids[k] -> ids[k+1].
            # Convert its local fraction to the canonical lower-index endpoint.
            for k, point in enumerate(tri):
                i, j = ids[k], ids[(k+1) % 3]
                canonical_fraction = fraction if i < j else 1-fraction
                key = (tuple(sorted((i, j))), sp.simplify(canonical_fraction))
                joint_records.setdefault(key, []).append(
                    ((omitted, tag), k, point)
                )

    # Each of the six tetrahedron edges has two complementary hinge points.
    # Each point is shared by exactly one plus and one minus panel: 12 DAPs.
    assert len(joint_records) == 12
    joint_checks = 0
    joint_type_counts = {"plus_minus": 0}
    for key, records in joint_records.items():
        assert len(records) == 2, (key, len(records))
        (panel_a, _, point_a), (panel_b, _, point_b) = records
        assert panel_a[1] != panel_b[1]
        assert {panel_a[1], panel_b[1]} == {"plus", "minus"}
        assert all(zero(point_a[i]-point_b[i]) for i in range(3))
        na, nb = panels[panel_a]["normal"], panels[panel_b]["normal"]
        assert zero(na.dot(nb)-sp.Rational(1, 3))
        # Both revolute-axis lines pass through the same exact hinge point.
        joint_checks += 1
        joint_type_counts["plus_minus"] += 1

    # A panel centroid is independent of r and equals its tetrahedral face centroid.
    # The distance between two adjacent face centroids is L/3.
    c0 = panels[(0, "plus")]["centroid"]
    c1 = panels[(1, "plus")]["centroid"]
    centroid_distance_sq = sp.simplify((c0-c1).dot(c0-c1))
    assert zero(centroid_distance_sq - 1/(9*q))
    derivative = sp.simplify(sp.diff(centroid_distance_sq, r))
    assert derivative != 0
    assert zero(centroid_distance_sq.subs(r, 0) - sp.Rational(1, 9))
    assert zero(centroid_distance_sq.subs(r, sp.Rational(1, 2)) - sp.Rational(4, 9))

    return {
        "status": "PASS",
        "label": "EXACT_CERTIFICATE",
        "parameter_domain": "0 < r < 1/2 (regular physical M_T branch)",
        "limiting_endpoints": {
            "r=0": "twofold-covered tetrahedral limit",
            "r=1/2": "octahedral limit with four face planes doubly covered",
        },
        "bodies": {
            "triangular_panels": 8,
            "binary_DAP_sectors": 12,
            "total": 20,
        },
        "joints": {"revolute": 24, "DAP_intersections": 12},
        "exact_checks": {
            "panel_unit_edges": panel_side_checks,
            "oriented_panel_normals": panel_normal_checks,
            "shared_hinge_points": joint_checks,
            "all_symbolic_residuals": "exactly zero",
        },
        "identities": {
            "tetrahedron_edge_length": "1/sqrt(3*r^2-3*r+1)",
            "unit_panel_side_squared": "1",
            "outward_face_normal_omitting_vertex_i": "RAW[i]/sqrt(3)",
            "oriented_DAP_axis_dot_product": "+1/3",
            "acute_unoriented_DAP_axis_angle": "arccos(1/3)",
            "adjacent_panel_centroid_distance_squared": "1/(9*(3*r^2-3*r+1))",
        },
        "nontriviality": (
            "The adjacent panel-centroid distance squared changes from 1/9 "
            "at r=0 to 4/9 at r=1/2; hence the family is not a global SE(3) motion."
        ),
        "conclusion": (
            "The Stachel M_T construction is an exact nonconstant one-parameter "
            "finite configuration family of the ideal 20-body/24-revolute linkage "
            "throughout 0<r<1/2."
        ),
        "scope": (
            "Exact finite mobility of the ideal M_T branch. This does not identify "
            "M_T with M_O, does not classify the full configuration space, and "
            "does not validate CAD tolerances, collisions, actuation, loads, or dynamics."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
