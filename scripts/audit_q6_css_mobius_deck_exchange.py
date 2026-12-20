#!/usr/bin/env python3
"""Finite deck-exchange compatibility between Q6 complement and T254/T255.

Builds an explicit 24-vertex subset of Q6 as a 12-cycle plus its antipodal
(complement) translate. The Q6 complement restricts to the shift-by-12 deck
exchange on Z24, matching the T254 double-cover fiber permutation. The
coordinate-flip parity check shows why the Mobius holonomy -1 is still OPEN.
"""
from itertools import product
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_css_complement_transport import (
    complement_bits,
    permutation_p,
    sector_label,
)

# 12-cycle in the 6-cube graph; coordinates are (x0,...,x5), left to right.
CYCLE12 = [
    (0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0, 1),
    (0, 0, 0, 0, 1, 1),
    (0, 0, 0, 0, 1, 0),
    (0, 0, 0, 1, 1, 0),
    (0, 0, 0, 1, 1, 1),
    (0, 0, 0, 1, 0, 1),
    (0, 0, 0, 1, 0, 0),
    (0, 0, 1, 1, 0, 0),
    (0, 0, 1, 1, 0, 1),
    (0, 0, 1, 0, 0, 1),
    (0, 0, 1, 0, 0, 0),
]


def hamming(a, b):
    return sum(int(x != y) for x, y in zip(a, b))


def is_edge(a, b):
    return hamming(a, b) == 1


def build_deck_data(return_data=False):
    assert len(CYCLE12) == 12
    assert len(set(CYCLE12)) == 12
    for i, a in enumerate(CYCLE12):
        b = CYCLE12[(i + 1) % 12]
        assert is_edge(a, b), (i, a, b)

    comp_cycle = [complement_bits(v) for v in CYCLE12]
    assert len(set(comp_cycle)) == 12
    assert not (set(CYCLE12) & set(comp_cycle))
    for a in comp_cycle:
        assert complement_bits(a) in CYCLE12

    # Z24 labeling: positions 0..11 = CYCLE12, 12..23 = complement cycle.
    states24 = list(CYCLE12) + comp_cycle
    assert len(states24) == 24 and len(set(states24)) == 24

    def pos_of(state):
        return states24.index(state)

    deck = {}
    for i, state in enumerate(states24):
        image = complement_bits(state)
        j = pos_of(image)
        deck[i] = j
        assert j == (i + 12) % 24, (i, state, image, j)

    assert all(deck[deck[i]] == i for i in range(24))
    assert all(deck[i] != i for i in range(24))

    # Deck exchange has 12 transpositions -> eigenvalues +1/-1 each with
    # multiplicity 12 on the 24-dimensional subset, matching T254's tau(j)=j+12.
    seen = set()
    transpositions = 0
    for i in range(24):
        if i in seen:
            continue
        seen.add(i)
        seen.add(deck[i])
        transpositions += 1
    assert transpositions == 12

    # Quotient by the deck orbits is the base 12-cycle.
    orbits = [tuple(sorted((i, deck[i]))) for i in range(24)]
    unique_orbits = sorted(set(orbits))
    assert len(unique_orbits) == 12

    # V-labels: b=x0, y=(x1,...,x5); complement acts as permutation_p.
    labels = [sector_label(state) for state in states24]
    assert len(set(labels)) == 24
    for i, state in enumerate(states24):
        y, b = sector_label(state)
        cy, cb = sector_label(complement_bits(state))
        assert (cy, cb) == permutation_p((y, b))
        j = deck[i]
        assert sector_label(states24[j]) == (cy, cb)

    # Coordinate-flip parity on the base 12-cycle: every coordinate is flipped
    # an even number of times in any closed walk of the hypercube, so a sign
    # system depending only on the flipped coordinate has trivial holonomy.
    flip_counts = [0] * 6
    for i, a in enumerate(CYCLE12):
        b = CYCLE12[(i + 1) % 12]
        diff = [k for k in range(6) if a[k] != b[k]]
        assert len(diff) == 1
        flip_counts[diff[0]] += 1
    assert all(count % 2 == 0 for count in flip_counts)

    data = {
        "certificate": "q6_css_mobius_deck_exchange_compatibility",
        "reference_prs": [1522, 1591],
        "t254_t255_references": {
            "deck_exchange": "tau(j)=j+12 on Z24 -> Z12",
            "base_cycle": "C12",
            "sign_local_system": "one negative edge gives Hol=-1 (T255)",
        },
        "q6_construction": {
            "base_cycle_length": 12,
            "complement_translate_disjoint": True,
            "total_vertices": 24,
            "z24_labeling": "positions 0..11 = base cycle, 12..23 = complement translate",
            "deck_action": "complement = shift by +12 on Z24",
            "deck_matches_tau_j_plus_12": True,
            "deck_order": 2,
            "deck_fixed_points": 0,
            "deck_transpositions": 12,
            "deck_eigenvalue_multiplicities_on_24": {"+1": 12, "-1": 12},
            "quotient_orbits": 12,
            "quotient_is_C12": True,
        },
        "css_isometry_link": {
            "states_mapped_under_V": 24,
            "complement_equals_permutation_p_on_all_24": True,
            "restricted_R_transpositions": 12,
            "restricted_R_eigenvalue_multiplicities": {"+1": 12, "-1": 12},
        },
        "mobius_holonomy_minus_one": {
            "status": "OPEN",
            "coordinate_flip_counts_on_base_cycle": flip_counts,
            "coordinate_induced_sign_holonomy": "+1 (all coordinate counts even)",
            "reason": (
                "A sign system depending only on the flipped Q6 coordinate has "
                "trivial holonomy on every closed walk. Realizing Hol=-1 needs a "
                "non-coordinate Z2 local system (one negative edge, T255) whose "
                "lift is an abstract connected 24-cycle, not a subgraph of the "
                "6-cube; transporting that sign onto the Q6/CSS complex requires "
                "the #1552 chain map or an explicit signed-edge assignment."
            ),
        },
        "four_control_audit": {
            "1_intertwining_VR_equals_Rcss_V": "CERTIFIED_IN_PR_1591",
            "2_monodromy_deck_exchange": "CERTIFIED_ON_EXPLICIT_24_SET",
            "3_sign_holonomy_minus_one": "OPEN_NEEDS_SIGNED_TRANSPORT",
            "4_600cell_anti_twin_equivariance": "OPEN_PENDING_PR_1552",
        },
        "epistemic_status": {
            "deck_exchange_and_quotient": "EXACT_CERTIFICATE",
            "css_restricted_action": "EXACT_CERTIFICATE",
            "mobius_holonomy_minus_one": "OPEN",
            "kerr_antitwin_physical_origin": "OPEN",
            "fault_tolerant_or_hardware": "OPEN",
        },
        "verification": {"result": "PASS_CERTIFIED_PARTS_OPEN_HOLONOMY"},
    }
    if return_data:
        return data, {"states24": states24, "deck": deck, "flip_counts": flip_counts}
    return data


if __name__ == "__main__":
    print(json.dumps(build_deck_data(), indent=2, sort_keys=True))
