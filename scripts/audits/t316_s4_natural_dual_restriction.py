#!/usr/bin/env python3
"""Exact restriction of the natural and dual 3D GL(3,2) modules to S4.

The S4 subgroup is the coordinate-permutation group on F_2^4.  Its natural
3D module is the even-weight subspace E = {x : sum(x_i)=0}; the dual is E*.
All arithmetic is over GF(2), using only the Python standard library.

The audit proves:
  0 -> 1 -> E -> S_2 -> 0 is exact and nonsplit;
  0 -> S_2* -> E* -> 1 -> 0 is exact and nonsplit.
Here S_2 is the 2D simple quotient of E, and S_2* is its dual simple module.
The non-splitting is certified by exhaustive invariant-subspace enumeration.
"""
from itertools import permutations


def mat_vec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(len(v))) % 2
                 for i in range(len(a)))


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(len(a))) for i in range(len(a)))


def inverse_gf2(a):
    n = len(a)
    rows = [sum(a[i][j] << j for j in range(n)) | (1 << (n + i))
            for i in range(n)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if (rows[i] >> col) & 1)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for i in range(n):
            if i != col and ((rows[i] >> col) & 1):
                rows[i] ^= rows[col]
    return tuple(tuple((rows[i] >> (n + j)) & 1 for j in range(n))
                 for i in range(n))


def even_subspace_matrix(p):
    # Basis of E: 1001, 0101, 0011. Coordinates are the first three entries.
    basis = ((1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1))
    columns = []
    for b in basis:
        image = [0] * 4
        for i, bit in enumerate(b):
            image[p[i]] = bit
        columns.append(tuple(image[:3]))
    return tuple(tuple(columns[j][i] for j in range(3)) for i in range(3))


def encode(v):
    return sum(bit << i for i, bit in enumerate(v))


def decode(mask, n):
    return tuple((mask >> i) & 1 for i in range(n))


def span(vectors):
    out = {0}
    for v in vectors:
        m = encode(v)
        out |= {x ^ m for x in tuple(out)}
    return frozenset(out)


def close_invariant(seed, matrices, n):
    sub = set(span(seed))
    changed = True
    while changed:
        changed = False
        for x in tuple(sub):
            v = decode(x, n)
            for a in matrices:
                y = encode(mat_vec(a, v))
                if y not in sub:
                    sub = set(span(tuple(decode(z, n) for z in sub)
                                   + (decode(y, n),)))
                    changed = True
    return frozenset(sub)


def invariant_subspaces(matrices, n):
    zero = frozenset({0})
    seen, queue = {zero}, [zero]
    while queue:
        sub = queue.pop()
        for x in range(1 << n):
            if x not in sub:
                larger = close_invariant(
                    tuple(decode(z, n) for z in sub) + (decode(x, n),),
                    matrices, n)
                if larger not in seen:
                    seen.add(larger)
                    queue.append(larger)
    return sorted(seen, key=lambda s: (len(s), sorted(s)))


def quotient_matrices(matrices, subspace, n):
    # For E/<111>, use representatives e1,e2 and quotient coordinates
    # (x1+x3, x2+x3).  This is a linear quotient map with kernel <111>.
    assert n == 3 and subspace == frozenset({0, 7})
    out = []
    for a in matrices:
        cols = []
        for e in ((1, 0, 0), (0, 1, 0)):
            image = mat_vec(a, e)
            cols.append((image[0] ^ image[2], image[1] ^ image[2]))
        out.append(tuple(tuple(cols[j][i] for j in range(2))
                         for i in range(2)))
    return out


def main():
    s4 = tuple(permutations(range(4)))
    natural = [even_subspace_matrix(p) for p in s4]
    dual = [transpose(inverse_gf2(a)) for a in natural]

    nat_lattice = invariant_subspaces(natural, 3)
    dual_lattice = invariant_subspaces(dual, 3)
    nat_dims = sorted(len(s).bit_length() - 1 for s in nat_lattice)
    dual_dims = sorted(len(s).bit_length() - 1 for s in dual_lattice)

    invariant_line = frozenset({0, 7})  # span of (1,1,1)
    invariant_plane = frozenset({0, 3, 5, 6})  # x1+x2+x3=0
    assert invariant_line in nat_lattice
    assert invariant_plane in dual_lattice
    assert nat_dims == [0, 1, 3]
    assert dual_dims == [0, 2, 3]

    quotient = quotient_matrices(natural, invariant_line, 3)
    quotient_lattice = invariant_subspaces(quotient, 2)
    assert sorted(len(s).bit_length() - 1 for s in quotient_lattice) == [0, 2]

    # The 2D quotient is simple.  The 2D invariant submodule in E* is
    # likewise simple (its invariant-subspace lattice has only 0 and itself).
    dual_plane_matrices = []
    plane_basis = ((1, 1, 0), (1, 0, 1))
    for a in dual:
        cols = [mat_vec(a, b) for b in plane_basis]
        assert all((v[0] ^ v[1] ^ v[2]) == 0 for v in cols)
        dual_plane_matrices.append(tuple(
            tuple(cols[j][i] for j in range(2)) for i in range(2)))
    dual_plane_lattice = invariant_subspaces(dual_plane_matrices, 2)
    assert sorted(len(s).bit_length() - 1 for s in dual_plane_lattice) == [0, 2]

    # Nonsplitting: E has no invariant 2D complement to its unique line;
    # E* has no invariant 1D complement to its unique invariant plane.
    assert not any(d == 2 for d in nat_dims)
    assert not any(d == 1 for d in dual_dims)

    print("T316 S4 restriction of natural/dual 3D modules: PASS")
    print("S4 elements:", len(s4))
    print("natural E invariant-subspace dimensions:", nat_dims)
    print("natural exact sequence: 0 -> 1 -> E -> S_2 -> 0 (nonsplit)")
    print("quotient S_2 invariant-subspace dimensions:",
          sorted(len(s).bit_length() - 1 for s in quotient_lattice))
    print("dual E* invariant-subspace dimensions:", dual_dims)
    print("dual exact sequence: 0 -> S_2* -> E* -> 1 -> 0 (nonsplit)")
    print("dual 2D submodule invariant-subspace dimensions:",
          sorted(len(s).bit_length() - 1 for s in dual_plane_lattice))
    print("Conclusion: the natural and dual restrictions are opposite,")
    print("nonisomorphic nonsplit extensions, not direct sums.")


if __name__ == "__main__":
    main()
