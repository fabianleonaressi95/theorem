#!/usr/bin/env python3
"""Signed chain-map / meridional holonomy audit on the #1522 relative complex.

Uses the original #1522 boundary data: 62 relative vertices, 192 relative
edges (qubits), 240 relative faces. The target cycle is the logical-Z path.
A sign local system is a 1-cochain sigma on edges; holonomy -1 means
sigma(logical_Z)=1 in F2 while sigma is a cocycle (sum zero on every face).
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_antipodal_isometry import (
    EDGE_INDEX,
    RELATIVE_EDGES,
    RELATIVE_FACES,
    edge_incidence_rows,
    face_boundary_rows,
    gf2_rank,
    logical_operators,
    parity,
    solve_gf2,
)

N_EDGES = len(RELATIVE_EDGES)
N_FACES = len(RELATIVE_FACES)


def support(bits):
    return [i for i in range(N_EDGES) if (bits >> i) & 1]


def deck_on_edge(edge):
    # Complement x -> 1-x preserves the -1 axis and complements the 0/1 bits.
    return tuple(-1 if value == -1 else 1 - value for value in edge)


def edge_deck_pairs():
    seen = set()
    pairs = []
    for edge in RELATIVE_EDGES:
        image = deck_on_edge(edge)
        assert image in EDGE_INDEX
        i = EDGE_INDEX[edge]
        j = EDGE_INDEX[image]
        assert i != j
        if i not in seen and j not in seen:
            seen.add(i)
            seen.add(j)
            pairs.append((i, j))
    return pairs


def solve_sign_local_system(include_deck_invariance):
    hx_rows = edge_incidence_rows()
    hz_rows = face_boundary_rows()
    logical_x, logical_z = logical_operators()

    rows = list(hz_rows)
    rhs = [0] * len(rows)

    pair_rows = []
    if include_deck_invariance:
        for i, j in edge_deck_pairs():
            pair_rows.append((1 << i) | (1 << j))
        rows.extend(pair_rows)
        rhs.extend([0] * len(pair_rows))

    rows.append(logical_z)
    rhs.append(1)

    return solve_gf2(rows, rhs, N_EDGES)


def verify_sigma(sigma, hz_rows, logical_z, deck_pairs=None):
    assert all(parity(face & sigma) == 0 for face in hz_rows)
    assert parity(logical_z & sigma) == 1
    if deck_pairs is not None:
        for i, j in deck_pairs:
            assert ((sigma >> i) & 1) == ((sigma >> j) & 1)


def build_signed_chain_data(return_data=False):
    hx_rows = edge_incidence_rows()
    hz_rows = face_boundary_rows()
    logical_x, logical_z = logical_operators()
    deck_pairs = edge_deck_pairs()

    assert len(RELATIVE_EDGES) == 192
    assert len(RELATIVE_FACES) == 240
    assert gf2_rank(hx_rows) == 62
    assert gf2_rank(hz_rows) == 129
    assert gf2_rank(hz_rows + [logical_z]) == gf2_rank(hz_rows) + 1
    assert all(parity(row & logical_z) == 0 for row in hx_rows)
    assert parity(logical_x & logical_z) == 1
    assert logical_z.bit_count() == 6
    assert len(deck_pairs) == 96

    sigma = solve_sign_local_system(include_deck_invariance=False)
    verify_sigma(sigma, hz_rows, logical_z)

    deck_invariant = None
    deck_status = "OBSTRUCTED"
    try:
        deck_invariant = solve_sign_local_system(include_deck_invariance=True)
        verify_sigma(deck_invariant, hz_rows, logical_z, deck_pairs)
        deck_status = "FOUND"
    except ValueError:
        deck_status = "OBSTRUCTED"

    target_support = support(logical_z)
    sigma_support = support(sigma)
    deck_invariant_support = support(deck_invariant) if deck_invariant is not None else []

    data = {
        "certificate": "q6_signed_chain_map_meridional_holonomy",
        "reference_prs": [1522, 1591],
        "complex": {
            "relative_vertices": 62,
            "relative_edges_qubits": 192,
            "relative_faces": 240,
            "rank_HX": 62,
            "rank_HZ": 129,
            "k": 1,
            "boundary_matrices": "original_#1522_edge_incidence_and_face_boundary",
        },
        "target_cycle": {
            "name": "logical_Z_path",
            "support_edge_indices": target_support,
            "weight": logical_z.bit_count(),
            "in_ker_boundary1": True,
            "nontrivial_in_H1": True,
            "h1_rank_increase_when_added_to_face_span": 1,
        },
        "sign_local_system": {
            "definition": "sigma in C^1(edges;F2), cocycle if sum on every face =0",
            "holonomy_minus_one_criterion": "sigma(logical_Z)=1 in F2",
            "cocycle_verified_on_all_faces": True,
            "sigma_support_edge_indices": sigma_support,
            "sigma_weight": sigma.bit_count(),
            "meridional_holonomy": -1,
            "holonomy_is_coboundary_trivial": False,
        },
        "deck_exchange": {
            "edge_pairs": len(deck_pairs),
            "deck_is_involution_without_fixed_points": True,
            "deck_transpositions_on_edges": 96,
            "deck_invariant_sign_local_system": deck_status,
            "deck_invariant_sigma_support_edge_indices": deck_invariant_support,
            "note": (
                "Deck invariance requires sigma_e = sigma_{tau(e)} on all 96 "
                "complement edge pairs. If OBSTRUCTED, a holonomy -1 cocycle "
                "exists but not one invariant under the antipodal edge deck."
            ),
        },
        "chain_map_status": {
            "boundary_commutation": "N/A_COCYCLE_LEVEL_CERTIFICATE",
            "signed_transport": "CERTIFIED_AS_COCYCLE_WITH_HOLONOMY_MINUS_ONE",
            "deck_exchange_preserved": deck_status == "FOUND",
        },
        "four_control_audit": {
            "1_intertwining_VR_equals_Rcss_V": "CERTIFIED_IN_PR_1591",
            "2_monodromy_deck_exchange": "CERTIFIED_ON_EXPLICIT_24_SET",
            "3_sign_holonomy_minus_one": "CERTIFIED_AS_SIGNED_COCYCLE_ON_LOGICAL_Z",
            "4_600cell_anti_twin_equivariance": "OPEN_PENDING_PR_1552",
        },
        "epistemic_status": {
            "boundary_matrices": "ORIGINAL_#1522_EXACT",
            "target_cycle_and_h1_class": "EXACT_CERTIFICATE",
            "sign_local_system_holonomy_minus_one": "EXACT_CERTIFICATE",
            "deck_invariant_realization": deck_status,
            "kerr_antitwin_physical_origin": "OPEN",
            "fault_tolerant_or_hardware": "OPEN",
        },
        "verification": {"result": "PASS", "edges": N_EDGES, "faces": N_FACES},
    }
    if return_data:
        return data, {"sigma": sigma, "deck_invariant": deck_invariant}
    return data


if __name__ == "__main__":
    print(json.dumps(build_signed_chain_data(), indent=2, sort_keys=True))
