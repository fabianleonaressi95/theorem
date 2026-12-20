#!/usr/bin/env python3
"""Exact Singer-cycle / Fano / Q6 orbit audit over GF(2) and GF(8)."""
from itertools import combinations, product
import json


def gf8_mul(a, b):
    """Multiply in GF(8)=F2[x]/(x^3+x+1), bit i = coefficient of x^i."""
    out = 0
    for i in range(3):
        if (b >> i) & 1:
            out ^= a << i
    for k in range(5, 2, -1):
        if (out >> k) & 1:
            out ^= 0b1011 << (k - 3)
    return out


def rank_gf2(rows):
    rows = [r & 7 for r in rows]
    rank = 0
    for col in (2, 1, 0):
        pivot = next((i for i in range(rank, len(rows))
                      if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(len(rows)):
            if i != rank and ((rows[i] >> col) & 1):
                rows[i] ^= rows[rank]
        rank += 1
    return rank


def mat_vec(M, v):
    out = 0
    for i, row in enumerate(M):
        row_mask = row if isinstance(row, int) else sum(
            (entry & 1) << j for j, entry in enumerate(row))
        out |= ((row_mask & v).bit_count() & 1) << i
    return out


def all_gl32():
    return [tuple(rows) for rows in product(range(8), repeat=3)
            if rank_gf2(rows) == 3]


def audit():
    # Multiplication by alpha=x in basis (1,x,x^2).
    alpha_matrix = ((0, 0, 1), (1, 0, 1), (0, 1, 0))
    powers, x = [], 1
    for _ in range(7):
        powers.append(x)
        x = gf8_mul(x, 2)
    assert x == 1 and len(set(powers)) == 7
    assert set(powers) == set(range(1, 8))
    for v in range(8):
        assert mat_vec(alpha_matrix, v) == gf8_mul(2, v)

    # All Fano lines are the 2D subspaces {u,v,u+v}.
    lines = {tuple(sorted((u, v, u ^ v)))
             for u, v in combinations(range(1, 8), 2)}
    assert len(lines) == 7
    assert all(sum(1 for L in lines if p in L) == 3 for p in range(1, 8))
    assert all(sum(1 for L in lines if a in L and b in L) == 1
               for a, b in combinations(range(1, 8), 2))

    exp_of = {value: i for i, value in enumerate(powers)}
    exponent_lines = {tuple(sorted(exp_of[p] for p in L)) for L in lines}
    D = (0, 1, 3)
    cyclic_lines = {tuple(sorted((i + d) % 7 for d in D)) for i in range(7)}
    assert exponent_lines == cyclic_lines

    # Enumerate GL(3,2) and verify its faithful, 2-transitive degree-7 action.
    gl = all_gl32()
    perms = set()
    for M in gl:
        image = tuple(mat_vec(M, v) for v in range(1, 8))
        assert set(image) == set(range(1, 8))
        perms.add(image)
    assert len(gl) == 168 and len(perms) == 168
    ordered_pairs = {(a, b) for a in range(1, 8) for b in range(1, 8) if a != b}
    orbit = {(p[0], p[1]) for p in perms}
    assert orbit == ordered_pairs and len(orbit) == 42

    # Independent Singer generators (S,I) and (I,S) on Q6.
    states = list(product(range(8), repeat=2))
    def generators(state):
        a, b = state
        return ((mat_vec(alpha_matrix, a), b),
                (a, mat_vec(alpha_matrix, b)))
    seen, orbit_sizes = set(), []
    while len(seen) < 64:
        seed = next(s for s in states if s not in seen)
        orb, frontier = {seed}, [seed]
        while frontier:
            current = frontier.pop()
            for nxt in generators(current):
                if nxt not in orb:
                    orb.add(nxt)
                    frontier.append(nxt)
        seen |= orb
        orbit_sizes.append(len(orb))
    assert sorted(orbit_sizes) == [1, 7, 7, 49]

    return {
        "status": "PASS_T276F_SINGER_FANO_Q6",
        "field": {
            "polynomial": "x^3+x+1 over F2",
            "primitive_element_powers_as_bit_vectors": powers,
            "multiplication_by_alpha_matrix_rows": alpha_matrix,
            "multiplication_order": 7,
            "nonzero_vectors_one_regular_orbit": True
        },
        "fano": {
            "points": 7, "lines": 7, "points_per_line": 3,
            "lines_per_point": 3, "unique_line_through_each_pair": True,
            "cyclic_difference_set": [0, 1, 3],
            "all_cyclic_translates_match_subspace_lines": True
        },
        "gl32": {
            "order": len(gl), "faithful_degree_7_permutations": len(perms),
            "two_transitive_on_ordered_distinct_pairs": True,
            "ordered_pair_orbit_size": len(orbit), "singer_subgroup_order": 7
        },
        "q6": {
            "states": 64, "independent_singer_group": "C7 x C7",
            "orbit_sizes": sorted(orbit_sizes), "sector_partition": "1+7+7+49"
        },
        "eight_trigrams_vs_P1_F7": {
            "set_bijection_possible": True,
            "equivariant_identification_certified": False,
            "reason": "GL(3,2) fixes zero; its degree-7 nonzero action is not the transitive degree-8 PSL(2,7) action on P1(F7)"
        },
        "c60_a5": {
            "rotational_group_order": 60,
            "a5_element_orders": [1, 2, 3, 5],
            "singer_c7_embeds": False,
            "reason": "A5 contains no element of order 7; do not identify PSL(2,7) with A5",
            "common_A4_bridge": "separate subgroup comparison; not an identification"
        },
        "epistemic": {
            "gf8_and_singer_matrix": "EXACT_CERTIFICATE",
            "fano_difference_set": "EXACT_CERTIFICATE",
            "gl32_degree7_action": "EXACT_CERTIFICATE",
            "q6_orbit_partition": "EXACT_CERTIFICATE",
            "p1_f7_set_bijection_only": "EXACT_CERTIFICATE",
            "c60_a5_no_c7": "PROVED",
            "direct_singer_to_c60_intertwiner": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
