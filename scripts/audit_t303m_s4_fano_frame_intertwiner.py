#!/usr/bin/env python3
"""T303m: exact S4 character decomposition and Fano/frame intertwiner.

Uses only the Python standard library. The 24 signed-coordinate maps from
T303e act on Fano points and on R^3. The untwisted signed-permutation
representation embeds isometrically in the centered Fano module R^7_0.
The determinant-twisted SO(3) representation does not occur there.
"""
from __future__ import annotations
import itertools
import json

BITS = (0, 1)
ZERO = (0, 0, 0)
POINTS = [x for x in itertools.product(BITS, repeat=3) if x != ZERO]
INDEX = {x: i for i, x in enumerate(POINTS)}
CAP = [x for x in POINTS if sum(x) % 2 == 1]
CAP_INDEX = {x: i for i, x in enumerate(CAP)}
PERMS = list(itertools.permutations(range(3)))
IRREP_ORDER = ["1111", "112", "22", "13", "4"]
IRREPS = {
    "trivial_1":       [1, 1, 1, 1, 1],
    "sign_1":          [1, -1, 1, 1, -1],
    "standard_2":      [2, 0, 2, -1, 0],
    "standard_3":      [3, 1, -1, 0, -1],
    "sign_twist_3":    [3, -1, -1, 0, 1],
}

def group_elements():
    return [(p, t) for p in PERMS
            for t in itertools.product(BITS, repeat=3)
            if sum(t) % 2 == 0]

def xor(a, b):
    return tuple(x ^ y for x, y in zip(a, b))

def matrix_f2(g):
    p, t = g
    return tuple(tuple((1 if p[i] == j else 0) ^ t[i]
                       for j in range(3)) for i in range(3))

def apply_f2(M, x):
    return tuple(sum(M[i][j] * x[j] for j in range(3)) % 2
                 for i in range(3))

def signed_matrix(g):
    p, t = g
    return tuple(tuple((1 if t[i] == 0 else -1) if p[i] == j else 0
                       for j in range(3)) for i in range(3))

def det_signed(g):
    p, t = g
    inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
    sign_perm = -1 if inversions % 2 else 1
    sign_bits = -1 if sum(t) % 2 else 1
    return sign_perm * sign_bits

def permutation_matrix(g):
    M = matrix_f2(g)
    P = [[0] * 7 for _ in range(7)]
    for j, x in enumerate(POINTS):
        P[INDEX[apply_f2(M, x)]][j] = 1
    return P

def cap_cycle_type(g):
    M = matrix_f2(g)
    perm = [CAP_INDEX[apply_f2(M, x)] for x in CAP]
    seen, cycles = set(), []
    for i in range(4):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            length += 1
            j = perm[j]
        cycles.append(length)
    return "".join(str(k) for k in sorted(cycles))

def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]

def transpose(A):
    return [list(row) for row in zip(*A)]

def trace(A):
    return sum(A[i][i] for i in range(len(A)))

def add_in_place(A, B):
    for i in range(len(A)):
        for j in range(len(A[0])):
            A[i][j] += B[i][j]

def character_data(group):
    classes = {name: {"size": 0, "fano6": 0, "panel_O3": 0,
                      "panel_SO3": 0} for name in IRREP_ORDER}
    rows = []
    for g in group:
        P = permutation_matrix(g)
        D = signed_matrix(g)
        ddet = det_signed(g)
        cl = cap_cycle_type(g)
        chi_fano = trace(P) - 1
        chi_o3 = trace(D)
        chi_so3 = ddet * chi_o3
        row = classes[cl]
        row["size"] += 1
        row["fano6"] += chi_fano
        row["panel_O3"] += chi_o3
        row["panel_SO3"] += chi_so3
        rows.append((g, P, D, ddet, cl, chi_fano, chi_o3, chi_so3))
    return classes, rows

def multiplicities(classes, key):
    result = {}
    for name, irrep in IRREPS.items():
        total = 0
        for cl, values in classes.items():
            total += values[key] * irrep[IRREP_ORDER.index(cl)]
        assert total % 24 == 0
        result[name] = total // 24
    return result

