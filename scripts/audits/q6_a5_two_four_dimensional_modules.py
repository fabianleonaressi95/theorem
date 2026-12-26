#!/usr/bin/env python3
"""Exact GF(2) audit of two inequivalent 4D A5 modules plus 1^2.

Generators correspond to (1 2 3) and (3 4 5). Matrix pairs are the
two 4D modules S and T displayed in G. Nebe, A5-invariant self-dual
codes, section 7.1. All calculations use integer arithmetic modulo 2.
"""
from collections import deque
from itertools import product

S_A = ((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1))
S_B = ((1,0,0,0),(0,1,0,0),(1,1,1,1),(0,0,1,0))
T_A = ((1,1,1,1),(1,0,1,0),(0,0,0,1),(0,0,1,1))
T_B = ((0,1,0,0),(1,1,0,0),(1,0,1,1),(0,1,1,0))


def mm(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) % 2
                       for j in range(len(b[0]))) for i in range(len(a)))


def ident(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def key(a):
    return tuple(x for row in a for x in row)


def generate(a, b):
    I = ident(4)
    seen, queue = {key(I): I}, deque([I])
    while queue:
        x = queue.popleft()
        for g in (a, b):
            y = mm(x, g)
            if key(y) not in seen:
                seen[key(y)] = y
                queue.append(y)
    return list(seen.values())


def inverse(g, x):
    I = ident(len(x))
    for y in g:
        if mm(x, y) == I:
            return y
    raise AssertionError("inverse missing")


def classes(g):
    remaining = {key(x): x for x in g}
    out = []
    while remaining:
        x = next(iter(remaining.values()))
        cls = {}
        for h in g:
            c = mm(mm(h, x), inverse(g, h))
            cls[key(c)] = c
        out.append(list(cls.values()))
        for k in cls:
            remaining.pop(k, None)
    return out


def order(x):
    I, y = ident(len(x)), ident(len(x))
    for n in range(1, 61):
        y = mm(y, x)
        if y == I:
            return n
    raise AssertionError("element order not found")


def lift6(x):
    rows = [list(row) + [0, 0] for row in x]
    rows += [[0,0,0,0,1,0], [0,0,0,0,0,1]]
    return tuple(tuple(row) for row in rows)


def odd_fixed(M):
    # j=e_5; the fifth covector coordinate is fixed to 1.
    n = 0
    for free in product((0,1), repeat=5):
        a = free[:4] + (1, free[4])
        if tuple(sum(a[i]*M[i][j] for i in range(6)) % 2
                 for j in range(6)) == a:
            n += 1
    return n


def audit(label, a, b):
    group = generate(a, b)
    assert len(group) == 60
    data = sorted((len(c), order(c[0]), odd_fixed(lift6(c[0])))
                  for c in classes(group))
    by_order = {}
    for size, ordg, fixed in data:
        by_order.setdefault(ordg, []).append((size, fixed))
    assert by_order[1] == [(1,32)]
    assert by_order[2] == [(15,8)]
    assert by_order[5] == [(12,2),(12,2)]
    expected_3 = 8 if label == "S" else 2
    assert by_order[3] == [(20,expected_3)]

    # For each 3D A5 character: values 3,-1,0,phi,phi'.
    # The two order-five fixed counts are both 2, so their combined
    # contribution is 12*2*(phi+phi') = 24, exactly.
    numerator = 32*3 - 15*8 + 24
    assert numerator == 0
    print(label, "class data", data)
    print(label, "multiplicity numerator for each 3D irrep =", numerator)
    print(label, "multiplicity of each icosahedral 3D irrep = 0")


def main():
    audit("S", S_A, S_B)
    audit("T", T_A, T_B)
    print("PASS: both split 6D module candidates fail the odd-sector A5 test.")


if __name__ == "__main__":
    main()
