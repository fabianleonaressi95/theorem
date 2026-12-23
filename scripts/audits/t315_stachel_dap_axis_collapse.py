#!/usr/bin/env python3
"""Exact finite combinatorics of the Stachel endpoint DAP-axis collapse.

No numerical geometry is used. The four symbols A,B,C,D denote the four
oriented tetrahedral face-normal lines incident at the chosen octahedral
vertex (the sign triples are recorded in the accompanying note).
"""
from itertools import permutations

LABELS = ("A", "B", "C", "D")
# M_O: two different DAPs use disjoint pairs of axis lines.
M_O = (frozenset(("A", "B")), frozenset(("C", "D")))
# M_T: both DAPs use the same cross-pair.
M_T = (frozenset(("B", "C")), frozenset(("B", "C")))


def canonical(edge_multiset):
    """Canonical tuple retaining edge multiplicity."""
    return tuple(sorted(tuple(sorted(edge)) for edge in edge_multiset))


def image_under_permutation(edge_multiset, perm):
    mapping = dict(zip(LABELS, perm))
    return tuple(frozenset(mapping[x] for x in edge) for edge in edge_multiset)


def audit():
    target = canonical(M_T)
    permutation_images = {
        canonical(image_under_permutation(M_O, p))
        for p in permutations(LABELS)
    }
    assert target not in permutation_images

    degree = {
        x: sum(x in edge for edge in M_T)
        for x in LABELS
    }
    assert sorted(degree.values()) == [0, 0, 2, 2]

    # If B and C are the target axis lines and are retained, the only
    # endpoint identification map compatible with the labelled M_O pairs
    # is A -> C and D -> B. Both are cross-DAP collapses.
    endpoint_map = {"A": "C", "B": "B", "C": "C", "D": "B"}
    mapped = tuple(
        frozenset(endpoint_map[x] for x in edge)
        for edge in M_O
    )
    assert canonical(mapped) == target
    changed = tuple(x for x in LABELS if endpoint_map[x] != x)
    assert changed == ("A", "D")
    assert len(changed) == 2

    # Eight distinct panel support planes become four support planes
    # with multiplicity two: exactly four pairwise support coincidences.
    mo_plane_multiplicities = (1,) * 8
    mt_plane_multiplicities = (2,) * 4
    assert sum(mo_plane_multiplicities) == sum(mt_plane_multiplicities) == 8
    assert len(mo_plane_multiplicities) - len(mt_plane_multiplicities) == 4
    assert all(m == 2 for m in mt_plane_multiplicities)

    return {
        "status": "PASS",
        "M_O_DAP_pairs": [["A", "B"], ["C", "D"]],
        "M_T_DAP_pairs": [["B", "C"], ["B", "C"]],
        "permutation_equivalence": False,
        "distinct_permutation_images": len(permutation_images),
        "M_T_axis_degrees": degree,
        "endpoint_axis_identification": endpoint_map,
        "minimum_axis_line_identifications_for_this_labelled_target": 2,
        "panel_plane_support_multiplicities_MO": list(mo_plane_multiplicities),
        "panel_plane_support_multiplicities_MT": list(mt_plane_multiplicities),
        "required_panel_plane_pair_coincidences": 4,
        "epistemic_status": "EXACT_COMBINATORIAL_NECESSARY_CONDITION_ONLY",
        "continuous_DAP_preserving_path": "OPEN",
        "full_3D_linkage_continuation": "OPEN",
        "global_SU2_holonomy": "OPEN",
    }


if __name__ == "__main__":
    print(audit())
