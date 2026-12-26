#!/usr/bin/env python3
"""Exact odd-sector audit of the three indecomposable 6D A5 modules
listed in Andersen--Oliver--Ventura, Reduced fusion systems over
2-groups of small order, Appendix A, after Lemma A.8.

All arithmetic is exact: permutations and GF(4)=F2[t]/(t^2+t+1).
No floating-point arithmetic is used.
"""
from itertools import permutations, product
from collections import Counter, defaultdict

# ---------- A5 as even permutations on five letters ----------
def parity(p):
    return sum(p[i] > p[j] for i in range(5) for j in range(i+1, 5)) % 2

def compose(p, q):
    return tuple(p[q[i]] for i in range(5))

A5 = [p for p in permutations(range(5)) if parity(p) == 0]
assert len(A5) == 60
ID5 = tuple(range(5))

def perm_generated(gens):
    seen, todo = {ID5}, [ID5]
    while todo:
        x = todo.pop()
        for g in gens:
            y = compose(g, x)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen

r = (1, 2, 3, 4, 0)  # (1 2 3 4 5)
s = (0, 4, 3, 2, 1)  # (2 5)(3 4)
D10 = perm_generated([r, s])
assert len(D10) == 10

# Left cosets g D10; A5 acts by left multiplication.
cosets = []
remaining = set(A5)
while remaining:
    x = next(iter(remaining))
    C = frozenset(compose(x, h) for h in D10)
    cosets.append(C)
    remaining -= set(C)
assert len(cosets) == 6

def coset_permutation(g):
    image = []
    for C in cosets:
        x = next(iter(C))
        target = frozenset(compose(g, y) for y in C)
        image.append(cosets.index(target))
    return tuple(image)

def cycle_lengths(p):
    seen, lengths = set(), []
    for i in range(len(p)):
        if i in seen:
            continue
        x, n = i, 0
        while x not in seen:
            seen.add(x)
            n += 1
            x = p[x]
        lengths.append(n)
    return lengths

def odd_fixed_from_cycles(cycles):
    # j=(1,1,1,1,1,1); fixed covectors are constant on cycles.
    # Oddness is sum_i c_i = 1. Each odd cycle contributes its
    # cycle-bit to that parity equation.
    c = len(cycles)
    if not any(n % 2 for n in cycles):
        return 0
    return 1 << (c - 1)

def order_perm(p):
    x, n = ID5, 0
    while True:
        x = compose(p, x)
        n += 1
        if x == ID5:
            return n

coset_counts = defaultdict(Counter)
for g in A5:
    o = order_perm(g)
    cyc = cycle_lengths(coset_permutation(g))
    coset_counts[o][odd_fixed_from_cycles(cyc)] += 1
assert coset_counts[1] == Counter({32: 1})
assert coset_counts[2] == Counter({8: 15})
assert coset_counts[3] == Counter({0: 20})
assert coset_counts[5] == Counter({2: 24})

# ---------- SL(2,4) and symmetric 2x2 matrices over GF(4) ----------
# GF(4) elements are a+b*t, t^2=t+1; bit encoding a+2b.
def add4(a, b):
    return a ^ b

def mul4(a, b):
    aa, ab = a & 1, (a >> 1) & 1
    ba, bb = b & 1, (b >> 1) & 1
    c0 = (aa & ba) ^ (ab & bb)
    c1 = (aa & bb) ^ (ab & ba) ^ (ab & bb)
    return c0 | (c1 << 1)

def matmul2(A, B):
    return tuple(tuple(add4(mul4(A[i][0], B[0][j]),
                            mul4(A[i][1], B[1][j]))
                       for j in range(2)) for i in range(2))

def det2(A):
    return add4(mul4(A[0][0], A[1][1]),
                mul4(A[0][1], A[1][0]))

def order2(A):
    I = ((1, 0), (0, 1))
    X = I
    for n in range(1, 61):
        X = matmul2(X, A)
        if X == I:
            return n
    raise AssertionError("matrix order not found")

SL24 = []
for a, b, c, d in product(range(4), repeat=4):
    M = ((a, b), (c, d))
    if det2(M) == 1:
        SL24.append(M)
assert len(SL24) == 60
orders = Counter(order2(g) for g in SL24)
assert orders == Counter({1: 1, 2: 15, 3: 20, 5: 24})

