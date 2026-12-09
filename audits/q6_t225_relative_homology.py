"""Exact integral relative-homology certificate for the Q6 two-sheet pair.

Builds C_*(K,A) in degrees 0,1,2, verifies d1*d2=0, and checks
unimodular maximal minors. No floating-point linear algebra is used.
"""
from itertools import combinations, product

N = 6
LOWER_BOUNDARY = 3

D1_PIVOT_COLUMNS = [
    0, 1, 2, 3, 4, 6, 7, 9, 10, 12, 13, 14, 17, 20, 23, 25, 28, 31,
    33, 36, 38, 40,
]
D2_PIVOT_ROWS = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19,
    20, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 33, 34, 35, 36, 38, 41,
    42, 43, 44, 45, 46, 47, 48, 49, 50, 52, 53, 54, 55, 56, 57, 58, 60,
    61, 62, 63, 65, 68, 69, 70, 71, 72, 73, 74, 76, 77, 78, 79, 81, 84,
    85, 87, 89, 92,
]
D2_PIVOT_COLUMNS = list(range(60)) + [66, 67, 68, 69, 77, 78, 79, 80,
                                       88, 89, 90, 91, 99, 110, 121]


def weight(v):
    return sum(v)


def determinant_bareiss(matrix):
    """Exact determinant over Z, using fraction-free Bareiss elimination."""
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k] != 0), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                if numerator % previous:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[n - 1][n - 1]


def build_relative_boundaries():
    vertices = list(product((0, 1), repeat=N))
    in_a = {v for v in vertices if weight(v) <= LOWER_BOUNDARY}
    rel_vertices = [v for v in vertices if v not in in_a]
    v_index = {v: i for i, v in enumerate(rel_vertices)}

    # Canonically oriented edges point from bit 0 to bit 1.
    edges = []
    for v in vertices:
        for axis in range(N):
            if v[axis] == 0:
                u = list(v)
                u[axis] = 1
                u = tuple(u)
                if not (v in in_a and u in in_a):
                    edges.append((v, u))
    e_index = {e: i for i, e in enumerate(edges)}

    squares = []
    for axes in combinations(range(N), 2):
        fixed_axes = [i for i in range(N) if i not in axes]
        for fixed in product((0, 1), repeat=N - 2):
            q = {}
            for a, b in product((0, 1), repeat=2):
                v = [0] * N
                v[axes[0]], v[axes[1]] = a, b
                for axis, bit in zip(fixed_axes, fixed):
                    v[axis] = bit
                q[a, b] = tuple(v)
            cycle = [q[0, 0], q[1, 0], q[1, 1], q[0, 1]]
            if not all(v in in_a for v in cycle):
                squares.append(cycle)

    d1 = [[0] * len(edges) for _ in rel_vertices]
    for j, (a, b) in enumerate(edges):
        if b in v_index:
            d1[v_index[b]][j] += 1
        if a in v_index:
            d1[v_index[a]][j] -= 1

    d2 = [[0] * len(squares) for _ in edges]
    for j, cycle in enumerate(squares):
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            # Edges contained in A vanish in the relative chain group.
            if a in in_a and b in in_a:
                continue
            if sum(x == 0 and y == 1 for x, y in zip(a, b)) == 1:
                edge = (a, b)
                coefficient = 1
            else:
                edge = (b, a)
                coefficient = -1
            d2[e_index[edge]][j] += coefficient

    return rel_vertices, edges, squares, d1, d2


def audit():
    rel_vertices, edges, squares, d1, d2 = build_relative_boundaries()
    n0, n1, n2 = len(rel_vertices), len(edges), len(squares)

    # Exact chain identity.
    for i in range(n0):
        for j in range(n2):
            value = sum(d1[i][k] * d2[k][j] for k in range(n1))
            assert value == 0

    d1_minor = [[d1[i][j] for j in D1_PIVOT_COLUMNS]
                for i in range(n0)]
    d1_det = determinant_bareiss(d1_minor)
    assert d1_det == -1

    d2_minor = [[d2[i][j] for j in D2_PIVOT_COLUMNS]
                for i in D2_PIVOT_ROWS]
    d2_det = determinant_bareiss(d2_minor)
    assert d2_det == 1

    # rank(d1)=22. Since d1*d2=0, rank(d2)<=96-22=74.
    # The unimodular 74-minor gives rank(d2)>=74 and primitive image.
    rank_d1, rank_d2 = n0, n1 - n0
    assert (n0, n1, n2) == (22, 96, 165)
    assert rank_d1 == 22 and rank_d2 == 74

    # A kernel of a homomorphism to a free abelian group is primitive.
    # im(d2) is primitive in Z^96 because its maximal-minor gcd is 1.
    # The inclusion im(d2) <= ker(d1), with equal rank 74, is therefore
    # equality. Thus H1=0 integrally, not merely over Q.
    betti = (n0 - rank_d1, n1 - rank_d1 - rank_d2, n2 - rank_d2)
    assert betti == (0, 0, 91)

    return {
        "relative_chain_dimensions_C0_C1_C2": (n0, n1, n2),
        "boundary_ranks_d1_d2": (rank_d1, rank_d2),
        "unimodular_minor_determinants": (d1_det, d2_det),
        "chain_identity": "d1*d2=0 over Z",
        "relative_betti_numbers": betti,
        "relative_homology": {
            "H0": "0", "H1": "0", "H2": "Z^91"
        },
        "torsion_in_H1": False,
        "method": "exact integer enumeration and Bareiss determinants",
    }


if __name__ == "__main__":
    print(audit())
