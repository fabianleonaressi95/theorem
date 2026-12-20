#!/usr/bin/env python3
"""Exact A4-permutation decomposition of the 60-dimensional Q6 quotient."""
from __future__ import annotations

import json
from collections import Counter

from scripts.audits.t276j_a4_restricted_quotient import (
    a4_orbits,
    find_a4,
    product_orbit_block,
)


def audit():
    _, _, subgroup = find_a4()
    orbits = a4_orbits(subgroup)
    by_block = {}

    for orbit in orbits:
        block_names = {product_orbit_block(state) for state in orbit}
        assert len(block_names) == 1, "A4 orbit crossed a product-orbit block"
        block = next(iter(block_names))
        size = len(orbit)
        stabilizer_order = len(subgroup) // size
        assert size * stabilizer_order == 12
        by_block.setdefault(block, Counter())[str(size)] += 1

    singleton_orbits = [orbit for orbit in orbits if len(orbit) == 1]
    nontrivial = [orbit for orbit in orbits if len(orbit) > 1]
    singleton_blocks = {
        product_orbit_block(orbit[0]) for orbit in singleton_orbits
    }
    assert len(singleton_orbits) == 4
    assert singleton_blocks == {"00", "L", "R", "mixed"}
    assert all(by_block[b]["1"] == 1 for b in singleton_blocks)

    six_orbits = sum(1 for orbit in nontrivial if len(orbit) == 6)
    twelve_orbits = sum(1 for orbit in nontrivial if len(orbit) == 12)
    assert six_orbits == 6
    assert twelve_orbits == 2
    assert sum(len(orbit) for orbit in nontrivial) == 60

    # In each product-orbit block B there is one A4-fixed singleton s.
    # Let W_B be the span of all basis states in B except s. Since A4 fixes
    # s and preserves B, W_B is A4-stable. The block indicator 1_B has
    # coefficient 1 at s, so 1_B is not in W_B; hence
    # F2[B] = F2*1_B direct_sum W_B as A4-modules. The quotient by the
    # four-dimensional span of the 1_B is therefore isomorphic to the
    # direct sum of the six size-6 and two size-12 orbit modules.
    decomposition = {
        "induced_from_C2_permutation_module_dimension_6": six_orbits,
        "regular_A4_module_dimension_12": twelve_orbits,
    }
    dimension = 6 * six_orbits + 12 * twelve_orbits
    assert dimension == 60

    return {
        "status": "PASS_T276K_EXACT_A4_PERMUTATION_DECOMPOSITION",
        "field": "GF(2)",
        "A4_order": 12,
        "full_Q6_orbit_profile": {"1": 4, "6": six_orbits, "12": twelve_orbits},
        "orbit_stabilizers": {
            "size_1_stabilizer_order_12": 4,
            "size_6_stabilizer_order_2": six_orbits,
            "size_12_stabilizer_order_1": twelve_orbits,
        },
        "orbits_by_G_block": {
            block: dict(sorted(counts.items()))
            for block, counts in sorted(by_block.items())
        },
        "singleton_blocks": sorted(singleton_blocks),
        "quotient_decomposition": decomposition,
        "dimension_check": dimension,
        "module_statement": (
            "Q_GAP restricted to diagonal A4 is isomorphic to "
            "6*F2[A4/C2] direct_sum 2*F2[A4]"
        ),
        "C60_comparison": (
            "F2[C60] restricted to A4 is 5*F2[A4]; "
            "the modules are not isomorphic"
        ),
        "proof_scope": (
            "Exact decomposition using an A4-stable complement to Inv "
            "in each product-orbit block; no geometric equivalence claimed."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
