#!/usr/bin/env python3
"""Exact signed double-cover / antipodal-lift audit for T254.

The base is the subdivided cycle Z12 from T117/T253.  Its connected
two-sheeted sign cover is Z24 -> Z12.  The antipodal involution on the
six-cycle induces the half-turn j -> j+6 on Z12.  Its natural lift to
Z24 has square equal to the deck exchange.  This is a finite
combinatorial model of a Möbius sign transport, not a Kerr spacetime
construction or a metric throat.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

BASE_N = 12
COVER_N = 24
DECK_SHIFT = 12
ANTIPODAL_SHIFT = 6


def mod_actions():
    # The order-12 dihedral group of the six-cycle, acting on its
    # barycentric subdivision Z12. Rotations/reflections preserve parity.
    return {
        (sign, offset): tuple((sign * j + offset) % BASE_N
                              for j in range(BASE_N))
        for sign in (-1, 1)
        for offset in range(0, BASE_N, 2)
    }


def lift_actions():
    # Every base symmetry has exactly two lifts, differing by deck exchange.
    out = []
    for (sign, offset), base in mod_actions().items():
        for deck_bit in (0, 1):
            lift = tuple((sign * j + offset + DECK_SHIFT * deck_bit) % COVER_N
                         for j in range(COVER_N))
            out.append((base, lift, sign, offset, deck_bit))
    return out


def audit():
    base = mod_actions()
    lifts = lift_actions()
    assert len(base) == 12
    assert len({action for action in base.values()}) == 12
    assert len(lifts) == 24
    assert len({item[1] for item in lifts}) == 24

    # Covering map p: Z24 -> Z12, p(j)=j mod 12.
    for base_action, lift, _sign, _offset, _deck_bit in lifts:
        assert len(set(lift)) == COVER_N
        for j in range(COVER_N):
            assert lift[j] % BASE_N == base_action[j % BASE_N]

    # Every lifted action preserves cycle adjacency.
    for _base_action, lift, _sign, _offset, _deck_bit in lifts:
        for j in range(COVER_N):
            assert (lift[(j + 1) % COVER_N] - lift[j]) % COVER_N in (1, COVER_N - 1)

    # Kernel of the lifted action: identity and deck exchange.
    kernel = [
        lift for _ba, lift, _s, _o, _b in lifts
        if all(lift[j] % BASE_N == j % BASE_N for j in range(COVER_N))
    ]
    assert len(kernel) == 2
    identity = tuple(range(COVER_N))
    deck = tuple((j + DECK_SHIFT) % COVER_N for j in range(COVER_N))
    assert set(kernel) == {identity, deck}

    # The deck exchange is central in the lifted symmetry group.
    for _ba, lift, _s, _o, _b in lifts:
        for j in range(COVER_N):
            assert lift[(j + DECK_SHIFT) % COVER_N] == (lift[j] + DECK_SHIFT) % COVER_N

    # One base circuit lifts from j to j+12: the sheet/sign is exchanged.
    lifted_endpoint_after_one_loop = (0 + BASE_N) % COVER_N
    lifted_endpoint_after_two_loops = (0 + 2 * BASE_N) % COVER_N
    assert lifted_endpoint_after_one_loop == DECK_SHIFT
    assert lifted_endpoint_after_two_loops == 0

    # Check closure under composition, so the 24 lifts really form a group.
    lift_set = {item[1] for item in lifts}
    for _ba1, left, _s1, _o1, _b1 in lifts:
        for _ba2, right, _s2, _o2, _b2 in lifts:
            composed = tuple(left[right[j]] for j in range(COVER_N))
            assert composed in lift_set

    # Intrinsic antipode on Z12: opposite points are six steps apart.
    antipode = tuple((j + ANTIPODAL_SHIFT) % BASE_N for j in range(BASE_N))
    assert all(antipode[antipode[j]] == j for j in range(BASE_N))

    # Its chosen lift is a six-step shift on Z24. Squaring gives deck exchange,
    # not the identity: the antipodal lift has order four.
    lifted_antipode = tuple((j + ANTIPODAL_SHIFT) % COVER_N for j in range(COVER_N))
    square = tuple(lifted_antipode[lifted_antipode[j]] for j in range(COVER_N))
    assert square == deck
    fourth = tuple(square[square[j]] for j in range(COVER_N))
    assert fourth == identity

    # T253 finite input: all twelve local meridian incidences remain odd.
    from scripts.audits.q6_mobius_equivariant_meridian_t253 import audit as audit_t253
    t253 = audit_t253()
    incidences = t253["chain_pairing"]["boundary_edge_incidence_counts"]
    assert len(incidences) == 12
    assert all(row["coefficient_mod2"] == 1 for row in incidences)

    return {
        "status": "EXACT_CERTIFICATE",
        "base": {
            "cycle": "Z12",
            "dihedral_stabilizer_order": len(base),
            "antipodal_map": "j -> j+6 (mod 12)",
            "antipodal_is_involution": True
        },
        "signed_cover": {
            "cover": "Z24 -> Z12",
            "degree": 2,
            "connected": True,
            "one_base_loop_endpoint": DECK_SHIFT,
            "two_base_loops_endpoint": 0,
            "monodromy": -1,
            "deck_exchange": "j -> j+12 (mod 24)"
        },
        "equivariant_lift": {
            "base_group_order": len(base),
            "number_of_lifts": len(lifts),
            "kernel_order": len(kernel),
            "kernel": "C2 generated by deck exchange",
            "deck_exchange_central": True,
            "extension": "1 -> C2(deck) -> lifted_group(order 24) -> D12(order 12) -> 1"
        },
        "antipodal_lift": {
            "map": "j -> j+6 (mod 24)",
            "square": "deck exchange j -> j+12",
            "order": 4,
            "interpretation": "the lifted antipode exchanges the two sheets after being applied twice"
        },
        "T253_linking_input": {
            "local_meridians": len(incidences),
            "all_mod2_pairings_odd": True
        },
        "scope": {
            "discrete_mobius_sign_cover": "EXACT_CERTIFICATE",
            "anti_twin_sheet_exchange": "EXACT_CERTIFICATE at the cycle-cover level",
            "D12_equivariant_filling_chains": "OPEN",
            "ambient_boolean_lattice_antipodal_extension": "OPEN",
            "Kerr_metric_or_horizon_realization": "OPEN",
            "smooth_geometric_throat": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
