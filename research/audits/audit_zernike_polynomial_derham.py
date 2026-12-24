#!/usr/bin/env python3
"""Exact polynomial de Rham complex on the stereographic unit disk.

P_N --d0--> P_(N-1) du + P_(N-1) dv --d1--> P_(N-2) du^dv.
The polynomial spaces are the same total-degree spaces spanned by complete
Zernike families through the indicated degree, but monomials make d exact.
Inner products use the spherical conformal metric and angular average dtheta/2pi.
"""
from fractions import Fraction as Q


Pair = tuple[Q, Q]  # a + b*log(2)


def padd(x: Pair, y: Pair) -> Pair:
    return x[0]+y[0], x[1]+y[1]


def pscale(c: Q, x: Pair) -> Pair:
    return c*x[0], c*x[1]


def pzero() -> Pair:
    return Q(0), Q(0)


def j_moment(q: int) -> Pair:
    """Integral_0^1 t^q/(1+t) dt."""
    if q == 0:
        return Q(0), Q(1)
    a, b = j_moment(q-1)
    return Q(1, q)-a, -b


def radial_scalar_moment(p: int) -> Pair:
    """4 integral_0^1 r^(2p+1)/(1+r^2)^2 dr."""
    if p == 0:
        return Q(1), Q(0)
    a, b = j_moment(p-1)
    return 2*(p*a-Q(1, 2)), 2*p*b


def angular_average(a: int, b: int) -> Q:
    """(1/2pi) integral_0^(2pi) cos(theta)^a sin(theta)^b dtheta."""
    if a % 2 or b % 2:
        return Q(0)
    i, j = a//2, b//2
    numerator = 1
    for k in range(1, 2*i+1):
        numerator *= k
    for k in range(1, 2*j+1):
        numerator *= k
    denominator = 4**(i+j)
    for k in range(1, i+1):
        denominator *= k
    for k in range(1, j+1):
        denominator *= k
    for k in range(1, i+j+1):
        denominator *= k
    return Q(numerator, denominator)


def monomials(max_degree: int):
    if max_degree < 0:
        return []
    return [(a, total-a) for total in range(max_degree+1)
            for a in range(total+1)]


def scalar_mass_entry(alpha, beta) -> Pair:
    a, b = alpha
    c, d = beta
    x, y = a+c, b+d
    if x % 2 or y % 2:
        return pzero()
    angular = angular_average(x, y)
    radial = radial_scalar_moment((x+y)//2)
    return pscale(angular, radial)


def oneform_mass_entry(alpha, beta) -> Q:
    a, b = alpha
    c, d = beta
    x, y = a+c, b+d
    if x % 2 or y % 2:
        return Q(0)
    return angular_average(x, y) / (x+y+2)


def twoform_mass_entry(alpha, beta) -> Q:
    a, b = alpha
    c, d = beta
    x, y = a+c, b+d
    if x % 2 or y % 2:
        return Q(0)
    k = x+y
    radial = Q(1, 4)*(Q(1, k+2)+Q(2, k+4)+Q(1, k+6))
    return angular_average(x, y)*radial


def zero_matrix(rows: int, cols: int):
    return [[Q(0) for _ in range(cols)] for _ in range(rows)]


def d0_matrix(n: int):
    """Coefficient matrix for d:P_n -> (P_(n-1))^2."""
    s0, s1 = monomials(n), monomials(n-1)
    target = [("du", x) for x in s1] + [("dv", x) for x in s1]
    index = {x: i for i, x in enumerate(target)}
    D = zero_matrix(len(target), len(s0))
    for j, (a, b) in enumerate(s0):
        if a:
            D[index[("du", (a-1, b))]][j] = Q(a)
        if b:
            D[index[("dv", (a, b-1))]][j] = Q(b)
    return s0, target, D


def d1_matrix(n: int):
    """Coefficient matrix for d:(P_(n-1))^2 -> P_(n-2)."""
    s1, s2 = monomials(n-1), monomials(n-2)
    source = [("du", x) for x in s1] + [("dv", x) for x in s1]
    index = {x: i for i, x in enumerate(source)}
    D = zero_matrix(len(s2), len(source))
    for i, (a, b) in enumerate(s2):
        # d(P du + Q dv) = (partial_x Q - partial_y P) du^dv
        D[i][index[("dv", (a+1, b))]] = Q(a+1)
        D[i][index[("du", (a, b+1))]] = -Q(b+1)
    return source, s2, D


def matmul(A, B):
    if not A or not B:
        return []
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))), Q(0))
             for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [list(row) for row in zip(*A)] if A else []


