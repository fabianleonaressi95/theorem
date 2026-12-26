#!/usr/bin/env python3
"""Exact GF(2) H^1 and odd-sector audit for the split A5 quotients.

The S and T generator matrices are shared with
q6_a5_two_four_dimensional_modules.py. We generate the full group A5,
construct W* + 1, impose the cocycle identity for every ordered pair,
compute a basis of H^1, and audit all extension classes.

All arithmetic is exact over F2; no external packages are required.
"""
from collections import Counter, deque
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


def element_order(g):
    I, x = ident(len(g)), ident(len(g))
    for k in range(1, 61):
        x = mm(x, g)
        if x == I:
            return k
    raise AssertionError("element order exceeds 60")


def class_representatives(group):
    remaining = {key(g): g for g in group}
    out = []
    while remaining:
        g = next(iter(remaining.values()))
        cls = {}
        for h in group:
            c = mm(mm(h, g), inverse(h))
            cls[key(c)] = c
        out.append((g, len(cls), element_order(g)))
        for k in cls:
            remaining.pop(k, None)
    return out


def paired_group_map(a1, b1, a2, b2):
    """Match elements represented by the same generator words."""
    I = ident(len(a1))
    seen, todo = {key(I): (I, I)}, deque([(I, I)])
    while todo:
        x, y = todo.popleft()
        for g1, g2 in ((a1, a2), (b1, b2)):
            xx, yy = mm(x, g1), mm(y, g2)
            if key(xx) not in seen:
                seen[key(xx)] = (xx, yy)
                todo.append((xx, yy))
    assert len(seen) == 60
    return seen


def sylow_four(group):
    involutions = [g for g in group if element_order(g) == 2]
    I = ident(len(group[0]))
    for x in involutions:
        for y in involutions:
            if x != y and mm(x, y) == mm(y, x):
                xy = mm(x, y)
                if xy not in (I, x, y):
                    return (I, x, y, xy)
    raise AssertionError("Sylow V4 not found")


def row_apply(v, M):
    return tuple(sum(v[i]*M[i][j] for i in range(len(v))) % 2
                 for j in range(len(v)))


def has_regular_v4_vector(mats):
    for v in product((0, 1), repeat=4):
        orbit = [row_apply(v, M) for M in mats]
        rows = [sum(bit << j for j, bit in enumerate(w)) for w in orbit]
        if rank_gf2(rows) == 4:
            return True
    return False


def check_projective_labels():
    group_s = generated_group(S_A, S_B)
    group_t = generated_group(T_A, T_B)
    paired = paired_group_map(S_A, S_B, T_A, T_B)
    v4_s = sylow_four(group_s)
    v4_t = tuple(paired[key(g)][1] for g in v4_s)
    assert has_regular_v4_vector(v4_s)
    assert not has_regular_v4_vector(v4_t)
    print("Sylow V4 restriction: S is regular/projective; T is not.")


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


def nullspace_basis_gf2(rows, nvars):
    """Kernel basis for bit-packed equations, using descending pivots."""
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
    free = [j for j in range(nvars) if j not in pivots]
    basis = []
    # A pivot row has no variables above its pivot. Solve pivots upward.
    for f in free:
        v = 1 << f
        for p in sorted(pivots):
            rest = pivots[p] ^ (1 << p)
            if (rest & v).bit_count() & 1:
                v |= 1 << p
        basis.append(v)
    assert all(not (row & v).bit_count() % 2
               for v in basis for row in rows)
    return basis


def independent_vectors(vectors):
    pivots, out = {}, []
    for value in vectors:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                out.append(value)
                break
    return out


def quotient_representatives(z_basis, b_basis):
    pivots = {}

    def add(value):
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                return True
        return False

    for value in b_basis:
        assert add(value)
    reps = [v for v in z_basis if add(v)]
    return reps


def dual_five_dimensional_matrices(group):
    """Right-action matrices for W* + 1, with A_(gh)=A_g A_h."""
    out = []
    for g in group:
        gi = inverse(g)
        d = tuple(tuple(gi[j][i] for j in range(4)) for i in range(4))
        out.append(tuple(
            tuple(d[i][j] if i < 4 and j < 4 else
                  (1 if i == 4 and j == 4 else 0)
                  for j in range(5))
            for i in range(5)))
    return out


