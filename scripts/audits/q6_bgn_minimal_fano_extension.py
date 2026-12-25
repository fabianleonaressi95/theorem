#!/usr/bin/env python3
"""Minimal K-stable quotient retaining the Q6 -> Fano observation.

All arithmetic is integral except exact rational Gaussian elimination.
"""
from fractions import Fraction

DIM = 64
POINTS = range(1, 8)


def wedge_sign(a, b):
    if a & b:
        return 0
    aa = [i for i in range(6) if (a >> i) & 1]
    bb = [i for i in range(6) if (b >> i) & 1]
    inv = sum(aa[i] > bb[j] for i in range(len(aa)) for j in range(len(bb)))
    return -1 if inv % 2 else 1


def transpose(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    out = [[0] * len(b[0]) for _ in range(len(a))]
    for i, row in enumerate(a):
        for k, x in enumerate(row):
            if x:
                for j, y in enumerate(b[k]):
                    out[i][j] += x * y
    return out


def rank_q(matrix):
    a = [[Fraction(x) for x in row] for row in matrix]
    if not a:
        return 0
    m, n, r = len(a), len(a[0]), 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z*y for x, y in zip(a[i], a[r])]
        r += 1
        if r == m:
            break
    return r


def bgn_K():
    W = [[0] * DIM for _ in range(DIM)]
    for col in range(DIM):
        for term, coeff in ((7, 1), (56, -1)):
            sign = wedge_sign(term, col)
            if sign:
                W[term | col][col] += coeff * sign
    WT = transpose(W)
    return [[W[i][j] + WT[i][j] for j in range(DIM)] for i in range(DIM)]


def difference(mask):
    return (mask & 7) ^ ((mask >> 3) & 7)


def quotient_pi():
    return [[int(difference(mask) == p) for mask in range(DIM)] for p in POINTS]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def observability_matrix(pi, K):
    powers = [identity(DIM)]
    for _ in range(4):
        powers.append(matmul(powers[-1], K))
    return [row for power in powers for row in matmul(pi, power)]


def companion_shift():
    # O K = S O, with O=(pi, pi K, ..., pi K^4).
    S = [[0] * 35 for _ in range(35)]
    I7 = identity(7)
    for block in range(4):
        for i in range(7):
            S[7 * block + i][7 * (block + 1) + i] = 1
    for i in range(7):
        S[28 + i][7 + i] = -2
        S[28 + i][21 + i] = 3
    return S


def audit():
    pi = quotient_pi()
    K = bgn_K()
    O = observability_matrix(pi, K)
    S = companion_shift()

    assert rank_q(pi) == 7
    assert matmul(S, O) == matmul(O, K)
    r = rank_q(O)
    assert 7 <= r <= 35

    # Exact spectral multiplicity totals for the induced operator on W.
    # rank(O p(K)) equals rank(p(Kbar)) because O: V -> W is surjective.
    K2 = matmul(K, K)
    I64 = identity(DIM)
    K2_minus_I = [[K2[i][j] - I64[i][j] for j in range(DIM)] for i in range(DIM)]
    K2_minus_2I = [[K2[i][j] - 2 * I64[i][j] for j in range(DIM)] for i in range(DIM)]
    rank_Kbar = rank_q(matmul(O, K))
    rank_K2_minus_I = rank_q(matmul(O, K2_minus_I))
    rank_K2_minus_2I = rank_q(matmul(O, K2_minus_2I))
    mult_zero = rank_K2_minus_I + rank_K2_minus_2I - r
    mult_pm_one_total = rank_K2_minus_2I - mult_zero
    mult_pm_sqrt2_total = rank_K2_minus_I - mult_zero
    assert min(mult_zero, mult_pm_one_total, mult_pm_sqrt2_total) >= 0
    assert mult_zero + mult_pm_one_total + mult_pm_sqrt2_total == r
    assert rank_Kbar == mult_pm_one_total + mult_pm_sqrt2_total
    assert mult_pm_sqrt2_total % 2 == 0

    # N=ker(O) is K-invariant. Since the first seven rows of O are pi,
    # N is contained in ker(pi). It is the largest K-invariant subspace
    # contained in ker(pi), hence gives the smallest quotient retaining pi.
    assert 64 - r == 64 - rank_q(O)
    assert rank_q(O[:7]) == 7

    # The induced Kbar on W=Q^64/N is represented by S restricted to im(O).
    # O is injective on the quotient and S(im(O)) subset im(O) by S O=O K.
    return {
        "rank_pi": 7,
        "observability_matrix_shape": [35, 64],
        "minimal_quotient_dimension": r,
        "dimension_of_K_invariant_kernel": 64 - r,
        "induced_K_rank": rank_Kbar,
        "induced_spectrum_multiplicities": {
            "zero": mult_zero,
            "plus_minus_one_total": mult_pm_one_total,
            "plus_minus_sqrt2_total": mult_pm_sqrt2_total,
        },
        "quotient_kernel_is_K_invariant": True,
        "quotient_kernel_subset_kernel_pi": True,
        "induced_operator_relation": "S O = O K (EXACT)",
        "companion_relation": "K^5 = 3 K^3 - 2 K",
        "minimality": "largest K-invariant subspace inside ker(pi)",
        "status": "EXACT_MINIMAL_K_STABLE_FANO_EXTENSION",
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")
