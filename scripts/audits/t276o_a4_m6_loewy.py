#!/usr/bin/env python3
"""Exact Loewy-layer audit for M6 = GF(2)[A4/C2]."""
from __future__ import annotations
import itertools
import json

def compose(a, b):
    return tuple(a[b[i]] for i in range(4))

def parity(p):
    return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2

def rank_gf2(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)

def audit():
    identity = (0, 1, 2, 3)
    group = [p for p in itertools.permutations(range(4)) if parity(p) == 0]
    h = (1, 0, 3, 2)  # (01)(23)
    H = {identity, h}
    unseen = set(group)
    cosets = []
    while unseen:
        g = min(unseen)
        coset = frozenset(compose(g, x) for x in H)
        cosets.append(coset)
        unseen -= set(coset)
    assert len(group) == 12 and len(cosets) == 6

    index = {coset: i for i, coset in enumerate(cosets)}
    V4 = [identity, (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]
    unseen_indices = set(range(6))
    v4_orbits = []
    while unseen_indices:
        i = min(unseen_indices)
        rep = next(g for g in group if cosets[i] == frozenset(compose(g, x) for x in H))
        orbit = set()
        for v in V4:
            image = frozenset(compose(compose(v, rep), x) for x in H)
            orbit.add(index[image])
        v4_orbits.append(sorted(orbit))
        unseen_indices -= orbit

    orbit_sizes = sorted(len(o) for o in v4_orbits)
    assert orbit_sizes == [2, 2, 2]
    # In characteristic two, (v-1)e_x = e_(v.x)+e_x.
    radical_generators = []
    for orbit in v4_orbits:
        assert len(orbit) == 2
        radical_generators.append((1 << orbit[0]) ^ (1 << orbit[1]))
    radical_dim = rank_gf2(radical_generators)

    # V4-invariants are precisely the vectors constant on each V4-orbit.
    socle_basis = list(radical_generators)
    socle_dim = len(socle_basis)
    assert radical_dim == socle_dim == 3

    # Verify the quotient C3 acts transitively (regularly) on the three pairs.
    c = (1, 2, 0, 3)  # order three
    pair_index = {frozenset(o): i for i, o in enumerate(v4_orbits)}
    induced = []
    for orbit in v4_orbits:
        image = set()
        for i in orbit:
            rep = next(g for g in group if cosets[i] == frozenset(compose(g, x) for x in H))
            image.add(index[frozenset(compose(compose(c, rep), x) for x in H)])
        induced.append(pair_index[frozenset(image)])
    assert sorted(induced) == [0, 1, 2]
    assert induced[0] != 0 and induced[induced[0]] != induced[0]
    # A nontrivial 3-cycle on three basis vectors is the regular C3 action.
    assert all(induced[i] != i for i in range(3))
    assert all(induced[induced[induced[i]]] == i for i in range(3))

    return {
        "status": "PASS_T276O_A4_M6_LOEWY_LAYERS",
        "field": "GF(2)",
        "module": "M6 = GF(2)[A4/C2]",
        "A4_order": 12,
        "V4_order": 4,
        "dimension": 6,
        "V4_orbit_sizes_on_A4_C2": orbit_sizes,
        "radical_dimension": radical_dim,
        "socle_dimension": socle_dim,
        "radical_equals_socle": True,
        "Loewy_length": 2,
        "top_dimension": 3,
        "socle_dimension_again": 3,
        "top_and_socle_as_GF2[C3]_modules": "1-dimensional trivial simple + 2-dimensional irreducible simple",
        "C3_action_on_three_V4_orbits": induced,
        "Loewy_layers": [
            {"layer": "top M6/rad(M6)", "dimension": 3, "composition": ["S(1)", "S(2)"]},
            {"layer": "soc(M6)=rad(M6)", "dimension": 3, "composition": ["S(1)", "S(2)"]}
        ],
        "scope": "Exact permutation-module calculation over GF(2); identifies the Loewy layers, not a geometric realization."
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
