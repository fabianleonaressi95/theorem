#!/usr/bin/env python3
"""Exact coefficient metric adjoints and Hodge Laplacians over Q(log(2))."""
from fractions import Fraction as Q

from research.audits.audit_zernike_polynomial_derham import (
    mass_matrices, monomials, transpose, matmul,
)


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p or [Q(0)])


def padd(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else Q(0)) +
                 (b[i] if i < len(b) else Q(0)) for i in range(n)])


def pneg(a):
    return tuple(-x for x in a)


def pmul(a, b):
    out = [Q(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return trim(out)


def pzero(a):
    return len(trim(a)) == 1 and trim(a)[0] == 0


class RF:
    """Rational function in L=log(2), represented by polynomial quotient."""
    __slots__ = ("n", "d")

    def __init__(self, numerator=0, denominator=1):
        self.n = trim(numerator if isinstance(numerator, (tuple, list)) else (Q(numerator),))
        self.d = trim(denominator if isinstance(denominator, (tuple, list)) else (Q(denominator),))
        if pzero(self.d):
            raise ZeroDivisionError("zero polynomial denominator")

    @staticmethod
    def coerce(x):
        return x if isinstance(x, RF) else RF(x)

    def __add__(self, other):
        o = RF.coerce(other)
        return RF(padd(pmul(self.n, o.d), pmul(o.n, self.d)),
                  pmul(self.d, o.d))

    __radd__ = __add__

    def __neg__(self):
        return RF(pneg(self.n), self.d)

    def __sub__(self, other):
        return self + (-RF.coerce(other))

    def __rsub__(self, other):
        return RF.coerce(other) - self

    def __mul__(self, other):
        o = RF.coerce(other)
        return RF(pmul(self.n, o.n), pmul(self.d, o.d))

    __rmul__ = __mul__

    def __truediv__(self, other):
        o = RF.coerce(other)
        if pzero(o.n):
            raise ZeroDivisionError
        return RF(pmul(self.n, o.d), pmul(self.d, o.n))

    def __rtruediv__(self, other):
        return RF.coerce(other) / self

    def __eq__(self, other):
        o = RF.coerce(other)
        return pzero(padd(pmul(self.n, o.d), pneg(pmul(o.n, self.d))))

    def __bool__(self):
        return not pzero(self.n)

    def __repr__(self):
        return f"RF({self.n!r}/{self.d!r})"


ZERO, ONE, LOG2 = RF(0), RF(1), RF((0, 1))


def lift_matrix(A, log_entries=False):
    if log_entries:
        return [[RF((x[0], x[1])) for x in row] for row in A]
    return [[RF(x) for x in row] for row in A]


def mmul(A, B):
    if not A or not B:
        return []
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))), ZERO)
             for j in range(len(B[0]))] for i in range(len(A))]


def mtranspose(A):
    return [list(row) for row in zip(*A)] if A else []


def mzero(rows, cols):
    return [[ZERO for _ in range(cols)] for _ in range(rows)]


def madd(A, B):
    return [[A[i][j]+B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def solve(A, B):
    """Gauss-Jordan solve over Q(L); A is square and B may have many columns."""
    n, m = len(A), len(B[0])
    aug = [list(A[i])+list(B[i]) for i in range(n)]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col]), None)
        if pivot is None:
            raise ValueError("singular mass matrix")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        p = aug[col][col]
        aug[col] = [x/p for x in aug[col]]
        for r in range(n):
            if r != col and aug[r][col]:
                q = aug[r][col]
                aug[r] = [aug[r][j]-q*aug[col][j]
                          for j in range(n+m)]
    return [row[n:] for row in aug]


def assert_matrix_equal(A, B):
    assert len(A) == len(B)
    assert all(len(x) == len(y) for x, y in zip(A, B))
    assert all(A[i][j] == B[i][j]
               for i in range(len(A)) for j in range(len(A[0])))


def build_hodge(n=2):
    (_, _, _), (M0raw, M1raw, M2raw), (D0raw, D1raw) = mass_matrices(n)
    M0 = lift_matrix(M0raw, log_entries=True)
    M1, M2 = lift_matrix(M1raw), lift_matrix(M2raw)
    D0, D1 = lift_matrix(D0raw), lift_matrix(D1raw)

    # Solve the defining Riesz-representation systems, not merely their RHS.
    D0star = solve(M0, mmul(mtranspose(D0), M1))
    D1star = solve(M1, mmul(mtranspose(D1), M2))

    Delta0 = mmul(D0star, D0)
    Delta1 = madd(mmul(D0, D0star), mmul(D1star, D1))
    Delta2 = mmul(D1, D1star)

    # Exact adjoint identities and symmetry of the resulting Hodge operators.
    assert_matrix_equal(mmul(M0, D0star), mmul(mtranspose(D0), M1))
    assert_matrix_equal(mmul(M1, D1star), mmul(mtranspose(D1), M2))
    assert_matrix_equal(mmul(M0, Delta0), mtranspose(mmul(M0, Delta0)))
    assert_matrix_equal(mmul(M1, Delta1), mtranspose(mmul(M1, Delta1)))
    assert_matrix_equal(mmul(M2, Delta2), mtranspose(mmul(M2, Delta2)))
    return (D0star, D1star), (Delta0, Delta1, Delta2)


def audit_smallest_hodge():
    (D0s, D1s), (L0, L1, L2) = build_hodge(2)
    assert [len(L) for L in (L0, L1, L2)] == [6, 6, 1]
    # The constant basis vector is in the kernel; in a non-orthogonal basis
    # the corresponding matrix row need not vanish.
    assert all(L0[i][0] == ZERO for i in range(len(L0)))
    # Top-degree Laplacian is nonzero and positive-dimensional.
    assert L2[0][0]
    return sum(map(len, (L0, L1, L2)))


if __name__ == "__main__":
    print("PASS exact Q(log(2)) metric adjoint solves and Hodge Laplacians:",
          audit_smallest_hodge())
    print("PASS: Riesz identities and mass-weighted symmetry in degrees 0,1,2.")
    print("SCOPE: exact symbolic certificate for N=2; larger truncations need expression-growth control.")
