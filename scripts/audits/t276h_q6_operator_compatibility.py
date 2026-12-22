#!/usr/bin/env python3
"""Exact obstruction audit for Q6 operator compatibility of the T276-G maps.

The T276-G maps are A4-module intertwiners for the diagonal linear A4 action
on F2^3 x F2^3. This script checks whether their images are invariant under
the standard six-dimensional Hamming-cube Laplacian and complement involution.
It also tests whether that A4 action is an automorphism action of the cube.
"""
from __future__ import annotations

import json
from scripts.audits.t276g_a4_intertwiner import (
    find_a4_in_gl32, build_a4_isomorphism, q6_action, q6_orbit,
    left_cosets_a5, a5_group, construct_orbit_intertwiner,
)


def hamming_neighbors(q):
    return [q ^ (1 << bit) for bit in range(6)]


def adjacency_preservation_count(h):
    perm = [q6_action(h, q) for q in range(64)]
    return sum(
        ((u ^ v).bit_count() == 1) !=
        ((perm[u] ^ perm[v]).bit_count() == 1)
        for u in range(64) for v in range(64)
    )


def audit():
    x, y, h_gl = find_a4_in_gl32()
    matrix_to_perm, h5 = build_a4_isomorphism(x, y, h_gl)
    a5 = a5_group()
    cosets = left_cosets_a5(h5, a5)

    seed = next(q for q in range(64) if len(q6_orbit(h_gl, q)) == 12)
    orbit = q6_orbit(h_gl, seed)
    complement = {63 - q for q in orbit}
    internal_edges = [
        (q, r) for q in sorted(orbit) for r in hamming_neighbors(q)
        if r in orbit and q < r
    ]
    directed_cut = [
        (q, r) for q in orbit for r in hamming_neighbors(q)
        if r not in orbit
    ]

    # Since every M_i has image exactly span{e_q : q in orbit}, any M_i B
    # (for any 60x60 source operator B) remains supported on orbit.
    # L_Q M_i has six nonzero off-orbit entries per column because there
    # are no internal Hamming edges in orbit.
    map_summaries = []
    for index, (rep, coset) in enumerate(cosets):
        entries = construct_orbit_intertwiner(h_gl, matrix_to_perm, seed, rep)
        assert len(entries) == 12
        rows = {q for q, _ in entries}
        assert rows == orbit
        outside_laplacian_nonzeros = sum(
            1 for q, _ in entries for r in hamming_neighbors(q)
            if r not in rows
        )
        assert outside_laplacian_nonzeros == 72
        assert complement.isdisjoint(rows)
        map_summaries.append({
            "map_index": index,
            "rank_over_Q": 12,
            "support_rows": 12,
            "LQ_times_M_off_support_nonzeros": outside_laplacian_nonzeros,
            "complement_times_M_support_rows": 12,
            "complement_support_disjoint_from_M": True,
            "no_intertwiner_with_any_source_60x60_operator": True,
        })

    violations = [
        {"matrix": list(h), "ordered_pair_adjacency_mismatches":
         adjacency_preservation_count(h)}
        for h in sorted(h_gl)
        if adjacency_preservation_count(h) != 0
    ]
    first_counterexample = None
    for h in sorted(h_gl):
        for q in range(64):
            for r in hamming_neighbors(q):
                q2, r2 = q6_action(h, q), q6_action(h, r)
                if (q2 ^ r2).bit_count() != 1:
                    first_counterexample = {
                        "group_element": list(h),
                        "original_edge": [q, r],
                        "image_pair": [q2, r2],
                        "image_hamming_distance": (q2 ^ r2).bit_count(),
                    }
                    break
            if first_counterexample:
                break
        if first_counterexample:
            break

    assert len(orbit) == 12
    assert len(complement) == 12
    assert complement.isdisjoint(orbit)
    assert len(internal_edges) == 0
    assert len(directed_cut) == 72
    assert len(violations) > 0
    assert first_counterexample is not None

    return {
        "status": "PASS_T276H_EXACT_OPERATOR_OBSTRUCTION",
        "Q6": {
            "vertices": 64,
            "laplacian": "L_Q = 6 I - A_Hamming",
            "A4_regular_orbit_seed": seed,
            "A4_orbit": sorted(orbit),
            "A4_orbit_size": len(orbit),
            "internal_hamming_edges": len(internal_edges),
            "directed_hamming_cut_edges": len(directed_cut),
            "complement_orbit": sorted(complement),
            "complement_intersection_size": len(orbit & complement),
        },
        "A4_action": {
            "order": len(h_gl),
            "elements_failing_hamming_adjacency_preservation": len(violations),
            "total_elements": len(h_gl),
            "first_counterexample": first_counterexample,
            "consequence": "the diagonal GL(3,2) action is not an action by Q6 cube automorphisms",
        },
        "intertwiner_obstructions": {
            "maps_checked": len(map_summaries),
            "per_map": map_summaries,
            "laplacian_reason": (
                "image(M_i) is supported on a 12-state independent set; "
                "L_Q M_i has 72 nonzero entries outside that support, whereas "
                "M_i B is supported there for every 60x60 matrix B"
            ),
            "complement_reason": (
                "complement sends the 12-state image support to a disjoint "
                "12-state set; M_i B remains supported on the original set "
                "for every 60x60 matrix B"
            ),
            "therefore": (
                "No source-side 60x60 operator B can make L_Q M_i = M_i B "
                "or C_Q M_i = M_i B for these five T276-G maps."
            ),
        },
        "epistemic": {
            "orbit_and_cut_counts": "EXACT_CERTIFICATE",
            "non_cube_automorphism_action": "EXACT_CERTIFICATE",
            "failure_of_laplacian_intertwining_for_current_maps": "EXACT_CERTIFICATE",
            "failure_of_complement_intertwining_for_current_maps": "EXACT_CERTIFICATE",
            "alternative_A4_embedding_in_B6_or_larger_support_intertwiner": "OPEN",
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
