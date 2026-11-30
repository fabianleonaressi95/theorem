"""Independent verification certificate for the Q6 hexagram-cubical Betti theorem.

Reconstructs the cubical chain complex of the 6-cube I^6 from coordinate
data (no hardcoded ranks) and checks:

  * cell counts: 64 vertices, 192 edges, 240 squares, 160 3-cubes;
  * chain identities B1 @ B2 = 0 and B2 @ B3 = 0 over Z;
  * ranks of d1, d2, d3 over F_p for several primes p
    (including p = 2, the F2 case relevant to T104);
  * Betti numbers of the graph (1-skeleton) and the cubical 2-skeleton.

The integral torsion certificate (H_1 of the 2-skeleton vanishes over Z,
not just over a field) requires exact integer linear algebra; it is
provided by audits/q6_cubical_betti_torsion.gp, which uses PARI/gp:

    K = matkerint(B1);
    X = matinverseimage(K~*K, K~*B2);   # coords of face boundaries in ker d1
    H = mathnf(X);                       # HNF basis of the boundary lattice
    matdet(H)                            # = 1  =>  H_1(X^(2); Z) = 0

Run:
    python audits/q6_cubical_betti_exact.py
"""

import itertools

import numpy as np

N = 6


def cells(k):
    """All k-cells of the cubical complex of I^N.

    A k-cell is specified by the k free coordinates and the fixed
    0/1 values of the remaining N-k coordinates.
    """
    out = []
    for free in itertools.combinations(range(N), k):
        fixed = [c for c in range(N) if c not in free]
        for bits in itertools.product([0, 1], repeat=N - k):
            out.append((free, tuple(sorted(dict(zip(fixed, bits)).items()))))
    return out


C = {k: cells(k) for k in range(4)}
IDX = {k: {c: i for i, c in enumerate(C[k])} for k in C}


def boundary(cell, k):
    """Cubical boundary: sum_p (-1)^p (F_p^0 - F_p^1)."""
    free, fixed = cell
    fixed = dict(fixed)
    res = []
    for p, coord in enumerate(free):
        for a, sgn in ((0, 1), (1, -1)):
            nf = free[:p] + free[p + 1 :]
            nfix = dict(fixed)
            nfix[coord] = a
            res.append((((-1) ** p) * sgn, (tuple(nf), tuple(sorted(nfix.items())))))
    return res


def boundary_matrix(k):
    """Matrix of d_k : C_k -> C_{k-1} with rows = (k-1)-cells."""
    M = np.zeros((len(C[k - 1]), len(C[k])), dtype=np.int64)
    for j, c in enumerate(C[k]):
        for s, fc in boundary(c, k):
            M[IDX[k - 1][fc], j] += s
    return M


def rank_mod_p(M, p):
    """Exact rank over F_p by Gaussian elimination."""
    A = (M % p).astype(np.int64).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i, c] % p), None)
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]) % p, -1, p)
        A[r] = (A[r] * inv) % p
        for i in range(rows):
            if i != r and A[i, c] % p:
                A[i] = (A[i] - A[i, c] * A[r]) % p
        r += 1
        if r == rows:
            break
    return r


def main():
    print("cell counts:", {k: len(C[k]) for k in range(4)})
    assert [len(C[k]) for k in range(4)] == [64, 192, 240, 160]

    B1, B2, B3 = boundary_matrix(1), boundary_matrix(2), boundary_matrix(3)
    print("B1@B2 max |entry|:", int(np.abs(B1 @ B2).max()))
    print("B2@B3 max |entry|:", int(np.abs(B2 @ B3).max()))
    assert not (B1 @ B2).any() and not (B2 @ B3).any()

    primes = [2, 3, 5, 7, 11, 13, 17]
    r1 = {p: rank_mod_p(B1, p) for p in primes}
    r2 = {p: rank_mod_p(B2, p) for p in primes}
    r3 = {p: rank_mod_p(B3, p) for p in primes}
    print("rank d1 mod p:", r1)
    print("rank d2 mod p:", r2)
    print("rank d3 mod p:", r3)
    assert set(r1.values()) == {63}
    assert set(r2.values()) == {129}
    assert set(r3.values()) == {111}

    n0, n1, n2 = len(C[0]), len(C[1]), len(C[2])
    for p in primes:
        b0 = n0 - r1[p]
        b1_graph = n1 - r1[p]
        b1_skel = n1 - r1[p] - r2[p]
        b2_skel = n2 - r2[p]
        print(
            f"p={p}: graph (b0,b1)=({b0},{b1_graph})  "
            f"2-skeleton (b0,b1,b2)=({b0},{b1_skel},{b2_skel})"
        )
        assert (b0, b1_graph) == (1, 129)
        assert (b0, b1_skel, b2_skel) == (1, 0, 111)

    print("Euler 2-skeleton:", n0 - n1 + n2, "= 1 + 0 + 111")
    print("All modular checks passed.")


if __name__ == "__main__":
    main()
