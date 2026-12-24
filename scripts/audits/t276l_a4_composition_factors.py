#!/usr/bin/env python3
"""Composition-factor comparison for the Q6 and C60 A4 modules over GF(2)."""
from __future__ import annotations

import json

from scripts.audits.t276j_a4_restricted_quotient import find_a4, mat_mul


def orbit_sizes_under_c3(points, action):
    unseen = set(points)
    sizes = []
    while unseen:
        seed = next(iter(unseen))
        orbit = {seed}
        current = seed
        while True:
            current = action(current)
            if current in orbit:
                break
            orbit.add(current)
        assert orbit <= unseen
        sizes.append(len(orbit))
        unseen -= orbit
    return sorted(sizes)


def audit():
    x, y, subgroup = find_a4()
    identity = (1, 0, 0, 0, 1, 0, 0, 0, 1)
    c2 = {identity, x}
    assert len(subgroup) == 12
    assert mat_mul(y, mat_mul(y, y)) == identity

    # Left cosets g<C2>, with C3=<y> acting by left multiplication.
    cosets = {frozenset({g, mat_mul(g, x)}) for g in subgroup}
    assert len(cosets) == 6

    def coset_action(coset):
        return frozenset(mat_mul(y, g) for g in coset)

    six_orbit_sizes = orbit_sizes_under_c3(cosets, coset_action)
    regular_orbit_sizes = orbit_sizes_under_c3(
        subgroup, lambda g: mat_mul(y, g)
    )
    assert six_orbit_sizes == [3, 3]
    assert regular_orbit_sizes == [3, 3, 3, 3]

    # In characteristic 2, O_2(A4)=V4 acts trivially on every simple
    # module. The simples are therefore the 1D and 2D simples of C3.
    # Restriction to C3 is semisimple (3 is invertible in GF(2)), and
    # preserves Jordan-Hoelder multiplicities. The number of C3-orbits
    # in a permutation module is the multiplicity of the trivial simple.
    six_module = {"simple_1d": 2, "simple_2d": 2}
    regular_module = {"simple_1d": 4, "simple_2d": 4}

    q6 = {
        key: 6 * six_module[key] + 2 * regular_module[key]
        for key in six_module
    }
    c60 = {key: 5 * regular_module[key] for key in regular_module}
    assert q6 == c60 == {"simple_1d": 20, "simple_2d": 20}
    assert q6["simple_1d"] + 2 * q6["simple_2d"] == 60

    return {
        "status": "PASS_T276L_EQUAL_A4_COMPOSITION_FACTORS",
        "field": "GF(2)",
        "A4_order": 12,
        "C3_order": 3,
        "six_point_induced_module_C3_orbit_sizes": six_orbit_sizes,
        "regular_A4_module_C3_orbit_sizes": regular_orbit_sizes,
        "simple_modules": {
            "one_dimensional": "trivial module",
            "two_dimensional": "irreducible module from x^2+x+1 over GF(2)",
        },
        "composition_factors_per_module": {
            "F2[A4/C2]_dimension_6": six_module,
            "F2[A4]_dimension_12": regular_module,
        },
        "Q_GAP_restricted_A4": q6,
        "F2_C60_restricted_A4": c60,
        "conclusion": (
            "same composition-factor multiplicities (20 simple 1D, 20 simple 2D), "
            "but modules are not isomorphic by T276-J and have different "
            "transitive permutation-module decompositions by T276-K"
        ),
        "scope": (
            "Composition factors only; does not determine indecomposable "
            "summands, extension classes, or module isomorphism."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
