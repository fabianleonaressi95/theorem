#!/usr/bin/env python3
"""Exact finite audit of the proposed Q6 factorization 900 = 5*12*15.

This script certifies the Fano orbit counts and the eye-swap obstruction to
selecting one mixed 12-orbit using eye-exchange-invariant data alone.
It deliberately does not claim a DQI circuit map.
"""
from itertools import product, permutations
import json

V3 = list(product((0, 1), repeat=3))
ZERO = (0, 0, 0)
CHI = (0, 0, 1)
LINE = [v for v in V3 if v != ZERO and v[2] == 0]
OUTSIDE = [v for v in V3 if v[2] == 1]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) % 2


def rank_gf2(rows):
    basis = {}
    for row in rows:
        x = sum(bit << i for i, bit in enumerate(row))
        while x:
            p = x.bit_length() - 1
            if p in basis:
                x ^= basis[p]
            else:
                basis[p] = x
                break
    return len(basis)


def matvec(matrix, vector):
    return tuple(dot(row, vector) for row in matrix)


def gl3_matrices():
    rows = list(product((0, 1), repeat=3))
    return [m for m in product(rows, repeat=3) if rank_gf2(m) == 3]


def character_stabilizer():
    return [m for m in gl3_matrices() if m[2] == CHI]


def orbit(group, vector):
    return {matvec(m, vector) for m in group}


def build_audit():
    gl = gl3_matrices()
    stab = character_stabilizer()
    assert len(gl) == 168
    assert len(stab) == 24
    assert len(LINE) == 3 and len(OUTSIDE) == 4
    assert orbit(stab, LINE[0]) == set(LINE)
    assert orbit(stab, OUTSIDE[0]) == set(OUTSIDE)

    candidates = [
        (l, r) for l, r in product(V3, repeat=2)
        if (dot(CHI, l) + dot(CHI, r)) % 2 == 1
    ]
    A = {(l, r) for l, r in candidates if l in OUTSIDE and r in LINE}
    B = {(l, r) for l, r in candidates if l in LINE and r in OUTSIDE}
    pure_left = {(l, r) for l, r in candidates if l in OUTSIDE and r == ZERO}
    pure_right = {(l, r) for l, r in candidates if l == ZERO and r in OUTSIDE}

    product_stab = [(g, h) for g in stab for h in stab]

    def product_action(pair, element):
        g, h = element
        l, r = pair
        return matvec(g, l), matvec(h, r)

    def product_orbit(seed):
        return {product_action(seed, gh) for gh in product_stab}

    rep_A = ((0, 0, 1), (1, 0, 0))
    rep_B = ((1, 0, 0), (0, 0, 1))
    orbit_A = product_orbit(rep_A)
    orbit_B = product_orbit(rep_B)
    assert orbit_A == A and orbit_B == B
    assert len(A) == len(B) == 12
    assert A.isdisjoint(B)
    assert len(candidates) == 32
    assert len(pure_left) == len(pure_right) == 4
    assert {(r, l) for l, r in A} == B

    # Six coordinate axes have exactly fifteen unordered pairs.
    axis_pairs = list((i, j) for i in range(6) for j in range(i + 1, 6))
    assert len(axis_pairs) == 15

    # The five syndrome coordinates arise from one explicit (v, chi)
    # factorization in #1522, not from a certified invariant rank-5 subspace.
    syndrome_directions = 5
    x_check_rank = 62
    orbit_size = len(A)
    candidate_product = syndrome_directions * orbit_size * len(axis_pairs)
    assert candidate_product == 900

    return {
        "construction": "q6_900_natural_reduction_audit_v0_1",
        "exact_counts": {
            "GL3_2_order": len(gl),
            "character_stabilizer_order": len(stab),
            "nonzero_kernel_fibre": len(LINE),
            "outside_fibre": len(OUTSIDE),
            "global_character_one_candidates": len(candidates),
            "mixed_orbit_A": len(A),
            "mixed_orbit_B": len(B),
            "pure_left": len(pure_left),
            "pure_right": len(pure_right),
            "unordered_pairs_of_six_axes": len(axis_pairs),
            "proposed_product": candidate_product
        },
        "symmetry": {
            "eye_swap_maps_A_to_B": {(r, l) for l, r in A} == B,
            "A_alone_eye_swap_invariant": {(r, l) for l, r in A} == A,
            "B_alone_eye_swap_invariant": {(r, l) for l, r in B} == B,
            "mixed_union_eye_swap_invariant": {(r, l) for l, r in (A | B)} == (A | B)
        },
        "q6_css_input": {
            "code_parameters": "[[192,1,6]]",
            "x_check_rank": x_check_rank,
            "explicit_syndrome_directions": syndrome_directions,
            "syndrome_choice_canonical": False,
            "source_factorization_canonical": False
        },
        "factorization": {
            "identity": "5 * 12 * 15 = 900",
            "arithmetic_status": "EXACT",
            "canonical_900_resource_set": False,
            "bijection_to_dqi_resources": False,
            "semantics_preserving_dqi_reduction": False
        },
        "epistemic_status": {
            "finite_fano_orbit_classification": "EXACT_CERTIFICATE",
            "eye_swap_obstruction_to_selecting_A_or_B_alone": "EXACT_CERTIFICATE",
            "900_factorization": "EXACT_ARITHMETIC_ONLY",
            "canonical_rank5_syndrome_subspace": "OPEN",
            "canonical_12_orbit_selector": "OPEN",
            "Q6_to_DQI_900_resource_bijection": "OPEN",
            "DQI_semantics_preservation": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(build_audit(), indent=2, sort_keys=True))
