#!/usr/bin/env python3
"""Exact S6 transport/stabilizer audit for the T252 Möbius meridian family.

Finite claims are computed from the T247 cycle/filling and the natural
coordinate-permutation action on the proper-part Boolean order complex.
Topological transport of the sign character is stated separately.
"""
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_mobius_permutohedral_bridge import audit as audit_t247

N = 6
FACE_CYCLE = (0, 1, 2, 5, 4, 3)
SELECTED_EDGE = (1, 3)  # {0} < {0,1}


def image_mask(mask, permutation):
    return sum(1 << permutation[i] for i in range(N) if mask & (1 << i))


def image_edge(edge, permutation):
    return tuple(sorted(image_mask(v, permutation) for v in edge))


def stabilizer(objects, permutations, action):
    target = set(objects)
    return [p for p in permutations if {action(x, p) for x in target} == target]


def audit():
    source = audit_t247()["T117_cycle_embedding"]
    flags = [
        tuple(sum(1 << atom for atom in rank) for rank in flag)
        for flag in source["filling_chain_flags"]
    ]
    assert len(flags) == 24

    axis = {face: i for i, face in enumerate(FACE_CYCLE)}
    cycle_edges = set()
    for k, face in enumerate(FACE_CYCLE):
        nxt = FACE_CYCLE[(k + 1) % len(FACE_CYCLE)]
        a, b = 1 << axis[face], 1 << axis[nxt]
        pair = a | b
        cycle_edges.add((a, pair))
        cycle_edges.add((b, pair))
    assert len(cycle_edges) == 12 and SELECTED_EDGE in cycle_edges

    # Full chain incidence: every subdivided boundary edge has odd
    # coefficient in ∂C24, hence every local normal meridian links Z12 oddly.
    incidence = Counter()
    for tri in flags:
        for edge in itertools.combinations(tri, 2):
            incidence[tuple(sorted(edge))] += 1
    edge_incidence = {edge: incidence[edge] for edge in cycle_edges}
    assert all(count % 2 == 1 for count in edge_incidence.values())

    permutations = list(itertools.permutations(range(N)))
    cycle_stab = stabilizer(
        cycle_edges, permutations,
        lambda e, p: image_edge(e, p)
    )
    selected_stab = [
        p for p in permutations if image_edge(SELECTED_EDGE, p) == SELECTED_EDGE
    ]
    selected_orbit = {
        image_edge(SELECTED_EDGE, p) for p in permutations
    }
    cycle_edge_orbit = {
        image_edge(edge, p) for edge in cycle_edges for p in cycle_stab
    }
    intersection_stab = [
        p for p in cycle_stab if image_edge(SELECTED_EDGE, p) == SELECTED_EDGE
    ]

    assert len(permutations) == 720
    assert len(cycle_stab) == 12
    assert len(selected_stab) == 24
    assert len(selected_orbit) == 30
    assert len(cycle_edge_orbit) == 12
    assert len(intersection_stab) == 1

    # The cycle stabilizer acts transitively on its 12 subdivided edges.
    # Since its order is 12 and the edge stabilizer is trivial, this is a
    # regular action. This is the concrete D12 transport of the local defect.
    transported = {image_edge(SELECTED_EDGE, p) for p in cycle_stab}
    assert transported == cycle_edges

    # The stabilizer of the chosen filling is not the cycle stabilizer:
    # T249's filling stabilizer has order 2, so no D12-invariant filling
    # selection is being asserted here.
    filling_stab = stabilizer(
        flags, permutations,
        lambda tri, p: tuple(sorted(image_mask(v, p) for v in tri))
    )
    assert len(filling_stab) == 2

    return {
        "status": "EXACT_CERTIFICATE",
        "ambient_action": {
            "group": "S6",
            "order": len(permutations),
            "action": "coordinate permutations on Boolean subsets and chains"
        },
        "cycle": {
            "object": "T117 subdivided six-cycle Z12",
            "subdivided_edges": len(cycle_edges),
            "stabilizer_order_in_S6": len(cycle_stab),
            "stabilizer_identification": "D12, the dihedral automorphism group of the six-cycle",
            "S6_orbit_size": len(permutations) // len(cycle_stab),
            "D12_transitive_on_12_subdivided_edges": transported == cycle_edges
        },
        "selected_meridian": {
            "edge": "{0} < {0,1}",
            "S6_stabilizer_order": len(selected_stab),
            "S6_orbit_size": len(selected_orbit),
            "S6_orbit_description": "all 30 rank-preserving incidences {i} < {i,j}, i != j",
            "cycle_stabilizer_edge_stabilizer_order": len(intersection_stab),
            "D12_orbit_size_on_selected_cycle_edge": len(transported),
            "action_on_cycle_edges": "regular and transitive"
        },
        "chain_pairing": {
            "C24_triangles": len(flags),
            "boundary_edge_incidence_counts": [
                {"edge_masks": list(edge), "incident_triangles": edge_incidence[edge],
                 "coefficient_mod2": edge_incidence[edge] % 2}
                for edge in sorted(cycle_edges)
            ],
            "all_12_local_linking_parities_odd": True
        },
        "filling_symmetry": {
            "chosen_C24_stabilizer_order_in_S6": len(filling_stab),
            "D12_preserves_chosen_filling": set(cycle_stab).issubset(set(filling_stab)),
            "interpretation": "the meridian family transports over D12, but the fixed filling C24 is not D12-invariant"
        },
        "equivariance": {
            "full_S6": "transports the selected local meridian to its 30-element orbit; it does not preserve the fixed Z12 or fixed D_p",
            "cycle_stabilizer_D12": "transports the local meridian through all 12 normal-slice defects along Z12",
            "local_system": "the sign character meridian -> -1 is preserved under transport",
            "fixed_defect_invariant_under_full_S6": False,
            "fixed_defect_invariant_under_D12": False,
            "equivariant_family_exists_at_finite_incidence_level": True
        },
        "scope": {
            "exact_finite": [
                "S6 has order 720",
                "the Z12 stabilizer has order 12 and is D12",
                "the selected rank-preserving edge has S6 stabilizer order 24 and orbit size 30",
                "the D12 action on the 12 subdivided cycle edges is regular",
                "all 12 boundary edges have odd incidence in C24",
                "the selected filling has stabilizer order 2"
            ],
            "topological_transport": [
                "coordinate permutations carry each local normal-link sphere and its meridian character to the corresponding image",
                "the transported sign character still sends the meridian generator to -1"
            ],
            "open": [
                "a D12-equivariant choice of filling chains with compatible curvature representatives",
                "a globally S6-invariant defect sphere or a single S6-invariant complement",
                "a geometric/physical realization of the transported family"
            ]
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
