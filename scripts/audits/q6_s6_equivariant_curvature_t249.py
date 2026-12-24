#!/usr/bin/env python3
"""Exact symmetry audit for the T248 curvature representative.

The audit separates the full S6 action, the stabilizers of the T117
boundary cycle, the chosen C24 filling, and the T248 curvature support.
"""
import itertools
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_mobius_permutohedral_bridge import audit as audit_t247
from scripts.audits.q6_mobius_curvature_cover_t248 import audit as audit_t248

N = 6


def image_mask(mask, permutation):
    return sum(1 << permutation[i] for i in range(N) if mask & (1 << i))


def image_flag(flag, permutation):
    return tuple(image_mask(mask, permutation) for mask in flag)


def stabilizer(subset, permutations, action):
    target = set(subset)
    return [p for p in permutations if {action(x, p) for x in target} == target]


def audit():
    t247 = audit_t247()
    t248 = audit_t248()
    raw_flags = t247["T117_cycle_embedding"]["filling_chain_flags"]
    flags = []
    for flag in raw_flags:
        masks = tuple(sum(1 << x for x in subset) for subset in flag)
        flags.append(masks)
    assert len(flags) == 24
    assert all(tuple(mask.bit_count() for mask in f) == (1, 2, 3) for f in flags)

    # Boundary of C24 over F2: the embedded subdivided T117 cycle.
    edge_counts = Counter()
    for a, b, c in flags:
        for edge in ((a, b), (a, c), (b, c)):
            edge_counts[tuple(sorted(edge))] += 1
    boundary = {e for e, count in edge_counts.items() if count % 2}
    assert len(boundary) == 12

    permutations = list(itertools.permutations(range(N)))
    flag_stab = stabilizer(flags, permutations, image_flag)
    boundary_stab = stabilizer(
        boundary, permutations,
        lambda e, p: tuple(sorted((image_mask(e[0], p), image_mask(e[1], p))))
    )

    # Reconstruct the exact support reported by T248.
    support = {
        tuple(triangle)
        for triangle in t248["curvature_model"]["support_triangle_masks"]
    }
    support_stab = stabilizer(support, permutations, image_flag)
    assert len(support) == t248["curvature_model"]["negative_triangles"] == 14

    # An S6-invariant 2-cochain is constant on the unique orbit of
    # flags with rank pattern (1,2,3). C24 contains 24 such flags,
    # hence its mod-2 pairing with every invariant 2-cochain is zero.
    rank_pattern_counts = Counter(
        tuple(mask.bit_count() for mask in flag) for flag in flags
    )
    invariant_pairing_coefficient = len(flags) % 2
    assert rank_pattern_counts == {(1, 2, 3): 24}
    assert invariant_pairing_coefficient == 0

    # The T248 representative itself has odd pairing, so it cannot be
    # fully S6-invariant. Its support has a nontrivial, proper stabilizer.
    assert t248["curvature_model"]["curvature_pairing_with_filling_mod2"] == 1
    assert len(flag_stab) == 2
    assert len(boundary_stab) == 12
    assert len(support_stab) == 24
    assert len(support_stab) < len(permutations)

    return {
        "status": "EXACT_CERTIFICATE",
        "ambient_action": {"group": "S6", "order": len(permutations)},
        "T117_boundary_cycle": {
            "edges": len(boundary),
            "stabilizer_order": len(boundary_stab),
            "stabilizer_description": "dihedral symmetry group of the six-step cycle (order 12)"
        },
        "chosen_filling_C24": {
            "triangles": len(flags),
            "rank_pattern_counts": {"1<2<3": 24},
            "stabilizer_order": len(flag_stab),
            "orbit_size_under_S6": len(permutations) // len(flag_stab)
        },
        "full_S6_equivariance_obstruction": {
            "invariant_2_cochain_pairing_with_C24_mod2": invariant_pairing_coefficient,
            "required_T248_pairing_mod2": 1,
            "conclusion": "no S6-invariant curvature 2-cochain can realize the odd T248 Stokes pairing on this fixed C24"
        },
        "T248_curvature_support": {
            "negative_triangles": len(support),
            "stabilizer_order": len(support_stab),
            "orbit_size_under_S6": len(permutations) // len(support_stab),
            "fully_S6_invariant": len(support_stab) == len(permutations)
        },
        "extended_jitterbug": {
            "known_sequence": [
                "Octahedron", "Icosahedron", "Cuboctahedron",
                "Snub Cube", "Rhombic Cuboctahedron"
            ],
            "combinatorial_conclusion": "the fixed C24 filling breaks the full S6 symmetry; any geometric realization must encode this symmetry reduction or move the filling within an S6 orbit",
            "coordinate_level_realization": False,
            "status": "OPEN"
        },
        "scope": {
            "proved": [
                "no fully S6-invariant 2-cochain has odd pairing with the fixed C24 filling",
                "the T117 boundary cycle has stabilizer order 12 in S6",
                "the selected C24 filling has stabilizer order 2 in S6",
                "the explicit T248 curvature support has stabilizer order 24 in S6"
            ],
            "open": [
                "identify the abstract isomorphism type of the order-24 support stabilizer",
                "construct an S6-equivariant family of fillings and curvature representatives",
                "construct coordinate maps for the Extended Jitterbug sequence and compare induced actions",
                "optimize curvature support under a prescribed subgroup action"
            ]
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
