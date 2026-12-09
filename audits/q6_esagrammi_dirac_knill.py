#!/usr/bin/env python3
"""Audit the 1+7+7+49 esagrammi split, the sqrt(7) sector, and cubical Hodge data.

The seven-state graph is Q3 with the reference (K'un) vertex removed.
The 64-state set is Q3 x Q3, split relative to that reference in each factor.
The cubical complex is the full standard 6-cube, not the 7-vertex graph.

Numerical spectral checks are labelled as such. The topological conclusion
that the cube is contractible is exact (product of six intervals).
"""
from itertools import product
from math import comb
import numpy as np
import sympy as sp

BITS3 = list(product((0, 1), repeat=3))
KUN = (1, 1, 1)


def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))


def induced_seven_graph():
    vertices = [v for v in BITS3 if v != KUN]
    B = sp.zeros(7)
    for i, a in enumerate(vertices):
        for j, b in enumerate(vertices):
            if hamming(a, b) == 1:
                B[i, j] = 1
    return vertices, B


def check_seven_state_sqrt7():
    vertices, B = induced_seven_graph()
    x = sp.symbols("x")
    expected = x * (x - 1)**2 * (x + 1)**2 * (x**2 - 7)
    charpoly = sp.factor(B.charpoly(x).as_expr())
    assert sp.expand(charpoly - expected) == 0

    I = sp.eye(7)
    P = B**2 * (B**2 - I) / sp.Integer(42)
    assert P == P.T
    assert P**2 == P
    assert P.rank() == 2
    assert B**2 * P == 7 * P

    degrees = sp.diag(*[sum(B[i, j] for j in range(7)) for i in range(7)])
    laplacian = degrees - B
    commutator = P * laplacian - laplacian * P
    assert commutator != sp.zeros(7)
    print("7-state graph vertices:", len(vertices))
    print("charpoly(B):", charpoly)
    print("P7 exact projector: symmetric, idempotent, rank 2")
    print("B^2 P7 = 7 P7: exact")
    print("commutator [P7,L_graph] nonzero: exact")


def check_64_state_split():
    states = list(product(BITS3, BITS3))
    assert len(states) == 64
    sectors = {
        "reference": [s for s in states if s[0] == KUN and s[1] == KUN],
        "lower": [s for s in states if s[0] != KUN and s[1] == KUN],
        "upper": [s for s in states if s[0] == KUN and s[1] != KUN],
        "mixed": [s for s in states if s[0] != KUN and s[1] != KUN],
    }
    assert {k: len(v) for k, v in sectors.items()} == {
        "reference": 1, "lower": 7, "upper": 7, "mixed": 49
    }
    owner = {s: name for name, group in sectors.items() for s in group}
    cuts = {}
    for a in states:
        for b in states:
            if a < b and hamming(a[0], b[0]) + hamming(a[1], b[1]) == 1:
                u, v = owner[a], owner[b]
                if u != v:
                    key = tuple(sorted((u, v)))
                    cuts[key] = cuts.get(key, 0) + 1
    expected = {
        ("lower", "reference"): 3,
        ("reference", "upper"): 3,
        ("lower", "mixed"): 21,
        ("mixed", "upper"): 21,
    }
    assert cuts == expected, (cuts, expected)

    B = sp.Matrix([[int(hamming(a, b) == 1) for b in BITS3 if b != KUN]
                   for a in BITS3 if a != KUN])
    I7 = sp.eye(7)
    AM = sp.kronecker_product(B, I7) + sp.kronecker_product(I7, B)
    P7 = B**2 * (B**2 - I7) / sp.Integer(42)
    PM = sp.kronecker_product(P7, P7)
    assert PM.rank() == 4
    assert AM**2 * PM == 14 * PM + 2 * sp.kronecker_product(B, B) * PM
    print("64 states:", {k: len(v) for k, v in sectors.items()})
    print("cross-sector cube edges:", cuts)
    print("rank(P7 tensor P7):", PM.rank())


def cubical_cells(n=6):
    """Cells are words in {0,1,*}; * marks an oriented interval coordinate."""
    for cell in product((0, 1, None), repeat=n):
        yield cell


def boundary_matrix(n, k, cells_by_dim):
    """Integer cellular boundary C_k -> C_(k-1), with axes ordered."""
    cols = cells_by_dim[k]
    rows = cells_by_dim[k - 1]
    row_index = {cell: i for i, cell in enumerate(rows)}
    M = sp.zeros(len(rows), len(cols))
    for j, cell in enumerate(cols):
        axes = [i for i, value in enumerate(cell) if value is None]
        for pos, axis in enumerate(axes):
            low = list(cell)
            high = list(cell)
            low[axis] = 0
            high[axis] = 1
            sign = (-1) ** pos
            M[row_index[tuple(high)], j] += sign
            M[row_index[tuple(low)], j] -= sign
    return M


def check_cubical_hodge():
    n = 6
    cells_by_dim = {
        k: [c for c in cubical_cells(n) if sum(v is None for v in c) == k]
        for k in range(n + 1)
    }
    counts = [len(cells_by_dim[k]) for k in range(n + 1)]
    assert counts == [comb(n, k) * 2**(n-k) for k in range(n+1)]
    assert counts == [64, 192, 240, 160, 60, 12, 1]

    boundaries = {0: sp.zeros(0, counts[0])}
    for k in range(1, n + 1):
        boundaries[k] = boundary_matrix(n, k, cells_by_dim)
    for k in range(2, n + 1):
        assert boundaries[k-1] * boundaries[k] == sp.zeros(
            counts[k-2], counts[k]
        )

    # Contractibility of I^6 gives these exact Betti numbers. The chain
    # dimensions then determine ranks of partial_1,...,partial_6.
    betti = [1, 0, 0, 0, 0, 0, 0]
    ranks_with_terminal_zero = []
    previous_rank = 0
    for k in range(n + 1):
        rank_dk = counts[k] - betti[k] - previous_rank
        ranks_with_terminal_zero.append(rank_dk)
        previous_rank = rank_dk
    assert ranks_with_terminal_zero == [63, 129, 111, 49, 11, 1, 0]
    boundary_ranks = ranks_with_terminal_zero[:-1]
    euler = sum((-1)**k * counts[k] for k in range(n+1))
    assert euler == 1

    # H_k = partial_k^T partial_k + partial_(k+1) partial_(k+1)^T.
    hodge = []
    for k in range(n + 1):
        dk = boundaries[k]
        if k < n:
            dnext = boundaries[k+1]
            upper_term = dnext * dnext.T
        else:
            upper_term = sp.zeros(counts[k], counts[k])
        Hk = dk.T * dk + upper_term
        hodge.append(np.array(Hk.tolist(), dtype=float))

    # Numerical McKean-Singer check; exact identity follows from the
    # finite-dimensional Hodge theorem and the exact Betti numbers above.
    for t in (0.1, 0.5, 1.0, 2.0):
        st = 0.0
        for k, Hk in enumerate(hodge):
            eigenvalues = np.linalg.eigvalsh(Hk)
            st += (-1)**k * float(np.exp(-t * eigenvalues).sum())
        assert abs(st - 1.0) < 2e-10, (t, st)
        print(f"McKean-Singer numerical supertrace t={t}: {st:.15g}")

    print("cubical cell counts:", counts)
    print("boundary ranks rank(partial_k), k=1..6:", boundary_ranks)
    print("Betti numbers:", betti, "Euler characteristic:", euler)
    print("partial_(k-1) partial_k = 0: exact integer checks")


def main():
    check_seven_state_sqrt7()
    check_64_state_split()
    check_cubical_hodge()


if __name__ == "__main__":
    main()