def rank(matrix):
    if not matrix:
        return 0
    A = [list(map(Q, row)) for row in matrix]
    rows, cols = len(A), len(A[0])
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if A[i][c]), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        scale = A[r][c]
        A[r] = [v/scale for v in A[r]]
        for i in range(rows):
            if i != r and A[i][c]:
                scale = A[i][c]
                A[i] = [A[i][j]-scale*A[r][j] for j in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def mass_matrices(n: int):
    s0, one_source, D0 = d0_matrix(n)
    one_source2, s2, D1 = d1_matrix(n)
    assert one_source == one_source2
    s1 = monomials(n-1)
    M0 = [[scalar_mass_entry(x, y) for y in s0] for x in s0]
    M1scalar = [[oneform_mass_entry(x, y) for y in s1] for x in s1]
    M1 = [[Q(0) for _ in range(2*len(s1))] for _ in range(2*len(s1))]
    for i in range(len(s1)):
        for j in range(len(s1)):
            M1[i][j] = M1scalar[i][j]
            M1[i+len(s1)][j+len(s1)] = M1scalar[i][j]
    M2 = [[twoform_mass_entry(x, y) for y in s2] for x in s2]
    return (s0, one_source, s2), (M0, M1, M2), (D0, D1)


def weak_adjoint_numerators(n: int):
    """Return D0^T M1 and D1^T M2, the exact weak adjoint pairings."""
    _, (M0, M1, M2), (D0, D1) = mass_matrices(n)
    return matmul(transpose(D0), M1), matmul(transpose(D1), M2)


def audit_complex(max_n: int = 7):
    checks = 0
    for n in range(2, max_n+1):
        _, (s0, s1, s2), (D0, D1) = mass_matrices(n)
        assert matmul(D1, D0) == zero_matrix(len(s2), len(s0))
        assert rank(D0) == len(s0)-1
        assert rank(D1) == len(s2)
        assert len(s1)-rank(D1)-rank(D0) == 0
        checks += 1
    return checks


def audit_mass_symmetry(n: int = 5):
    (_, _, _), (M0, M1, M2), _ = mass_matrices(n)
    checks = 0
    for M in (M1, M2):
        for i in range(len(M)):
            for j in range(len(M)):
                assert M[i][j] == M[j][i]
                checks += 1
    for i in range(len(M0)):
        for j in range(len(M0)):
            assert M0[i][j] == M0[j][i]
            checks += 1
    return checks


def audit_weak_adjoint_shapes(n: int = 5):
    B0, B1 = weak_adjoint_numerators(n)
    assert len(B0) == len(monomials(n))
    assert len(B1) == 2*len(monomials(n-1))
    assert all(len(row) == 2*len(monomials(n-1)) for row in B0)
    assert all(len(row) == len(monomials(n-2)) for row in B1)
    return sum(map(len, B0))+sum(map(len, B1))


def main():
    print("PASS exact polynomial de Rham complexes:", audit_complex())
    print("PASS exact symmetry of metric mass matrices:", audit_mass_symmetry())
    print("PASS weak metric-adjoint pairing shapes:", audit_weak_adjoint_shapes())
    print("For P_2 -> (P_1)^2 -> P_0: dimensions 6 -> 6 -> 1.")
    print("Ranks are 5 and 1; polynomial cohomology dimensions are (1,0,0).")
    print("LIMIT: weak adjoint numerators are supplied; coefficient adjoints require solving mass systems.")
    print("LIMIT: disk complex only; no equatorial gluing or Q6 chain map.")


if __name__ == "__main__":
    main()
