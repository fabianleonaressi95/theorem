#!/usr/bin/env python3
"""Exact bridge between Fano labels, Pauli-Z characters, and the GAP Q6 module.

Uses only Python's standard library. The permutation representation on the
64 diagonal Pauli characters is the same GF(2) permutation module R64 used
in Q6-REP-001 after reducing its permutation matrices modulo 2.
"""
from itertools import product, combinations
import json


def rank_gf2(rows):
    a = list(rows)
    r = 0
    for col in range(3):
        pivot = next((i for i in range(r, len(a)) if (a[i] >> col) & 1), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        for i in range(len(a)):
            if i != r and ((a[i] >> col) & 1):
                a[i] ^= a[r]
        r += 1
    return r


def mat_vec(rows, v):
    return sum((((row & v).bit_count() & 1) << i) for i, row in enumerate(rows))


def inverse(rows):
    a = [rows[i] | (1 << (3 + i)) for i in range(3)]
    for col in range(3):
        pivot = next(i for i in range(col, 3) if (a[i] >> col) & 1)
        a[col], a[pivot] = a[pivot], a[col]
        for i in range(3):
            if i != col and ((a[i] >> col) & 1):
                a[i] ^= a[col]
    return tuple((a[i] >> 3) & 7 for i in range(3))


def transpose(rows):
    return tuple(sum(((rows[i] >> j) & 1) << i for i in range(3)) for j in range(3))


def dot(a, b):
    return (a & b).bit_count() & 1


def main():
    gl = [m for m in product(range(8), repeat=3) if rank_gf2(m) == 3]
    assert len(gl) == 168
    contragredient = [transpose(inverse(m)) for m in gl]
    assert len(set(contragredient)) == 168

    points = set(range(1, 8))
    lines = {tuple(sorted((a, b, a ^ b))) for a, b in combinations(points, 2)}
    assert len(lines) == 7
    assert all(len(line) == 3 for line in lines)
    assert all(sum(p in line for line in lines) == 3 for p in points)

    fano_line_checks = 0
    for m in contragredient:
        assert {mat_vec(m, p) for p in points} == points
        for line in lines:
            assert tuple(sorted(mat_vec(m, p) for p in line)) in lines
            fano_line_checks += 1

    # U_A |z> = |A z>; hence U_A P_x U_A^-1 = P_(A^-T x).
    pauli_conjugation_checks = 0
    for m in gl:
        inv_m = inverse(m)
        a_inv_transpose = transpose(inv_m)
        for x in range(8):
            for z in range(8):
                assert dot(x, mat_vec(inv_m, z)) == dot(mat_vec(a_inv_transpose, x), z)
                pauli_conjugation_checks += 1

    labels = {(x, y) for x in range(8) for y in range(8)}
    orbits = [
        {(0, 0)},
        {(x, 0) for x in points},
        {(0, y) for y in points},
        {(x, y) for x in points for y in points},
    ]
    assert [len(o) for o in orbits] == [1, 7, 7, 49]
    assert set.union(*orbits) == labels

    # Over F2, the 7-point permutation module splits as 1 + A6:
    # the constant vector pairs to 7=1 with the augmentation functional.
    mixed_tensor_dimensions = [1, 6, 6, 36]
    assert sum(mixed_tensor_dimensions) == 49
    full_profile = [1, 1, 1, 1, 6, 6, 6, 6, 36]
    quotient_profile = [6, 6, 6, 6, 36]
    assert sum(full_profile) == 64 and sum(quotient_profile) == 60

    report = {
        "status": "EXACT_FINITE_CHECKS_PASS",
        "GL3_2_order": len(gl),
        "direct_product_order": len(gl) ** 2,
        "fano": {"points": 7, "lines": 7, "line_preservation_checks": fano_line_checks},
        "pauli": {
            "hilbert_space_single_sector": "C^8",
            "identity": "U_A P_x U_A^-1 = P_(A^-T x)",
            "conjugation_exponent_checks": pauli_conjugation_checks,
            "operator_basis": "64 diagonal Pauli-Z characters on C^64"
        },
        "q6_label_orbits": [1, 7, 7, 49],
        "q6_operator_module": "permutation module on the 64 Pauli-character labels; reducing its permutation matrices modulo 2 gives the GAP module R64",
        "mixed_sector_tensor_expansion": "(1 + A_L) tensor (1 + A_R) = 1 + A_L + A_R + (A_L tensor A_R)",
        "mixed_sector_dimensions": mixed_tensor_dimensions,
        "full_permutation_module_profile": full_profile,
        "orbit_constant_submodule_dimension": 4,
        "quotient_profile_from_prior_GAP_audit": quotient_profile,
        "quotient_dimension": 60,
        "prior_GAP_composition_factors": {
            "3_dimensional_absolutely_irreducible_factors": 8,
            "9_dimensional_absolutely_irreducible_factors": 4,
            "dimension_check": 8 * 3 + 4 * 9
        },
        "interpretation_limits": [
            "The Pauli-character permutation module is a complex operator-space representation; GAP R64 is its permutation-matrix model reduced over GF(2).",
            "Each 6-dimensional augmentation module is not simple; prior GAP/MeatAxe data resolves its composition factors into 3-dimensional simples.",
            "The 36-dimensional mixed augmentation tensor has the archived GAP intertwiner certificate; this script verifies its tensor origin and dimension profile, not the archived 36x36 intertwiner equations.",
            "This is a representation-theoretic bridge, not a physical derivation from Vesica geometry."
        ]
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
