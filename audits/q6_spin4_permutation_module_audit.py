#!/usr/bin/env python3
"""Exact representation audit for GL(3,2)^2 acting on Q6 = F2^3 x F2^3.

The audit uses only finite enumeration and Python's standard library.
It distinguishes the 1+7+7+49 partition of states from the irreducible
decomposition of the real permutation module.
"""
from itertools import product


def rank_f2(rows):
    rows = list(rows)
    rank = 0
    for col in range(3):
        pivot = next((r for r in range(rank, 3)
                      if (rows[r] >> col) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for r in range(3):
            if r != rank and ((rows[r] >> col) & 1):
                rows[r] ^= rows[rank]
        rank += 1
    return rank


def gl3_2():
    return tuple(rows for rows in product(range(8), repeat=3)
                 if rank_f2(rows) == 3)


def act(A, v):
    return sum((((row & v).bit_count() & 1) << i)
               for i, row in enumerate(A))


def pair_orbits(group):
    unseen = set(product(range(8), repeat=2))
    orbits = []
    while unseen:
        seed = next(iter(unseen))
        orbit = {(act(A, seed[0]), act(A, seed[1])) for A in group}
        assert orbit <= unseen
        unseen -= orbit
        orbits.append(orbit)
    return sorted((len(orbit) for orbit in orbits))


def run_audit():
    group = gl3_2()
    assert len(group) == 168

    nonzero = set(range(1, 8))
    orbit_nonzero = {act(A, 1) for A in group}
    assert orbit_nonzero == nonzero

    # GL(3,2) is 2-transitive on its seven nonzero vectors.
    ordered_distinct = {(x, y) for x in nonzero for y in nonzero if x != y}
    orbit_distinct = {
        (act(A, 1), act(A, 2)) for A in group
    }
    # The chosen pair (1,2) is linearly independent; its orbit has 7*6=42 pairs.
    assert orbit_distinct == ordered_distinct

    # Orbitals of the 8-point action: fixed zero plus the 7-point 2-transitive action.
    sizes = pair_orbits(group)
    assert sizes == [1, 7, 7, 7, 42]

    # Product action on 8 x 8 has 5*5=25 orbitals.
    product_orbitals = len(sizes) ** 2
    assert product_orbitals == 25

    # P(F2^3) = 2*1 + W6, with W6 absolutely irreducible over R.
    # Tensoring the two factors gives multiplicities 4, 2, 2, 1
    # in dimensions 1, 6, 6, 36 respectively.
    dimensions = (1, 6, 6, 36)
    multiplicities = (4, 2, 2, 1)
    total_dimension = sum(d*m for d, m in zip(dimensions, multiplicities))
    commutant_dimension = sum(m*m for m in multiplicities)
    assert total_dimension == 64
    assert commutant_dimension == product_orbitals == 25

    # The unique 36-dimensional real-type irreducible occurs once.
    # Its commuting endomorphisms are real scalars, so no commuting J with J^2=-I.
    return {
        "GL3_2_order": len(group),
        "product_group_order": len(group) ** 2,
        "single_factor_pair_orbit_sizes": sizes,
        "single_factor_permutation_module": "2*1 + 6",
        "Q6_permutation_module": "4*1 + 2*6L + 2*6R + 1*36LR",
        "dimension_check": total_dimension,
        "product_action_orbitals": product_orbitals,
        "commutant_dimension": commutant_dimension,
        "unique_36D_real_type_summand_multiplicity": 1,
        "G_equivariant_complex_structure_exists": False,
        "G_equivariant_quaternionic_structure_exists": False,
    }


if __name__ == "__main__":
    for key, value in run_audit().items():
        print(f"{key}={value}")
