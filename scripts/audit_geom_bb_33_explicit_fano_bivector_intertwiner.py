#!/usr/bin/env python3
"""Exact explicit Fano intertwiner V8 -> wedge^2(V6).

Pure Python integer arithmetic. The map is obtained by Reynolds averaging
one elementary map W -> wedge^2(A_P), then checked against all 168 elements
of GL(3,2). No floating-point arithmetic or third-party dependency.
"""
from __future__ import annotations
from itertools import combinations, product
from collections import Counter


def apply(rows, v):
    out = 0
    for i, row in enumerate(rows):
        out |= (((row & v).bit_count() & 1) << i)
    return out


def enumerate_gl32():
    for rows in product(range(8), repeat=3):
        images = [apply(rows, v) for v in range(1, 8)]
        if len(set(images)) == 7:
            yield {v: images[v - 1] for v in range(1, 8)}


def inverse_perm(g):
    return {g[v]: v for v in range(1, 8)}


LINES = tuple(sorted(tuple(sorted((a, b, a ^ b)))
                     for a, b in combinations(range(1, 8), 2)
                     if a < b and (a ^ b) not in (a, b)))
# Remove duplicate line triples.
LINES = tuple(sorted(set(LINES)))
LINE_INDEX = {line: i for i, line in enumerate(LINES)}
WEDGE_BASIS = tuple(combinations(range(6), 2))


def w_rep(g):
    """14x14 action in linewise bases (e_a-e_c, e_b-e_c)."""
    R = [[0] * 14 for _ in range(14)]
    for li, line in enumerate(LINES):
        a, b, c = line
        target = tuple(sorted(g[p] for p in line))
        lj = LINE_INDEX[target]
        ta, tb, _tc = target
        for local, p in enumerate((a, b)):
            # g(e_p-e_c), expressed in target zero-sum basis.
            R[2 * lj][2 * li + local] = int(g[p] == ta) - int(g[c] == ta)
            R[2 * lj + 1][2 * li + local] = int(g[p] == tb) - int(g[c] == tb)
    return R


def v6_rep(g):
    """6x6 action on A_P with basis e_1-e_7,...,e_6-e_7."""
    R = [[0] * 6 for _ in range(6)]
    for j in range(6):
        p, q = g[j + 1], g[7]
        for i in range(6):
            R[i][j] = int(p == i + 1) - int(q == i + 1)
    return R


def wedge2_rep(R):
    """Exterior-square matrix in lexicographic pair basis."""
    out = [[0] * 15 for _ in range(15)]
    for j, (a, b) in enumerate(WEDGE_BASIS):
        for i, (c, d) in enumerate(WEDGE_BASIS):
            out[i][j] = R[c][a] * R[d][b] - R[c][b] * R[d][a]
    return out


def matmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def mat_eq(A, B):
    return len(A) == len(B) and all(A[i] == B[i] for i in range(len(A)))


