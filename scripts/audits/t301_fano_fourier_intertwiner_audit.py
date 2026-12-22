#!/usr/bin/env python3
"""T301-F: exact Fourier form of the Fano point-line intertwiner.

Standard-library only.  The calculation is exact in Q(zeta_42), with
Phi_42(X)=X^12-X^6+1.  It separates the additive Singer C7 transform
from the multiplicative C6 character transform.
"""
from fractions import Fraction
from itertools import product

N = 12
ZERO = tuple(Fraction(0) for _ in range(N))
ONE = (Fraction(1),) + tuple(Fraction(0) for _ in range(N))


def add(a, b):
    return tuple(a[i] + b[i] for i in range(N))


def scale(a, c):
    c = Fraction(c)
    return tuple(c * x for x in a)


def mul(a, b):
    tmp = [Fraction(0) for _ in range(2 * N - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            tmp[i + j] += x * y
    # Phi_42(X)=X^12-X^6+1, hence X^k=X^(k-6)-X^(k-12).
    for k in range(len(tmp) - 1, N - 1, -1):
        c = tmp[k]
        if c:
            tmp[k - 6] += c
            tmp[k - 12] -= c
            tmp[k] = Fraction(0)
    return tuple(tmp[:N])


def power(a, n):
    out = ONE
    for _ in range(n):
        out = mul(out, a)
    return out


X = (Fraction(0), Fraction(1)) + tuple(Fraction(0) for _ in range(N - 2))
ZETA42 = X
ZETA7 = power(X, 6)
ZETA6 = power(X, 7)


def zpow(z, n):
    return power(z, n % 42)


def equal(a, b):
    return all(x == y for x, y in zip(a, b))


def apply(M, v):
    out = 0
    for i, row in enumerate(M):
        out |= ((row & v).bit_count() & 1) << i
    return out


def matmul(A, B):
    return tuple(
        __import__("functools").reduce(
            int.__xor__, (B[j] for j in range(3) if (row >> j) & 1), 0
        )
        for row in A
    )


I3 = (1, 2, 4)


def inverse(A, group):
    for B in group:
        if matmul(A, B) == I3 and matmul(B, A) == I3:
            return B
    raise AssertionError("singular matrix")


def transpose(A):
    return tuple(
        sum(((A[i] >> j) & 1) << i for i in range(3))
        for j in range(3)
    )


def dot(x, y):
    return (x & y).bit_count() & 1


def main():
    # Build the Singer C7 point orbit and the contragredient line orbit.
    gl = [
        tuple(rows)
        for rows in product(range(8), repeat=3)
        if len({apply(tuple(rows), v) for v in range(8)}) == 8
    ]
    A = (4, 5, 2)  # multiplication by u, u^3=u+1, on F_8
    Ait = transpose(inverse(A, gl))
    points, lines = [1], [1]
    for _ in range(6):
        points.append(apply(A, points[-1]))
        lines.append(apply(Ait, lines[-1]))
    assert points == [1, 2, 4, 3, 6, 7, 5]
    assert lines == [1, 3, 7, 6, 5, 2, 4]

    M = tuple(
        tuple(1 if dot(points[j], lines[k]) == 0 else 0 for k in range(7))
        for j in range(7)
    )
    D = tuple(k for k, x in enumerate(M[0]) if x == 1)
    assert D == (3, 5, 6)
    assert all(sum(row) == 3 for row in M)
    assert all(sum(M[i][j] for i in range(7)) == 3 for j in range(7))

    # Exact design identity M M^T = 2I + J.
    for i in range(7):
        for j in range(7):
            lhs = sum(M[i][k] * M[j][k] for k in range(7))
            assert lhs == (9 if i == j else 1)

    # Quadratic Gauss sum G(chi_7)=sum chi_7(a) zeta_7^a.
    squares = {1, 2, 4}
    chi = lambda a: 1 if a in squares else -1
    G = ZERO
    for a in range(1, 7):
        G = add(G, scale(zpow(ZETA7, a), chi(a)))
    assert equal(mul(G, G), scale(ONE, -7))

    # Additive Fourier eigenvalues of the circulant incidence matrix:
    # lambda_m = sum_{d in D} zeta_7^(m d)
    #          = (-1 - chi_7(m) G(chi_7))/2, m != 0.
    lam = {}
    for m in range(1, 7):
        value = ZERO
        for d in D:
            value = add(value, zpow(ZETA7, m * d))
        expected = scale(add(scale(ONE, -1), scale(G, -chi(m))), Fraction(1, 2))
        assert equal(value, expected)
        lam[m] = value

    # Multiplicative C6 Fourier basis.  3 generates F_7^*:
    # 1,3,2,6,4,5.  Character index a is the vector
    # v_a = sum_j zeta_6^(a j) e_(3^j).
    # In this basis M acts by
    # M v_a = -1/2 v_a - G/2 v_(a+3).
    generator_orbit = [pow(3, j, 7) for j in range(6)]
    assert generator_orbit == [1, 3, 2, 6, 4, 5]
    C = []
    for a in range(6):
        row = []
        for b in range(6):
            coefficient = ZERO
            for j, m in enumerate(generator_orbit):
                coefficient = add(
                    coefficient,
                    mul(lam[m], zpow(ZETA6, (b - a) * j)),
                )
            coefficient = scale(coefficient, Fraction(1, 6))
            target = scale(ONE, Fraction(-1, 2)) if a == b else ZERO
            if b == (a + 3) % 6:
                target = scale(G, Fraction(-1, 2))
            assert equal(coefficient, target)
            row.append(coefficient)
        C.append(row)

    # The zero mode is the constant vector, eigenvalue 3.  Centering
    # M by (3/7)J kills it; on the augmentation module the singular
    # values are all sqrt(2), so U=(M-(3/7)J)/sqrt(2) is unitary.
    print("T301-F exact Fourier intertwiner: PASS")
    print("Fano difference set D = {3,5,6} in Singer coordinates")
    print("G(chi_7)^2 = -7; lambda_m = (-1-chi_7(m)G)/2 for m != 0")
    print("C6-character matrix: C[a,b] = -1/2 delta(a,b) - G/2 delta(b,a+3)")
    print("Primitive order-6 labels a=1,5 couple respectively to a=4,2")
    print("Normalized augmentation intertwiner: U = (M-(3/7)J)/sqrt(2)")
    print("The order-6 Davenport-Heilbronn phase t_7 is not identified with G(chi_7).")


if __name__ == "__main__":
    main()
