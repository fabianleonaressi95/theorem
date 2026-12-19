#!/usr/bin/env python3
"""Exact local normal-slice linking audit for the T251 defect.

The simplicial link models the normal sphere. The chain intersection is
taken with a sufficiently small PL normal sphere at an interior point of e,
so only cofaces of e contribute. Topological meridian consequences are
reported separately from the finite incidence certificate.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_mobius_permutohedral_bridge import audit as audit_t247

SELECTED_EDGE = (1, 3)  # {0} < {0,1}


def strict_chains(vertices, length):
    result = []

    def extend(prefix):
        if len(prefix) == length:
            result.append(tuple(prefix))
            return
        lower = prefix[-1] if prefix else 0
        for upper in vertices:
            if upper > lower and (lower & upper) == lower:
                extend(prefix + [upper])

    extend([])
    return result


def audit():
    t247 = audit_t247()
    t117 = t247["T117_cycle_embedding"]
    flags = t117["filling_chain_flags"]
    filling = [
        tuple(sum(1 << atom for atom in rank) for rank in flag)
        for flag in flags
    ]

    # Reconstruct the subdivided Z12 boundary from the documented face cycle.
    face_cycle = (0, 1, 2, 5, 4, 3)
    axis = {face: i for i, face in enumerate(face_cycle)}
    cycle_edges = []
    for k, face in enumerate(face_cycle):
        nxt = face_cycle[(k + 1) % len(face_cycle)]
        a, b = 1 << axis[face], 1 << axis[nxt]
        pair = a | b
        cycle_edges.extend(((a, pair), (b, pair)))

    # Verify the full chain equation ∂C24 = Z12, not just the selected edge.
    boundary = Counter()
    for a, b, c in filling:
        boundary[tuple(sorted((a, b)))] += 1
        boundary[tuple(sorted((a, c)))] += 1
        boundary[tuple(sorted((b, c)))] += 1
    boundary_mod2 = {edge for edge, count in boundary.items() if count % 2}
    assert boundary_mod2 == set(cycle_edges)
    assert len(filling) == 24 and len(cycle_edges) == 12

    a, b = SELECTED_EDGE
    assert SELECTED_EDGE in cycle_edges
    assert (a & b) == a and a.bit_count() == 1 and b.bit_count() == 2

    # In a simplicial complex, link(e) consists of simplices disjoint from e
    # whose union with e is a simplex. For this chain in B6 it is Δ(B4°).
    link_vertices = [
        mask for mask in range(1, 63)
        if mask != b and (mask & b) == b
    ]
    # The condition above is exactly the strict upper interval (b, [6]).
    link_edges = strict_chains(link_vertices, 2)
    link_triangles = strict_chains(link_vertices, 3)
    f_vector = (len(link_vertices), len(link_edges), len(link_triangles))
    euler = f_vector[0] - f_vector[1] + f_vector[2]
    assert f_vector == (14, 36, 24) and euler == 2

    # Each 2-simplex of C24 containing e meets a sufficiently small
    # transverse normal sphere once. Its opposite vertex records the
    # corresponding direction in the abstract simplicial link. Simplices
    # not containing e miss a sufficiently small ball around an interior
    # point of e; the link vertices are direction labels, not literal
    # intersection points in the unperturbed global realization.
    incident = [tri for tri in filling if a in tri and b in tri]
    intersection_points = [next(v for v in tri if v not in (a, b))
                           for tri in incident]
    assert all(v in link_vertices for v in intersection_points)
    intersection_chain_mod2 = Counter(intersection_points)
    intersection_support = sorted(
        v for v, count in intersection_chain_mod2.items() if count % 2
    )
    intersection_number_mod2 = len(intersection_support) % 2
    assert len(incident) == 1
    assert intersection_support == [7]
    assert intersection_number_mod2 == 1

    # The link is vertex-disjoint from Z12; no point of the boundary cycle
    # lies on the normal sphere.
    cycle_vertices = {v for edge in cycle_edges for v in edge}
    assert not (cycle_vertices & set(link_vertices))

    # A local coefficient system with meridian monodromy -1 evaluates to -1
    # on Z12 precisely when its mod-2 linking number with D is odd.
    return {
        "status": "EXACT_CERTIFICATE",
        "ambient": {
            "complex": "Delta(B6 proper part), barycentric subdivision of boundary of 5-simplex",
            "homotopy_type": "S4",
            "filling_chain_triangles": len(filling),
            "cycle_boundary_edges": len(cycle_edges),
            "full_boundary_equation_verified_over_GF2": True
        },
        "normal_link": {
            "selected_edge_masks": list(SELECTED_EDGE),
            "selected_edge": "{0} < {0,1}",
            "link_poset": "strict upper interval ({0,1}, [6])",
            "link_f_vector": list(f_vector),
            "link_euler_characteristic": euler,
            "link_is_order_complex_of_B4_proper_part": True,
            "link_PL_type": "S2",
            "link_vertex_disjoint_from_Z12": True
        },
        "chain_level_intersection": {
            "C24_simplices_containing_selected_edge": len(incident),
            "normal_link_direction_vertices_with_multiplicity": intersection_points,
            "normal_link_direction_support_masks_mod2": intersection_support,
            "transverse_normal_slice_intersection_number_mod2": intersection_number_mod2,
            "linking_number_Z12_D_mod2": intersection_number_mod2,
            "intersection_formula": "lk(Z12,D_p) = C24 · D_p mod 2; in a sufficiently small transverse normal slice, only 2-simplices containing e meet the sphere",
            "boundary_edge_coefficient_mod2": 1
        },
        "topological_deduction": {
            "D": "standard PL normal-link S2 in S4",
            "complement_fundamental_group": "Z",
            "meridian_generator_sign": -1,
            "restricted_holonomy_on_Z12": -1,
            "associated_double_cover_restriction": "connected 24-cycle",
            "basis": "unknotted S2 complement theorem and mod-2 linking/meridian correspondence"
        },
        "scope": {
            "exact_finite": [
                "the complete boundary equation ∂C24=Z12 is recomputed",
                "the selected edge link has exact f-vector (14,36,24)",
                "the transverse local normal-slice intersection C24·D_p is one point modulo two",
                "the linking parity is one"
            ],
            "topological_deductions": [
                "the standard unknotted S2 complement has fundamental group Z",
                "the meridian sign character restricts to -1 holonomy on Z12"
            ],
            "not_claimed": [
                "the full T248 curvature support is concentrated on D",
                "the local normal-link representative is S6-invariant",
                "an identification with a string-theory crosscap or Sagnotti cancellation condition"
            ]
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