def rank_rational(A):
    # Fraction-free Gaussian elimination; exact rank over Q.
    from fractions import Fraction
    M = [[Fraction(x) for x in row] for row in A]
    rows, cols = len(M), len(M[0])
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if M[i][c]), None)
        if pivot is None:
            continue
        M[r], M[pivot] = M[pivot], M[r]
        q = M[r][c]
        M[r] = [x / q for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                q = M[i][c]
                M[i] = [M[i][j] - q * M[r][j] for j in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def tstar_times_three():
    """3*T*: A_P -> W, using local values y_p - mean_L(y)."""
    T = [[0] * 6 for _ in range(14)]
    for li, (a, b, c) in enumerate(LINES):
        for local, p in enumerate((a, b)):
            for j in range(6):
                def ycoef(q):
                    return int(q == j + 1) - int(q == 7)
                T[2 * li + local][j] = (
                    3 * ycoef(p) - ycoef(a) - ycoef(b) - ycoef(c)
                )
    return T


def character_data(group):
    vals = []
    for g in group:
        g2 = {p: g[g[p]] for p in range(1, 8)}
        chi6 = sum(g[p] == p for p in range(1, 8)) - 1
        chi6_g2 = sum(g2[p] == p for p in range(1, 8)) - 1
        lines_fixed = 0
        lines_fixed_g2 = 0
        for line in LINES:
            if tuple(sorted(g[p] for p in line)) == line:
                lines_fixed += sum(g[p] == p for p in line) - 1
            if tuple(sorted(g2[p] for p in line)) == line:
                lines_fixed_g2 += sum(g2[p] == p for p in line) - 1
        chi_w = lines_fixed
        chi_w_g2 = lines_fixed_g2
        chi8 = chi_w - chi6
        chi8_g2 = chi_w_g2 - chi6_g2
        chi_wedge6 = (chi6 * chi6 - chi6_g2) // 2
        vals.append((chi6, chi8, chi_wedge6))
    mult6 = sum(a * c for a, b, c in vals) // 168
    mult8 = sum(b * c for a, b, c in vals) // 168
    return mult6, mult8, Counter(vals)



def cycle_type(permutation):
    seen = set()
    lengths = []
    for start in range(len(permutation)):
        if start not in seen:
            current, length = start, 0
            while current not in seen:
                seen.add(current)
                length += 1
                current = permutation[current]
            lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def stabilizer_restriction(group):
    # The point stabilizer of Fano point 1 acts as S4 on the four
    # Fano lines not containing 1.
    subgroup = [g for g in group if g[1] == 1]
    nonincident = [line for line in LINES if 1 not in line]
    class_sizes = Counter()
    char_values = {}
    for g in subgroup:
        perm = tuple(nonincident.index(tuple(sorted(g[p] for p in line)))
                     for line in nonincident)
        ct = cycle_type(perm)
        chi6 = sum(g[p] == p for p in range(1, 8)) - 1
        chiw = sum(
            sum(g[p] == p for p in line) - 1
            for line in LINES
            if tuple(sorted(g[p] for p in line)) == line
        )
        chi8 = chiw - chi6
        class_sizes[ct] += 1
        char_values[ct] = chi8
    ordered_classes = ((1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,))
    expected_sizes = (1, 6, 3, 8, 6)
    expected_chi8 = (8, 0, 0, -1, 0)
    assert len(subgroup) == 24
    assert tuple(class_sizes[c] for c in ordered_classes) == expected_sizes
    assert tuple(char_values[c] for c in ordered_classes) == expected_chi8

    # S4 irreducible characters in class order 1, (12), (12)(34), (123), (1234).
    irreps = {
        "trivial_1": (1, 1, 1, 1, 1),
        "sign_1": (1, -1, 1, 1, -1),
        "standard_2": (2, 0, 2, -1, 0),
        "standard_3": (3, 1, -1, 0, -1),
        "sign_twisted_standard_3": (3, -1, -1, 0, 1),
    }
    multiplicities = {}
    for name, chi in irreps.items():
        numerator = sum(size * val * irrep
                        for size, val, irrep in zip(expected_sizes,
                                                    expected_chi8, chi))
        assert numerator % 24 == 0
        multiplicities[name] = numerator // 24
    assert multiplicities == {
        "trivial_1": 0, "sign_1": 0, "standard_2": 1,
        "standard_3": 1, "sign_twisted_standard_3": 1
    }
    return {
        "stabilizer_order": len(subgroup),
        "action_on_four_nonincident_Fano_lines": "S4",
        "cycle_class_sizes": {
            ",".join(map(str, ct)): class_sizes[ct] for ct in ordered_classes
        },
        "v8_character_by_class": list(expected_chi8),
        "irreducible_multiplicities": multiplicities,
        "decomposition": "V8|S4 = 2 + 3 + 3'",
    }

def run():
    group = list(enumerate_gl32())
    assert len(group) == 168 and len(LINES) == 7

    # Reynolds average of the elementary seed E_(wedge pair 0, W coordinate 0).
    # P(T) = (1/|G|) sum_g rho_wedge(g) T rho_W(g)^(-1).
    # Since rho_W(g)^(-1)=rho_W(g^-1), each summand is an outer product.
    N = [[0] * 14 for _ in range(15)]
    for g in group:
        Rw_inv = w_rep(inverse_perm(g))
        R2 = wedge2_rep(v6_rep(g))
        col = [R2[i][0] for i in range(15)]
        row = Rw_inv[0]
        for i in range(15):
            for j in range(14):
                N[i][j] += col[i] * row[j]

    # Fixed primitive integer representative of the unique intertwiner line.
    expected = [
        [4,-4,-3,0,-3,0,3,0,3,0,0,0,0,0],
        [8,4,-3,0,-3,0,0,0,0,0,3,0,3,0],
        [-3,0,4,-4,-3,0,0,3,0,0,0,3,0,0],
        [-3,0,8,4,-3,0,0,0,0,3,0,0,0,3],
        [-3,0,-3,0,4,-4,-3,-3,0,0,0,0,-3,-3],
        [4,8,0,0,0,0,-3,0,-3,0,3,0,3,0],
        [0,-3,0,3,0,0,4,-4,-3,0,0,3,0,0],
        [0,-3,-3,-3,0,0,-3,0,4,-4,0,0,0,3],
        [0,-3,0,0,0,3,8,4,-3,0,0,0,-3,-3],
        [3,3,0,3,0,0,0,3,0,0,4,-4,-3,0],
        [3,3,-3,-3,0,0,0,0,0,3,-3,0,4,-4],
        [3,3,0,0,0,3,-3,-3,0,0,-3,0,8,4],
        [0,0,4,8,0,0,0,-3,0,3,0,-3,0,3],
        [0,0,0,-3,0,3,4,8,0,0,0,-3,-3,-3],
        [0,0,3,3,0,3,-3,-3,0,-3,0,0,4,8],
    ]
    assert mat_eq(N, expected)

    # Exact intertwining identity rho_(Lambda2 V6)(g) N = N rho_W(g).
    intertwiner_failures = 0
    for g in group:
        R2 = wedge2_rep(v6_rep(g))
        Rw = w_rep(g)
        if not mat_eq(matmul(R2, N), matmul(N, Rw)):
            intertwiner_failures += 1

    # T*: A_P -> W; N T* = 0, so the map annihilates the canonical V6 summand.
    T3 = tstar_times_three()
    kernel_failures = sum(any(row) for row in matmul(N, T3))
    rank_N = rank_rational(N)

    mult6, mult8, distribution = character_data(group)
    s4_restriction = stabilizer_restriction(group)
    result = {
        "group_order": len(group),
        "fano_lines": [list(x) for x in LINES],
        "domain_dimension": 14,
        "target_dimension": 15,
        "wedge_basis": [list(x) for x in WEDGE_BASIS],
        "reynolds_seed": {"target_wedge_basis_index": 0, "source_W_basis_index": 0},
        "intertwiner_integer_matrix_N": N,
        "intertwiner_is_N_over_168": True,
        "intertwiner_rank": rank_N,
        "intertwiner_equivariance_failures": intertwiner_failures,
        "annihilates_canonical_V6_inclusion": kernel_failures == 0,
        "v6_multiplicity_in_wedge2_v6": mult6,
        "v8_multiplicity_in_wedge2_v6": mult8,
        "hom_W_to_wedge2_v6_dimension": mult6 + mult8,
        "kernel_dimension": 14 - rank_N,
        "image_dimension": rank_N,
        "point_stabilizer_restriction": s4_restriction,
        "arithmetic": "exact integer/rational only",
    }
    assert rank_N == 8
    assert intertwiner_failures == 0
    assert kernel_failures == 0
    assert (mult6, mult8) == (0, 1)
    assert s4_restriction["decomposition"] == "V8|S4 = 2 + 3 + 3'"
    assert result["hom_W_to_wedge2_v6_dimension"] == 1
    return result


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
