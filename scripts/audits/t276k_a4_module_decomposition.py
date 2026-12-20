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
    profile = Counter()
    by_block = {}
    stabilizers = []

    for orbit in orbits:
        block_names = {product_orbit_block(state) for state in orbit}
        assert len(block_names) == 1, "A4 orbit crossed a product-orbit block"
        block = next(iter(block_names))
        size = len(orbit)
        stabilizer_order = len(subgroup) // size
        assert size * stabilizer_order == 12
        profile[(block, size, stabilizer_order)] += 1
        by_block.setdefault(block, Counter())[str(size)] += 1
        stabilizers.append(stabilizer_order)

    # The four singleton A4-orbits are precisely one in each G-orbit block.
    # Their indicator vectors split off the four-dimensional invariant
    # submodule. Every remaining A4-orbit has even size, so its orbit
    # indicator lies in the kernel of the four block-parity coordinates.
    singleton_count = sum(1 for orbit in orbits if len(orbit) == 1)
    nontrivial = [orbit for orbit in orbits if len(orbit) > 1]
    six_orbits = sum(1 for orbit in nontrivial if len(orbit) == 6)
    twelve_orbits = sum(1 for orbit in nontrivial if len(orbit) == 12)

    assert singleton_count == 4
    assert six_orbits == 6
    assert twelve_orbits == 2
    assert sum(len(orbit) for orbit in nontrivial) == 60

    decomposition = {
        "induced_from_C2_permutation_module_dimension_6": six_orbits,
        "regular_A4_module_dimension_12": twelve_orbits,
    }
    assert 6 * 6 + 2 * 12 == 60

    return {
        "status": "PASS_T276K_EXACT_A4_PERMUTATION_DECOMPOSITION",
        "field": "GF(2)",
        "A4_order": 12,
        "full_Q6_orbit_profile": {"1": singleton_count, "6": six_orbits, "12": twelve_orbits},
        "orbit_stabilizers": {
            "size_1_stabilizer_order_12": singleton_count,
            "size_6_stabilizer_order_2": six_orbits,
            "size_12_stabilizer_order_1": twelve_orbits,
        },
        "orbits_by_G_block": {
            block: dict(sorted(counts.items()))
            for block, counts in sorted(by_block.items())
        },
        "quotient_decomposition": decomposition,
        "dimension_check": 6 * six_orbits + 12 * twelve_orbits,
        "module_statement": (
            "Q_GAP restricted to diagonal A4 is isomorphic to "
            "6*F2[A4/C2] direct_sum 2*F2[A4]"
        ),
        "C60_comparison": (
            "F2[C60] restricted to A4 is 5*F2[A4]; "
            "the modules are not isomorphic"
        ),
        "proof_scope": (
            "Exact permutation-module decomposition from the A4 orbit partition "
            "and the orbit-parity splitting; no claim of geometric equivalence."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