def intertwiner_sum(rows):
    # Seed E has its only nonzero entry at Fano point 001, coordinate 1.
    E = [[0] * 3 for _ in range(7)]
    E[0][0] = 1
    S = [[0] * 3 for _ in range(7)]
    for g, P, D, _, _, _, _, _ in rows:
        term = matmul(matmul(P, E), transpose(D))  # D^{-1}=D^T
        add_in_place(S, term)
    return S

def gram(A):
    return matmul(transpose(A), A)

def audit():
    group = group_elements()
    assert len(group) == 24
    classes, rows = character_data(group)
    assert [classes[k]["size"] for k in IRREP_ORDER] == [1, 6, 3, 8, 6]

    fano_mult = multiplicities(classes, "fano6")
    panel_o3_mult = multiplicities(classes, "panel_O3")
    panel_so3_mult = multiplicities(classes, "panel_SO3")
    assert fano_mult == {
        "trivial_1": 1, "sign_1": 0, "standard_2": 1,
        "standard_3": 1, "sign_twist_3": 0}
    assert panel_o3_mult == {
        "trivial_1": 0, "sign_1": 0, "standard_2": 0,
        "standard_3": 1, "sign_twist_3": 0}
    assert panel_so3_mult == {
        "trivial_1": 0, "sign_1": 0, "standard_2": 0,
        "standard_3": 0, "sign_twist_3": 1}

    A = intertwiner_sum(rows)
    assert A == [
        [2, 2, -2], [2, -2, 2], [0, 0, 0], [-2, 2, 2],
        [0, 0, 0], [0, 0, 0], [-2, -2, -2]]
    assert [sum(A[i][j] for i in range(7)) for j in range(3)] == [0, 0, 0]
    assert gram(A) == [[16, 0, 0], [0, 16, 0], [0, 0, 16]]

    intertwining_checks = 0
    for g, P, D, _, _, _, _, _ in rows:
        assert matmul(P, A) == matmul(A, D)
        intertwining_checks += 1
    assert intertwining_checks == 24

    # D has determinant equal to the sign character of the induced S4 action.
    determinant_character_checks = 0
    for g, _, _, ddet, cl, _, _, _ in rows:
        sign_by_class = {"1111": 1, "112": -1, "22": 1, "13": 1, "4": -1}
        assert ddet == sign_by_class[cl]
        determinant_character_checks += 1

    return {
        "audit": "T303M_S4_FANO_FRAME_INTERTWINER",
        "status": "PASS",
        "group": {"order": 24, "isomorphism": "S4",
                  "cap_cycle_class_sizes": {k: classes[k]["size"] for k in IRREP_ORDER}},
        "character_decomposition": {
            "centered_Fano_module_R7_zero_sum": fano_mult,
            "signed_coordinate_panel_O3_module": panel_o3_mult,
            "determinant_twisted_panel_SO3_module": panel_so3_mult,
            "dimension_check_Fano6": sum(
                fano_mult[n] * IRREPS[n][0] for n in IRREPS)
        },
        "explicit_intertwiner": {
            "matrix_A": A,
            "equation": "P(g) A = A D(g) for every one of the 24 group elements",
            "column_sums": [0, 0, 0],
            "gram_matrix": gram(A),
            "normalized_isometric_embedding": "A/4 : R^3 -> 1_perp subset R^7",
            "rank": 3,
            "equivariance_checks": intertwining_checks,
            "uniqueness_up_to_scalar": "Hom dimension is 1 by character multiplicity"
        },
        "determinant_twist": {
            "det_D_is_S4_sign_character": True,
            "proper_rotation_representation": "D_SO3(g)=det(D(g))*D(g)",
            "SO3_twisted_summand_in_centered_Fano_module": 0,
            "interpretation": "The O(3) signed-coordinate module embeds; its SO(3) determinant twist does not."
        },
        "epistemic": {
            "S4_character_decomposition": "EXACT_FINITE_CHARACTER_CERTIFICATE",
            "explicit_intertwiner_and_gram_identity": "EXACT_INTEGER_MATRIX_CERTIFICATE",
            "Jitterbug_physical_frame_identification": "CONDITIONAL_ON_SIGN_LABEL_ACTION",
            "proper_SO3_frame_intertwiner_into_Fano6": "EXACTLY_OBSTRUCTED_FOR_THIS_S4_MODULE",
            "physical_spin_or_actuator_interpretation": "OPEN"
        }
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