def cocycle_system(group, mats):
    n, m = 5, len(group)
    index = {key(g): i for i, g in enumerate(group)}
    equations = []
    for gi, g in enumerate(group):
        for hi, h in enumerate(group):
            ghi = index[key(mm(g, h))]
            Ah = mats[hi]
            for k in range(n):
                row = (1 << (ghi*n+k)) ^ (1 << (hi*n+k))
                for i in range(n):
                    if Ah[i][k]:
                        row ^= 1 << (gi*n+i)
                equations.append(row)
    return equations


def coboundary_basis(mats):
    n, m = 5, len(mats)
    columns = []
    for i in range(n):
        column = 0
        for gi, Ag in enumerate(mats):
            for k in range(n):
                if Ag[i][k] ^ int(i == k):
                    column |= 1 << (gi*n+k)
        columns.append(column)
    return independent_vectors(columns)


def vector_at(v, gi):
    return tuple((v >> (5*gi+k)) & 1 for k in range(5))


def extension_matrix(A, b):
    return ((1,) + tuple(b),) + tuple((0,) + tuple(row) for row in A)


def odd_fixed(M):
    count = 0
    for x in range(32):
        c = (1,) + tuple((x >> i) & 1 for i in range(5))
        image = tuple(sum(c[i]*M[i][j] for i in range(6)) % 2
                      for j in range(6))
        if image == c:
            count += 1
    return count


def audit_extension(a, b, cocycle, group, mats):
    index = {key(g): i for i, g in enumerate(group)}
    gs = extension_matrix(mats[index[key(a)]], vector_at(cocycle, index[key(a)]))
    gt = extension_matrix(mats[index[key(b)]], vector_at(cocycle, index[key(b)]))
    ext_group = generated_group(gs, gt)
    assert len(ext_group) == 60
    classes = class_representatives(ext_group)
    data = sorted((size, order, odd_fixed(g)) for g, size, order in classes)
    assert data == [(1, 1, 32), (12, 5, 2), (12, 5, 2),
                    (15, 2, 8), (20, 3, 2)]
    # For each 3D icosahedral character, phi+phi'=1.
    numerator = 32*3 - 15*8 + 12*2*(1)
    assert numerator == 0
    return data


def h1_and_extensions(label, a, b):
    group = generated_group(a, b)
    assert len(group) == 60
    assert sorted(size for _, size, _ in class_representatives(group)) == [1, 12, 12, 15, 20]
    assert Counter(element_order(g) for g in group) == Counter({1: 1, 2: 15, 3: 20, 5: 24})

    mats = dual_five_dimensional_matrices(group)
    equations = cocycle_system(group, mats)
    z_basis = nullspace_basis_gf2(equations, 5*len(group))
    b_basis = coboundary_basis(mats)
    assert all(not ((row & v).bit_count() & 1)
               for v in b_basis for row in equations)
    assert len(b_basis) <= len(z_basis)
    h1_basis = quotient_representatives(z_basis, b_basis)
    z_dim, b_dim, h_dim = len(z_basis), len(b_basis), len(h1_basis)
    assert h_dim == z_dim - b_dim
    assert rank_gf2(equations) == 5*len(group)-z_dim

    print(f"{label}: dim Z1={z_dim}, dim B1={b_dim}, dim H1={h_dim}")
    if label == "W1+1":
        assert (z_dim, b_dim, h_dim) == (4, 4, 0)
    if label == "W2+1":
        assert (z_dim, b_dim, h_dim) == (6, 4, 2)
        # All four cohomology classes: 0, e1, e2, e1+e2.
        classes = [0] + h1_basis + [h1_basis[0] ^ h1_basis[1]]
        assert len(classes) == 4
        for i, cocycle in enumerate(classes):
            data = audit_extension(a, b, cocycle, group, mats)
            print(f"  extension class {i}: class data {data}; both 3D multiplicities = 0")
    return z_dim, b_dim, h_dim


def main():
    check_projective_labels()
    h1_and_extensions("W1+1", S_A, S_B)
    h1_and_extensions("W2+1", T_A, T_B)
    print("PASS: full-group GF(2) H1 and all W2+1 extension-class audits.")


if __name__ == "__main__":
    main()
