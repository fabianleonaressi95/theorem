#!/usr/bin/env python3
"""Exact integer audit of the BGN 3-form operator on Λ*(R^6).

No third-party packages. Exterior basis is indexed by 6-bit masks.
"""
N = 6
DIM = 1 << N
H_TERMS = {0b000111: 1, 0b111000: -1}  # e012 - e345


def parity_inversions(xs):
    return sum(xs[i] > xs[j] for i in range(len(xs)) for j in range(i + 1, len(xs))) % 2


def wedge_sign(mask_a, mask_b):
    if mask_a & mask_b:
        return 0
    aa = [i for i in range(N) if (mask_a >> i) & 1]
    bb = [i for i in range(N) if (mask_b >> i) & 1]
    return -1 if parity_inversions(aa + bb) else 1


def wedge_matrix():
    W = [[0] * DIM for _ in range(DIM)]
    for col in range(DIM):
        for term, coeff in H_TERMS.items():
            sign = wedge_sign(term, col)
            if sign:
                W[term | col][col] += coeff * sign
    return W


def transpose(M):
    return [list(row) for row in zip(*M)]


def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    out = [[0] * p for _ in range(n)]
    for i in range(n):
        for k in range(m):
            if A[i][k]:
                aik = A[i][k]
                for j in range(p):
                    out[i][j] += aik * B[k][j]
    return out


def add(A, B, scale=1):
    return [[x + scale*y for x, y in zip(ra, rb)] for ra, rb in zip(A, B)]


def zero(M):
    return all(x == 0 for row in M for x in row)


def rank_rational(M):
    from fractions import Fraction
    A = [[Fraction(x) for x in row] for row in M]
    r, n, m = 0, len(A), len(A[0])
    for c in range(m):
        pivot = next((i for i in range(r, n) if A[i][c]), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        q = A[r][c]
        A[r] = [x / q for x in A[r]]
        for i in range(n):
            if i != r and A[i][c]:
                q = A[i][c]
                A[i] = [x - q*y for x, y in zip(A[i], A[r])]
        r += 1
        if r == n:
            break
    return r


def permutation_matrix_on_exterior(f):
    U = [[0] * DIM for _ in range(DIM)]
    for mask in range(DIM):
        src = [i for i in range(N) if (mask >> i) & 1]
        dst = [f[i] for i in src]
        sign = -1 if parity_inversions(dst) else 1
        outmask = sum(1 << i for i in dst)
        U[outmask][mask] = sign
    return U


def permute_form(form, f):
    out = {}
    for mask, coeff in form.items():
        src = [i for i in range(N) if (mask >> i) & 1]
        dst = [f[i] for i in src]
        sign = -1 if parity_inversions(dst) else 1
        out[sum(1 << i for i in dst)] = coeff * sign
    return out


W = wedge_matrix()
K = add(W, transpose(W))
I = [[int(i == j) for j in range(DIM)] for i in range(DIM)]
K2 = matmul(K, K)
K4 = matmul(K2, K2)

# S0: (x,y) -> (y,x), input axes i map to output i+3 mod 6.
f0 = tuple((i + 3) % 6 for i in range(6))
# SP: (x,y) -> (P y, P x), where P reverses each 3-coordinate block.
fp = tuple(3 + (2-i) for i in range(3)) + tuple(2-(i-3) for i in range(3, 6))

for name, f, expected in (("S0", f0, -1), ("SP", fp, 1)):
    expected_form = ({0b000111: -1, 0b111000: 1}
                     if expected == -1 else H_TERMS)
    assert permute_form(H_TERMS, f) == expected_form, name
    U = permutation_matrix_on_exterior(f)
    conjugated = matmul(matmul(U, K), transpose(U))
    assert conjugated == [[expected*x for x in row] for row in K], name

# Exact polynomial identity K(K^2-I)(K^2-2I)=0.
K2mI = add(K2, I, -1)
K2m2I = add(K2, I, -2)
assert zero(matmul(matmul(K, K2mI), K2m2I))

# Spectral multiplicities from rank and traces (tau=1).
rank = rank_rational(K)
tr1 = sum(K[i][i] for i in range(DIM))
tr2 = sum(K2[i][i] for i in range(DIM))
tr4 = sum(K4[i][i] for i in range(DIM))
assert (rank, tr1, tr2, tr4) == (28, 0, 32, 40)

# From rank and traces: total multiplicities at ±1 and ±sqrt(2) are 24 and 4.
assert (24 + 4, 24 + 2*4) == (rank, tr2)

print("Exterior dimension:", DIM)
print("S0 conjugation: U K U^-1 = -K (EXACT)")
print("SP conjugation: U K U^-1 = +K (EXACT)")
print("Annihilator: K(K^2-I)(K^2-2I)=0 (EXACT)")
print("rank(K), tr(K), tr(K^2), tr(K^4):", rank, tr1, tr2, tr4)
print("Spectrum multiplicities: 0^36, (+/-1)^12 each, (+/-sqrt(2))^2 each")
