#!/usr/bin/env python3
"""Exact full-group GF(2) computation of H^1(A5,Q*) for Q=W+1.

The two 4D modules are the S and T generator pairs used in
q6_a5_two_four_dimensional_modules.py. We generate the full group (60
elements), construct the dual 5D module W* + 1, impose the cocycle
identity for every ordered pair (g,h), and quotient Z^1 by B^1.

No floating-point arithmetic or external packages are used.
"""
from collections import Counter, deque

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


def inverse(a):
    n = len(a)
    aug = [list(a[i]) + [int(i == j) for j in range(n)] for i in range(n)]
    for j in range(n):
        pivot = next(i for i in range(j, n) if aug[i][j])
        aug[j], aug[pivot] = aug[pivot], aug[j]
        for i in range(n):
            if i != j and aug[i][j]:
                aug[i] = [x ^ y for x, y in zip(aug[i], aug[j])]
    return tuple(tuple(row[n:]) for row in aug)


def generated_group(a, b):
    I = ident(len(a))
    seen, todo = {key(I): I}, deque([I])
    while todo:
        x = todo.popleft()
        for g in (a, b):
            y = mm(x, g)
            if key(y) not in seen:
                seen[key(y)] = y
                todo.append(y)
    return list(seen.values())


def order(g):
    I, x = ident(len(g)), ident(len(g))
    for k in range(1, 61):
        x = mm(x, g)
        if x == I:
            return k
    raise AssertionError("element order exceeds 60")


def class_sizes(group):
    remaining = {key(g): g for g in group}
    sizes = []
    while remaining:
        g = next(iter(remaining.values()))
        gi = inverse(g)
        cls = {}
        for h in group:
            c = mm(mm(h, g), inverse(h))
            cls[key(c)] = c
        sizes.append(len(cls))
        for k in cls:
            remaining.pop(k, None)
    return sorted(sizes)


def rank_gf2(rows):
    pivots = {}
    for value in rows:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)


def dual_five_dimensional_matrices(group):
    """Matrices for W* + 1; row-action convention A_(gh)=A_g A_h."""
    out = []
    for g in group:
        gi = inverse(g)
        # Dual representation is inverse-transpose.
        d = tuple(tuple(gi[j][i] for j in range(4)) for i in range(4))
        out.append(tuple(
            tuple(d[i][j] if i < 4 and j < 4 else
                  (1 if i == 4 and j == 4 else 0)
                  for j in range(5))
            for i in range(5)))
    return out


def h1_dimensions(a, b):
    group = generated_group(a, b)
    assert len(group) == 60
    assert class_sizes(group) == [1, 12, 12, 15, 20]
    assert Counter(order(g) for g in group) == Counter({1: 1, 2: 15, 3: 20, 5: 24})

    index = {key(g): i for i, g in enumerate(group)}
    mats = dual_five_dimensional_matrices(group)
    n, m = 5, len(group)

    # Variables are b_g[k], indexed by (group element, coordinate).
    # For every g,h,k impose b_(gh)[k]+b_h[k]+sum_i b_g[i] A_h[i,k]=0.
    cocycle_equations = []
    for gi, g in enumerate(group):
        for hi, h in enumerate(group):
            ghi = index[key(mm(g, h))]
            Ah = mats[hi]
            for k in range(n):
                row = (1 << (ghi*n+k)) ^ (1 << (hi*n+k))
                for i in range(n):
                    if Ah[i][k]:
                        row ^= 1 << (gi*n+i)
                cocycle_equations.append(row)

    relation_rank = rank_gf2(cocycle_equations)
    z1_dim = m*n - relation_rank

    # Coboundaries: delta(w)(g)=w A_g-w. Their span is B^1.
    coboundary_columns = []
    for i in range(n):
        column = 0
        for gi, Ag in enumerate(mats):
            for k in range(n):
                value = Ag[i][k] ^ int(i == k)
                if value:
                    column |= 1 << (gi*n+k)
        coboundary_columns.append(column)
    b1_dim = rank_gf2(coboundary_columns)
    assert b1_dim <= z1_dim
    return z1_dim, b1_dim, z1_dim-b1_dim, relation_rank


def main():
    for label, a, b in (("W1+1", S_A, S_B), ("W2+1", T_A, T_B)):
        z1, b1, h1, rel_rank = h1_dimensions(a, b)
        print(f"{label}: dim Z1={z1}, dim B1={b1}, dim H1={h1}, "
              f"cocycle-equation rank={rel_rank}")
    assert h1_dimensions(S_A, S_B)[:3] == (4, 4, 0)
    assert h1_dimensions(T_A, T_B)[:3] == (6, 4, 2)
    print("PASS: exact full-group GF(2) H^1 dimensions reproduced.")


if __name__ == "__main__":
    main()
