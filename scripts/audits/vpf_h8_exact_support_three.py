#!/usr/bin/env python3
"""Exact support-three eigenvector classification for the VPF H8 reduction.

Uses only the Python standard library and rational arithmetic. For each of the
35 triples T, it isolates the real roots of det(H8[T,T]-r I), then computes
the exact ranks at each algebraic root by Sturm root counts of polynomial
minors. No floating-point arithmetic is used.

A candidate is accepted only when ker([[H[T^c,T]], [H[T,T]-rI]]) contains
a vector with all three coordinates nonzero. Thus this classifies support
EXACTLY T, not merely support contained in T.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import combinations, permutations


# Polynomials are lists of Fraction coefficients in ascending degree.
def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p or [F(0)]


ZERO, ONE = [F(0)], [F(1)]


def iszero(p):
    return trim(p) == ZERO


def padd(a, b):
    out = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a):
        out[i] += x
    for i, x in enumerate(b):
        out[i] += x
    return trim(out)


def pneg(a):
    return trim([-x for x in a])


def psub(a, b):
    return padd(a, pneg(b))


def pmul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def pdivmod(a, b):
    a, b = trim(a), trim(b)
    if iszero(b):
        raise ZeroDivisionError("polynomial division by zero")
    q = [F(0)] * max(1, len(a) - len(b) + 1)
    while not iszero(a) and len(a) >= len(b):
        k = len(a) - len(b)
        c = a[-1] / b[-1]
        q[k] += c
        for j, v in enumerate(b):
            a[k + j] -= c * v
        a = trim(a)
    return trim(q), trim(a)


def pgcd(a, b):
    a, b = trim(a), trim(b)
    while not iszero(b):
        _, r = pdivmod(a, b)
        a, b = b, r
    if iszero(a):
        return ZERO
    lead = a[-1]
    return trim([x / lead for x in a])


def pderiv(p):
    if len(p) <= 1:
        return ZERO
    return trim([F(i) * p[i] for i in range(1, len(p))])


def peval(p, x):
    out = F(0)
    for c in reversed(p):
        out = out * x + c
    return out


def sturm_sequence(p):
    p = trim(p)
    if len(p) <= 1:
        return [p]
    # Sturm counts distinct roots; make this explicit even when the input
    # polynomial has repeated factors.
    p = pdivmod(p, pgcd(p, pderiv(p)))[0]
    p = trim([c / p[-1] for c in p])
    if len(p) <= 1:
        return [p]
    seq = [p, pderiv(p)]
    while not iszero(seq[-1]):
        _, rem = pdivmod(seq[-2], seq[-1])
        if iszero(rem):
            break
        seq.append(pneg(rem))
    return seq


def sign_at(p, x):
    v = peval(p, x)
    return (v > 0) - (v < 0)


def variations(seq, x):
    signs = [sign_at(p, x) for p in seq]
    signs = [s for s in signs if s]
    return sum(signs[i] != signs[i - 1] for i in range(1, len(signs)))


def root_count(seq, a, b):
    # All callers maintain endpoints that are not roots of the sequence's
    # square-free defining polynomial.
    return variations(seq, a) - variations(seq, b)


def isolate_real_roots(p):
    """Return disjoint rational intervals, one per distinct real root of p."""
    p = trim(p)
    if len(p) <= 1:
        return []
    p = pdivmod(p, pgcd(p, pderiv(p)))[0]  # square-free part
    p = trim([c / p[-1] for c in p])
    seq = sturm_sequence(p)
    lead = abs(p[-1])
    bound = 2
    for c in p[:-1]:
        bound = max(bound, int(abs(c) / lead) + 3)
    a, b = F(-bound), F(bound)
    while peval(p, a) == 0:
        a -= 1
    while peval(p, b) == 0:
        b += 1

    def split_interval(left, right, count):
        if count == 0:
            return []
        if count == 1:
            return [(left, right)]
        mid = (left + right) / 2
        value = peval(p, mid)
        if value == 0:
            # Isolate this rational root in a small interval whose endpoints
            # are not roots and which contains no other root.
            eps = (right - left) / 4
            while True:
                lo, hi = mid - eps, mid + eps
                if peval(p, lo) != 0 and peval(p, hi) != 0:
                    inside = root_count(seq, lo, hi)
                    if inside == 1:
                        break
                eps /= 2
            left_count = root_count(seq, left, lo)
            right_count = root_count(seq, hi, right)
            return (split_interval(left, lo, left_count)
                    + [(lo, hi)]
                    + split_interval(hi, right, right_count))
        left_count = root_count(seq, left, mid)
        if 0 < left_count < count:
            return (split_interval(left, mid, left_count)
                    + split_interval(mid, right, count - left_count))
        if left_count == 0:
            return split_interval(mid, right, count)
        return split_interval(left, mid, count)

    total = root_count(seq, a, b)
    return split_interval(a, b, total)


def vanishes_at_root(f, defining_poly, interval):
    """Whether f vanishes at the unique root of defining_poly in interval."""
    f = trim(f)
    if iszero(f):
        return True
    common = pgcd(f, defining_poly)
    if len(common) <= 1:
        return False
    seq = sturm_sequence(common)
    lo, hi = interval
    return root_count(seq, lo, hi) > 0


def alpha_mul(x):
    y = x << 1
    return y ^ 0b1011 if y & 0b1000 else y


def build_h8(lam, mu, nu):
    points, x = [], 1
    for _ in range(7):
        points.append(x)
        x = alpha_mul(x)
    if len(set(points)) != 7 or x != 1:
        raise ArithmeticError("incorrect F_8 primitive-element cycle")
    labels = [0] + points

    # Laplacian of Q_3 in the basis (1, alpha, alpha^2).
    lq = [[F(0) for _ in range(8)] for _ in range(8)]
    for i, a in enumerate(labels):
        lq[i][i] = F(3)
        for j, b in enumerate(labels):
            if (a ^ b) in (1, 2, 4):
                lq[i][j] = F(-1)

    # Fano incidence: column j is {j,j+1,j+3}; rows are points.
    m = [[0] * 7 for _ in range(7)]
    for line in range(7):
        for point in (line, (line + 1) % 7, (line + 3) % 7):
            m[point][line] = 1
    mmt = [[sum(m[i][k] * m[j][k] for k in range(7))
            for j in range(7)] for i in range(7)]

    # Cycle C_7 Laplacian.
    l7 = [[F(0) for _ in range(7)] for _ in range(7)]
    for i in range(7):
        l7[i][i] = F(2)
        l7[i][(i - 1) % 7] = F(-1)
        l7[i][(i + 1) % 7] = F(-1)

    h = [[F(0) for _ in range(8)] for _ in range(8)]
    for i in range(8):
        for j in range(8):
            h[i][j] = 2 * lam * lq[i][j]
            if i and j:
                h[i][j] += 8 * mu * mmt[i - 1][j - 1]
                h[i][j] += 8 * nu * l7[i - 1][j - 1]
    return h


def determinant(matrix):
    n = len(matrix)
    out = ZERO
    for perm in permutations(range(n)):
        inversions = sum(perm[i] > perm[j]
                         for i in range(n) for j in range(i + 1, n))
        term = ONE
        for i in range(n):
            term = pmul(term, matrix[i][perm[i]])
        out = padd(out, pneg(term) if inversions % 2 else term)
    return out


def minors(matrix, order):
    if order == 0:
        return [ONE]
    if len(matrix) < order or not matrix or len(matrix[0]) < order:
        return []
    out = []
    for row_ids in combinations(range(len(matrix)), order):
        for col_ids in combinations(range(len(matrix[0])), order):
            square = [[matrix[i][j] for j in col_ids] for i in row_ids]
            out.append(determinant(square))
    return out


def rank_at_root(matrix, order, defining_poly, interval):
    if order == 0:
        return True
    return any(not vanishes_at_root(f, defining_poly, interval)
               for f in minors(matrix, order))


def exact_support_rank(matrix, defining_poly, interval):
    """Return q if ker(matrix) contains a vector with all 3 entries nonzero."""
    for q in range(3):
        if not all(vanishes_at_root(f, defining_poly, interval)
                   for f in minors(matrix, q + 1)):
            continue
        if not rank_at_root(matrix, q, defining_poly, interval):
            continue
        good = True
        for j in range(3):
            augmented = matrix + [[ONE if k == j else ZERO for k in range(3)]]
            if not rank_at_root(augmented, q + 1, defining_poly, interval):
                good = False
                break
        if good:
            return q
    return None


def poly_string(p):
    pieces = []
    for degree, coeff in enumerate(p):
        if not coeff:
            continue
        if degree == 0:
            pieces.append(str(coeff))
        elif degree == 1:
            pieces.append(f"({coeff})*r")
        else:
            pieces.append(f"({coeff})*r^{degree}")
    return " + ".join(pieces).replace("+ -", "- ") or "0"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lambda", dest="lam", type=F, required=True)
    parser.add_argument("--mu", type=F, required=True)
    parser.add_argument("--nu", type=F, required=True)
    args = parser.parse_args()
    if args.lam <= 0 or args.mu <= 0 or args.nu < 0:
        parser.error("require lambda>0, mu>0, nu>=0")

    h = build_h8(args.lam, args.mu, args.nu)
    accepted = []
    contained_only = []
    checked_roots = 0

    for t in combinations(range(1, 8), 3):
        outside = [i for i in range(8) if i not in t]
        a_matrix = [[[h[i][j]] for j in t] for i in outside]
        for row, i in enumerate(t):
            a_matrix.append([
                [h[i][j], F(-1)] if row == col else [h[i][j]]
                for col, j in enumerate(t)
            ])

        char_poly = determinant(a_matrix[-3:])
        intervals = isolate_real_roots(char_poly)
        for interval in intervals:
            checked_roots += 1
            q = exact_support_rank(a_matrix, char_poly, interval)
            if q is not None:
                accepted.append((tuple(i - 1 for i in t), interval, q))
            else:
                # The containment criterion is rank(A)<3. Record these
                # separately when they occur without exact support.
                contained = False
                for q_contained in range(3):
                    if (all(vanishes_at_root(f, char_poly, interval)
                            for f in minors(a_matrix, q_contained + 1))
                            and rank_at_root(a_matrix, q_contained,
                                             char_poly, interval)):
                        contained = True
                        break
                if contained:
                    contained_only.append((tuple(i - 1 for i in t), interval))

    print(f"weights: lambda={args.lam}, mu={args.mu}, nu={args.nu}")
    print("triples checked: 35")
    print(f"distinct real candidate roots checked: {checked_roots}")
    print(f"exact support-three eigenvectors: {len(accepted)}")
    for t, (lo, hi), q in accepted:
        print(f"T={t}; nullity={3-q}; eigenvalue in ({lo}, {hi})")
    print(f"contained-but-not-exact candidates: {len(contained_only)}")
    for t, (lo, hi) in contained_only:
        print(f"T={t}; eigenvalue in ({lo}, {hi})")
    print("CERTIFICATION: exact rational/Sturm arithmetic for the supplied weights.")
    print("LIMIT: only the 8D fibre-constant restriction; not the 56 complementary modes or full 64x64 spectrum.")


if __name__ == "__main__":
    main()
