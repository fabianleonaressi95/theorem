#!/usr/bin/env python3
"""Exact orbit audit for the 24 mixed Q6 translations at fixed binocular Fano characters."""
from itertools import product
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


def stabilizer_of_chi():
    # chi(Mx)=chi(x) for all x iff the last row of M is (0,0,1).
    return [m for m in gl3_matrices() if m[2] == CHI]


def orbit(group, vector):
    return {matvec(m, vector) for m in group}


def build_audit():
    assert len(LINE) == 3 and len(OUTSIDE) == 4
    gl = gl3_matrices()
    stab = stabilizer_of_chi()
    assert len(gl) == 168
    assert len(stab) == 24

    # Verify transitivity on the two nonzero character fibres.
    line_orbit = orbit(stab, LINE[0])
    outside_orbit = orbit(stab, OUTSIDE[0])
    assert line_orbit == set(LINE)
    assert outside_orbit == set(OUTSIDE)

    # Global chi(vL,vR)=chiL(vL)+chiR(vR)=1.
    candidates = [
        (l, r) for l, r in product(V3, repeat=2)
        if (dot(CHI, l) + dot(CHI, r)) % 2 == 1
        and (l != ZERO or r != ZERO)
    ]
    family_a = [(l, r) for l, r in candidates if l in OUTSIDE and r in LINE]
    family_b = [(l, r) for l, r in candidates if l in LINE and r in OUTSIDE]
    pure_l = [(l, r) for l, r in candidates if l in OUTSIDE and r == ZERO]
    pure_r = [(l, r) for l, r in candidates if l == ZERO and r in OUTSIDE]

    # The product stabilizer has exactly two mixed orbits, each of size 12.
    product_group = [(a, b) for a in stab for b in stab]
    def product_action(g, pair):
        a, b = g
        return matvec(a, pair[0]), matvec(b, pair[1])
    def product_orbit(rep):
        return {product_action(g, rep) for g in product_group}

    rep_a = ((0, 0, 1), (1, 0, 0))
    rep_b = ((1, 0, 0), (0, 0, 1))
    orbit_a = product_orbit(rep_a)
    orbit_b = product_orbit(rep_b)
    assert orbit_a == set(family_a)
    assert orbit_b == set(family_b)
    assert orbit_a.isdisjoint(orbit_b)
    assert len(orbit_a) == len(orbit_b) == 12
    assert len(candidates) == 32
    assert len(family_a) + len(family_b) == 24
    assert len(pure_l) == len(pure_r) == 4

    # The eye swap exchanges the two mixed orbits.
    swap_a = {(r, l) for l, r in orbit_a}
    assert swap_a == orbit_b

    # D(v)=chi_L(vL)-chi_R(vR) is +1 on A and -1 on B.
    def imbalance(pair):
        l, r = pair
        return dot(CHI, l) - dot(CHI, r)
    assert {imbalance(p) for p in orbit_a} == {1}
    assert {imbalance(p) for p in orbit_b} == {-1}

    return {
        "construction": "fixed_binocular_fano_characters_q6_translation_orbits",
        "local_fano_data": {
            "character": [0, 0, 1],
            "kernel_nonzero": [list(v) for v in LINE],
            "complement": [list(v) for v in OUTSIDE],
            "kernel_size_nonzero": 3,
            "complement_size": 4
        },
        "group": {
            "GL3_2_order": len(gl),
            "character_stabilizer_order": len(stab),
            "character_stabilizer_orbits": {
                "kernel_nonzero": len(line_orbit),
                "complement": len(outside_orbit)
            },
            "product_stabilizer_order": len(product_group)
        },
        "global_constraint": "chi_L(v_L)+chi_R(v_R)=1 over F2",
        "candidate_counts": {
            "all_nonzero_v_with_global_character_one": len(candidates),
            "mixed": len(family_a) + len(family_b),
            "pure_left": len(pure_l),
            "pure_right": len(pure_r)
        },
        "mixed_orbits": [
            {
                "name": "A",
                "description": "outside_L x kernel_nonzero_R",
                "representative": [list(rep_a[0]), list(rep_a[1])],
                "size": len(orbit_a),
                "imbalance_D": 1
            },
            {
                "name": "B",
                "description": "kernel_nonzero_L x outside_R",
                "representative": [list(rep_b[0]), list(rep_b[1])],
                "size": len(orbit_b),
                "imbalance_D": -1
            }
        ],
        "eye_exchange": "A <-> B",
        "quaternionic_scope": {
            "local_association": "1 plus the three nonzero vectors of ker(chi) label a quaternion basis 1,i,j,k after an orientation/sign convention is chosen",
            "internal_multiplication_selects_A_or_B": False,
            "reason": "The local quaternion algebra acts within each factor; no cross-factor multiplication or coupling is specified.",
            "status": "NO_SELECTOR_FROM_LOCAL_QUATERNION_MULTIPLICATION"
        },
        "epistemic_status": {
            "finite_orbit_classification": "EXACT_CERTIFICATE",
            "quaternionic_nonselection": "STRUCTURAL_CONCLUSION_WITHIN_THE_SPECIFIED_LOCAL_ALGEBRA",
            "physical_or_dynamical_branch_selection": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(build_audit(), indent=2, sort_keys=True))
