#!/usr/bin/env python3
"""Exact support-three eigenvector test for the 8x8 VPF fibre reduction.

For T (three of the seven nonzero labels), a supported eigenvector z exists
iff rank([E_T; H_T-rI])<3 for some r, where E_T=H8[T^c,T].
All 3x3 minors must then vanish simultaneously. Their polynomial gcd is
nonconstant iff such an r exists. The characteristic polynomial of H_T is
among these minors, and H_T is symmetric, so its roots are real.

Weights are rational command-line inputs. No third-party package is used.
The script certifies candidate supports and eigenvalue polynomials, not
eigenvector coordinates in an algebraic number field.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as F
from itertools import combinations, permutations

P = list[F]  # polynomial coefficients, ascending powers of r


def trim(a):
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a or [F(0)]


def add(a, b):
    c = [F(0)] * max(len(a), len(b))
    for i, x in enumerate(a): c[i] += x
    for i, x in enumerate(b): c[i] += x
    return trim(c)


def neg(a): return [-x for x in a]
def mul(a, b):
    c = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] += x*y
    return trim(c)


def divmod_poly(a, b):
    a, b = trim(a[:]), trim(b[:])
    if b == [0]: raise ZeroDivisionError
    q = [F(0)] * max(1, len(a)-len(b)+1)
    while a != [0] and len(a) >= len(b):
        k, c = len(a)-len(b), a[-1]/b[-1]
        q[k] += c
        for j, v in enumerate(b): a[k+j] -= c*v
        trim(a)
    return trim(q), trim(a)


def gcd_poly(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b != [0]:
        _, r = divmod_poly(a, b)
        a, b = b, r
    if a == [0]: return a
    return trim([x/a[-1] for x in a])


def det3(a):
    out = [F(0)]
    for perm in permutations(range(3)):
        inv = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
        term = [F(1)]
        for i in range(3): term = mul(term, a[i][perm[i]])
        out = add(out, neg(term) if inv % 2 else term)
    return trim(out)


def alpha_mul(x):
    y = x << 1
    return y ^ 0b1011 if y & 0b1000 else y


def build_h8(lam, mu, nu):
    points, x = [], 1
    for _ in range(7):
        points.append(x)
        x = alpha_mul(x)
    assert len(set(points)) == 7 and x == 1
    labels = [0] + points
    lq = [[F(0) for _ in range(8)] for _ in range(8)]
    for i, a in enumerate(labels):
        lq[i][i] = 3
        for j, b in enumerate(labels):
            if a ^ b in (1, 2, 4): lq[i][j] = F(-1)

    m = [[0]*7 for _ in range(7)]
    for line in range(7):
        for point in (line, (line+1)%7, (line+3)%7): m[point][line] = 1
    mmt = [[sum(m[i][k]*m[j][k] for k in range(7)) for j in range(7)] for i in range(7)]
    l7 = [[F(0) for _ in range(7)] for _ in range(7)]
    for i in range(7):
        l7[i][i] = 2
        l7[i][(i-1)%7] = l7[i][(i+1)%7] = F(-1)

    h = [[F(0) for _ in range(8)] for _ in range(8)]
    for i in range(8):
        for j in range(8):
            h[i][j] += 2*lam*lq[i][j]
            if i and j:
                h[i][j] += 8*mu*mmt[i-1][j-1] + 8*nu*l7[i-1][j-1]
    return h


def common_minor_gcd(h, t):
    outside = [i for i in range(8) if i not in t]
    rows = [[[h[i][j]] for j in t] for i in outside]
    for a, i in enumerate(t):
        row = []
        for b, j in enumerate(t):
            row.append([h[i][j], F(-1)] if a == b else [h[i][j]])
        rows.append(row)
    common = [F(0)]
    for ids in combinations(range(8), 3):
        q = det3([rows[i] for i in ids])
        if q == [0]: continue
        common = q if common == [0] else gcd_poly(common, q)
        if len(common) == 1: return [F(1)]
    return common


def show_poly(p):
    terms = []
    for k, c in enumerate(p):
        if not c: continue
        s = str(c)
        terms.append(s if k == 0 else f"{s}*r" if k == 1 else f"{s}*r^{k}")
    return " + ".join(terms).replace("+ -", "- ") or "0"


def rational(s):
    try: return F(s)
    except (ValueError, ZeroDivisionError) as e:
        raise argparse.ArgumentTypeError(str(e))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--lambda", dest="lam", type=rational, required=True)
    ap.add_argument("--mu", type=rational, required=True)
    ap.add_argument("--nu", type=rational, required=True)
    a = ap.parse_args()
    if a.lam <= 0 or a.mu <= 0 or a.nu < 0:
        ap.error("require lambda>0, mu>0, nu>=0")
    h = build_h8(a.lam, a.mu, a.nu)
    found = []
    for t in combinations(range(1, 8), 3):
        g = common_minor_gcd(h, t)
        if len(g) > 1: found.append((t, g))
    print(f"weights: lambda={a.lam}, mu={a.mu}, nu={a.nu}")
    print("supports checked: 35")
    if not found:
        print("RESULT: no exact-support-3 eigenvector in the 8D fibre-constant space")
    else:
        print(f"candidate supports: {len(found)}")
        for t, g in found:
            print(f"T={tuple(i-1 for i in t)}; eigenvalue gcd={show_poly(g)}")
    print("LIMIT: no eigenvector coordinates, 56 complementary modes, or full 64x64 spectrum")


if __name__ == "__main__":
    main()
