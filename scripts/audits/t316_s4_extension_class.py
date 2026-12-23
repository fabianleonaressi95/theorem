#!/usr/bin/env python3
"""Exact GF(2) computation of Ext^1_{S4}(E,E*) for the Q6 2-subset module.

Uses only the Python standard library. It constructs the 6D permutation
module on the six 2-subsets of {1,2,3,4}, its E* submodule and E quotient,
extracts the extension cocycle, and computes H^1(S4, Hom(E,E*)) by exact
binary row reduction. The audit checks dim H^1 = 1 and that the constructed
extension cocycle is not a coboundary.
"""
from itertools import permutations, combinations


def mat_mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b))) % 2
                        for j in range(len(b[0]))) for i in range(len(a)))


def mat_add(a, b):
    return tuple(tuple(x ^ y for x, y in zip(ra, rb)) for ra, rb in zip(a, b))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a[0])))


def inverse(a):
    n = len(a)
    rows = [sum(a[i][j] << j for j in range(n)) | (1 << (n + i))
            for i in range(n)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if (rows[i] >> col) & 1), None)
        assert pivot is not None, "singular matrix"
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for i in range(n):
            if i != col and ((rows[i] >> col) & 1):
                rows[i] ^= rows[col]
    return tuple(tuple((rows[i] >> (n + j)) & 1 for j in range(n))
                 for i in range(n))