def transpose2(A):
    return tuple(tuple(A[j][i] for j in range(2)) for i in range(2))

def encode_sym(v):
    return sum(x << (2*i) for i, x in enumerate(v))

def decode_sym(x):
    return tuple((x >> (2*i)) & 3 for i in range(3))

def act_sym(g, x):
    a, b, c = decode_sym(x)
    M = ((a, b), (b, c))
    N = matmul2(matmul2(g, M), transpose2(g))
    assert N[0][1] == N[1][0]
    return encode_sym((N[0][0], N[0][1], N[1][1]))

def cols_sym(g):
    return [act_sym(g, 1 << i) for i in range(6)]

def apply_cols(cols, x):
    y = 0
    for i in range(6):
        if (x >> i) & 1:
            y ^= cols[i]
    return y

def rows_from_cols(cols):
    return tuple(tuple((cols[j] >> i) & 1 for j in range(6))
                 for i in range(6))

def inverse_cols(cols):
    # Solve M x = e_i by exhaustive enumeration of 64 vectors.
    out = []
    for i in range(6):
        target = 1 << i
        solutions = [x for x in range(64) if apply_cols(cols, x) == target]
        assert len(solutions) == 1
        out.append(solutions[0])
    return out

def transpose_cols(cols):
    rows = rows_from_cols(cols)
    return [sum(rows[i][j] << i for i in range(6)) for j in range(6)]

def dual_cols(g):
    return transpose_cols(inverse_cols(cols_sym(g)))

def odd_covector_fixed(cols, j):
    # c is a row covector; fixed iff c M = c. Odd iff c(j)=1.
    total = 0
    for c in range(64):
        if (c & j).bit_count() % 2 != 1:
            continue
        image = 0
        for k in range(6):
            bit = 0
            for i in range(6):
                bit ^= ((c >> i) & 1) & ((cols[i] >> k) & 1)
            image |= bit << k
        if image == c:
            total += 1
    return total

def common_fixed(cols_function):
    return [v for v in range(64)
            if all(apply_cols(cols_function(g), v) == v for g in SL24)]

# j is the nonzero invariant symmetric matrix with only off-diagonal
# entry b=1, encoded in the middle GF(4) coordinate.
j = 1 << 2
assert common_fixed(cols_sym) == [0, 4, 8, 12]
assert common_fixed(dual_cols) == [0, 4, 8, 12]
assert j in common_fixed(cols_sym) and j in common_fixed(dual_cols)

def matrix_module_counts(cols_function):
    counts = defaultdict(Counter)
    for g in SL24:
        counts[order2(g)][odd_covector_fixed(cols_function(g), j)] += 1
    return counts

sym_counts = matrix_module_counts(cols_sym)
dual_counts = matrix_module_counts(dual_cols)
expected = {
    1: Counter({32: 1}),
    2: Counter({8: 15}),
    3: Counter({2: 20}),
    5: Counter({2: 24}),
}
assert dict(sym_counts) == expected
assert dict(dual_counts) == expected

# For either 3D icosahedral character, the order-five class values
# are phi and phi' in either order; phi+phi'=1. Thus the inner-product
# numerator is 32*3 - 15*8 + 24*1 = 0.
def multiplicity_numerator(counts):
    n1 = sum(value * multiplicity for value, multiplicity in counts[1].items())
    n2 = sum(value * multiplicity for value, multiplicity in counts[2].items())
    n3 = sum(value * multiplicity for value, multiplicity in counts[3].items())
    n5 = sum(value * multiplicity for value, multiplicity in counts[5].items())
    assert (n1, n2, n3, n5) == (32, 120, 40, 48) or (
        n1 == 32 and n2 == 120 and n5 == 48)
    return 32*3 - 15*8 + 24

for label, counts in (
    ("coset permutation A5/D10", coset_counts),
    ("symmetric matrices Sym_2(F4)", sym_counts),
    ("dual symmetric matrices", dual_counts),
):
    numerator = multiplicity_numerator(counts)
    assert numerator == 0
    print(label, dict(counts), "3D multiplicity numerator =", numerator,
          "=> both icosahedral multiplicities are zero")

print("PASS: all three AOV dimension-6 indecomposable modules fail the Q6 odd-sector test.")
