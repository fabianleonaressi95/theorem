#!/usr/bin/env python3
"""Exact audit: BGN operator as a flat cube local system and its Fano descent defect.

Standard library only; all matrices are integral and ranks are over Q.
The exterior basis uses masks with x in bits 0..2 and y in bits 3..5.
"""
from fractions import Fraction
from itertools import product

DIM = 64
H_TERMS = {0b000111: 1, 0b111000: -1}


def wedge_sign(a, b):
    if a & b:
        return 0
    aa = [i for i in range(6) if (a >> i) & 1]
    bb = [i for i in range(6) if (b >> i) & 1]
    inversions = sum(aa[i] > bb[j] for i in range(len(aa)) for j in range(len(bb)))
    return -1 if inversions % 2 else 1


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


def add(a, b, scale=1):
    return [[x + scale*y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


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


def bgn_operator():
    wedge = [[0] * DIM for _ in range(DIM)]
    for col in range(DIM):
        for term, coeff in H_TERMS.items():
            sign = wedge_sign(term, col)
            if sign:
                wedge[term | col][col] += coeff * sign
    return add(wedge, transpose(wedge))


def delta(mask):
    x = mask & 7
    y = (mask >> 3) & 7
    return x ^ y


def fano_quotient():
    # Rows indexed by nonzero p=1,...,7; columns by masks 0,...,63.
    return [[int(delta(mask) == p) for mask in range(DIM)] for p in range(1, 8)]


def kernel_basis_columns():
    # A basis of ker(pi): all eight diagonal basis vectors, then
    # seven differences in each nonzero fiber against its first element.
    fibers = {p: [m for m in range(DIM) if delta(m) == p] for p in range(8)}
    vectors = []
    for m in fibers[0]:
        v = [0] * DIM
        v[m] = 1
        vectors.append(v)
    for p in range(1, 8):
        rep = fibers[p][0]
        for m in fibers[p][1:]:
            v = [0] * DIM
            v[m] = 1
            v[rep] = -1
            vectors.append(v)
    assert len(vectors) == 8 + 7 * 7 == 57
    return transpose(vectors)


def audit():
    K = bgn_operator()
    pi = fano_quotient()
    Z = kernel_basis_columns()
    assert rank_q(pi) == 7
    assert rank_q(Z) == 57
    assert matmul(pi, Z) == [[0] * 57 for _ in range(7)]

    # Exact obstruction to descent: ker(pi) is not K-invariant.
    defect = matmul(matmul(pi, K), Z)
    defect_rank = rank_q(defect)
    assert defect_rank == 7

    # A concrete kernel vector: e_(x=0,y=1) - e_(x=2,y=3).
    # In masks these are 8 and 26; both have delta=1.
    witness = [0] * DIM
    witness[8], witness[26] = 1, -1
    assert all(sum(pi[i][j] * witness[j] for j in range(DIM)) == 0
               for i in range(7))
    Kv = [sum(K[i][j] * witness[j] for j in range(DIM)) for i in range(DIM)]
    assert Kv[15] == 1
    assert sum(abs(x) for x in Kv) == 1
    assert delta(15) == 6
    assert any(sum(pi[i][j] * Kv[j] for j in range(DIM)) != 0
               for i in range(7))

    # The invertible BGN polynomial A=I+2K gives six commuting transports
    # A_i=A^(i+1), one for each cube coordinate. The exact BGN annihilator
    # implies Spec(K) subset {0, +/-1, +/-sqrt(2)}, hence A is invertible.
    I = [[int(i == j) for j in range(DIM)] for i in range(DIM)]
    A = add(I, K, 2)
    assert rank_q(A) == 64
    transports = []
    power = I
    for _ in range(6):
        power = matmul(power, A)
        transports.append(power)
    # Since each transport is a power of the same A, square holonomy is trivial.
    # Check representative commutators exactly.
    for i in range(6):
        for j in range(i + 1, 6):
            assert matmul(transports[i], transports[j]) == matmul(transports[j], transports[i])

    return {
        "rank_pi": 7,
        "dim_ker_pi": 57,
        "rank_pi_K_restricted_to_ker_pi": defect_rank,
        "explicit_kernel_witness_masks": [8, 26],
        "witness_delta": 1,
        "K_witness_output_mask": 15,
        "K_witness_output_delta": 6,
        "A_equals_I_plus_2K_rank": 64,
        "cube_coordinate_transports": 6,
        "all_square_holonomies": "IDENTITY (commuting powers of A)",
        "BGN_operator_descends_to_Fano_quotient": False,
        "status": "EXACT_OBSTRUCTION_AND_FLAT_LOCAL_SYSTEM",
    }


if __name__ == "__main__":
    for key, value in audit().items():
        print(f"{key}: {value}")