def rank_binary(rows, ncols):
    rows = [r for r in rows if r]
    pivot_row = 0
    for col in range(ncols):
        pivot = next((i for i in range(pivot_row, len(rows))
                      if (rows[i] >> col) & 1), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        for i in range(len(rows)):
            if i != pivot_row and ((rows[i] >> col) & 1):
                rows[i] ^= rows[pivot_row]
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return pivot_row


def natural_matrix(p):
    # E = even-weight subspace of F_2^4, basis 1001, 0101, 0011.
    basis = ((1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1))
    cols = []
    for v in basis:
        image = [0] * 4
        for i, bit in enumerate(v):
            image[p[i]] = bit
        cols.append(tuple(image[:3]))
    return tuple(tuple(cols[j][i] for j in range(3)) for i in range(3))


def permutation_matrix(p):
    n = len(p)
    return tuple(tuple(int(i == p[j]) for j in range(n)) for i in range(n))


def mask_vector(mask, n):
    return tuple((mask >> i) & 1 for i in range(n))


def rank_matrix(a):
    return rank_binary(
        [sum(bit << j for j, bit in enumerate(row)) for row in a], len(a[0]))


def pair_matrix(p, pairs):
    index = {x: i for i, x in enumerate(pairs)}
    q = [index[tuple(sorted(p[i] for i in pair))] for pair in pairs]
    return permutation_matrix(q)


def build_adapted_pair_module(perms, natural, dual):
    pairs = tuple(combinations(range(4), 2))
    sub_basis = [mask_vector(m, 6) for m in (52, 51, 45)]
    full_basis = list(sub_basis)
    for i in range(6):
        e = tuple(int(j == i) for j in range(6))
        if rank_matrix(tuple(zip(*(full_basis + [e])))) > len(full_basis):
            full_basis.append(e)
        if len(full_basis) == 6:
            break
    assert len(full_basis) == 6

    # Basis vectors are columns.
    T = tuple(tuple(full_basis[j][i] for j in range(6)) for i in range(6))
    Tinv = inverse(T)
    reps = {}
    for p in perms:
        R = mat_mul(mat_mul(Tinv, pair_matrix(p, pairs)), T)
        assert all(R[i][j] == 0 for i in range(3, 6) for j in range(3))
        reps[p] = R

    # Intertwiners: E* -> selected submodule, and quotient -> E.
    A = ((1, 1, 1), (1, 0, 1), (0, 1, 1))
    B = ((0, 0, 1), (0, 1, 0), (1, 0, 0))
    Binv = inverse(B)
    P = tuple(tuple(
        (A[i][j] if i < 3 and j < 3 else
         Binv[i - 3][j - 3] if i >= 3 and j >= 3 else 0)
        for j in range(6)) for i in range(6))
    Pinv = inverse(P)

    canonical, cocycles = {}, {}
    for p in perms:
        R = mat_mul(mat_mul(Pinv, reps[p]), P)
        D, E = dual[p], natural[p]
        assert tuple(row[:3] for row in R[:3]) == D
        assert tuple(row[3:] for row in R[3:]) == E
        assert all(R[i][j] == 0 for i in range(3, 6) for j in range(3))
        C = tuple(tuple(R[i][j + 3] for j in range(3)) for i in range(3))
        canonical[p] = R
        # For block matrices [[D,C],[0,E]], f(g)=C(g)E(g)^(-1).
        cocycles[p] = mat_mul(C, inverse(E))
    return canonical, cocycles


def main():
    perms = tuple(permutations(range(4)))
    natural = {p: natural_matrix(p) for p in perms}
    dual = {p: transpose(inverse(natural[p])) for p in perms}
    assert len(set(natural.values())) == len(set(dual.values())) == 24
    _, cocycles = build_adapted_pair_module(perms, natural, dual)

    pindex = {p: i for i, p in enumerate(perms)}
    nvars = 24 * 9

    # Z^1: f(gh) = f(g) + g.f(h), where
    # g.X = E*(g) X E(g)^(-1) on Hom(E,E*).
    cocycle_equations = []
    for g in perms:
        inv_nat_g = inverse(natural[g])
        for h in perms:
            gh = tuple(g[h[i]] for i in range(4))
            for a in range(3):
                for b in range(3):
                    row = 0
                    row ^= 1 << (pindex[gh] * 9 + a * 3 + b)
                    row ^= 1 << (pindex[g] * 9 + a * 3 + b)
                    for c in range(3):
                        for d in range(3):
                            if dual[g][a][c] * inv_nat_g[d][b]:
                                row ^= 1 << (pindex[h] * 9 + c * 3 + d)
                    cocycle_equations.append(row)

    dim_z1 = nvars - rank_binary(cocycle_equations, nvars)

    # B^1: delta(X)(g) = g.X - X = g.X + X over F_2.
    coboundary_columns = []
    for c in range(3):
        for d in range(3):
            column = 0
            X = tuple(tuple(int(i == c and j == d) for j in range(3))
                      for i in range(3))
            for p in perms:
                moved = mat_mul(mat_mul(dual[p], X), inverse(natural[p]))
                delta = mat_add(moved, X)
                base = pindex[p] * 9
                for i in range(3):
                    for j in range(3):
                        if delta[i][j]:
                            column |= 1 << (base + i * 3 + j)
            coboundary_columns.append(column)

    rank_b1 = rank_binary(coboundary_columns, nvars)
    dim_h1 = dim_z1 - rank_b1

    # The concrete extension cocycle is nontrivial iff it is not a coboundary.
    class_vector = 0
    for p in perms:
        base = pindex[p] * 9
        for i in range(3):
            for j in range(3):
                if cocycles[p][i][j]:
                    class_vector |= 1 << (base + i * 3 + j)
    rank_with_class = rank_binary(coboundary_columns + [class_vector], nvars)
    is_coboundary = rank_with_class == rank_b1

    # Verify the cocycle identity for all 24^2 ordered pairs.
    for g in perms:
        for h in perms:
            gh = tuple(g[h[i]] for i in range(4))
            lhs = cocycles[gh]
            rhs = mat_add(
                cocycles[g],
                mat_mul(mat_mul(dual[g], cocycles[h]), inverse(natural[g])))
            assert lhs == rhs

    assert dim_z1 == 9
    assert rank_b1 == 8
    assert dim_h1 == 1
    assert not is_coboundary

    print("T316 S4 extension-class audit: PASS")
    print("group order:", len(perms))
    print("dim Z^1(S4, Hom(E,E*)):", dim_z1)
    print("rank of coboundaries B^1:", rank_b1)
    print("dim Ext^1_{S4}(E,E*) = dim H^1:", dim_h1)
    print("Q6 two-subset extension cocycle is a coboundary:", is_coboundary)
    print("Conclusion: the constructed extension represents the unique nonzero")
    print("class in the one-dimensional Ext^1 space over GF(2).")


if __name__ == "__main__":
    main()
