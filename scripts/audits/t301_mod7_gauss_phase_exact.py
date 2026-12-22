#!/usr/bin/env python3
"""Exact period-7 Davenport--Heilbronn character/Gauss-phase certificate.

All arithmetic is exact in Q(zeta_42)=Q(zeta_7,zeta_6), represented as
Q[X]/Phi_42(X), with zeta_42 represented by X. No floating point or
third-party dependency is used.
"""
from __future__ import annotations
from fractions import Fraction

DEGREE = 12
# Phi_42(X)=X^12+X^11-X^9-X^8+X^6-X^4-X^3+X+1.
# Hence X^12 = -X^11+X^9+X^8-X^6+X^4+X^3-X-1.
REDUCTION = {
    11: Fraction(-1), 9: Fraction(1), 8: Fraction(1),
    6: Fraction(-1), 4: Fraction(1), 3: Fraction(1),
    1: Fraction(-1), 0: Fraction(-1),
}


def zero():
    return [Fraction(0) for _ in range(DEGREE)]


def one():
    out = zero()
    out[0] = Fraction(1)
    return out


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def neg(a):
    return [-x for x in a]


def sub(a, b):
    return add(a, neg(b))


def scale(a, scalar):
    c = Fraction(scalar)
    return [x * c for x in a]


def mul(a, b):
    coeff = [Fraction(0) for _ in range(2 * DEGREE - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            coeff[i + j] += x * y
    for k in range(len(coeff) - 1, DEGREE - 1, -1):
        top = coeff[k]
        if top:
            for j, value in REDUCTION.items():
                coeff[k - DEGREE + j] += top * value
    return coeff[:DEGREE]


def inverse(a):
    """Solve a*b=1 by exact rational Gaussian elimination."""
    columns = []
    for j in range(DEGREE):
        basis = zero()
        basis[j] = Fraction(1)
        columns.append(mul(a, basis))
    target = one()
    matrix = [
        [columns[j][i] for j in range(DEGREE)] + [target[i]]
        for i in range(DEGREE)
    ]
    for col in range(DEGREE):
        pivot = next((r for r in range(col, DEGREE) if matrix[r][col]), None)
        if pivot is None:
            raise ZeroDivisionError("element is not invertible in Q(zeta_42)")
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        divisor = matrix[col][col]
        matrix[col] = [entry / divisor for entry in matrix[col]]
        for row in range(DEGREE):
            if row != col and matrix[row][col]:
                factor = matrix[row][col]
                matrix[row] = [
                    matrix[row][j] - factor * matrix[col][j]
                    for j in range(DEGREE + 1)
                ]
    return [matrix[i][-1] for i in range(DEGREE)]


def power(a, exponent):
    if exponent < 0:
        return power(inverse(a), -exponent)
    result = one()
    while exponent:
        if exponent & 1:
            result = mul(result, a)
        a = mul(a, a)
        exponent //= 2
    return result


def assert_zero(name, value):
    if value != zero():
        raise AssertionError(f"{name} failed: {value}")
    print(f"PASS {name}")


def main():
    zeta42 = zero()
    zeta42[1] = Fraction(1)
    zeta7 = power(zeta42, 6)
    zeta6 = power(zeta42, 7)
    zeta7_inv = inverse(zeta7)
    zeta6_inv = inverse(zeta6)

    # alpha = 1/(2 cos(2*pi/7)) = 1/(zeta_7+zeta_7^-1).
    alpha = inverse(add(zeta7, zeta7_inv))
    alpha_poly = add(
        add(power(alpha, 3), scale(power(alpha, 2), 2)),
        sub(neg(alpha), one()),
    )
    assert_zero("alpha^3 + 2 alpha^2 - alpha - 1 = 0", alpha_poly)

    # chi is the primitive order-6 character with chi(3)=zeta_6.
    powers_of_3 = [1, 3, 2, 6, 4, 5]
    chi_values = [power(zeta6, j) for j in range(6)]
    coeff_by_residue = {
        1: one(),
        2: neg(add(one(), alpha)),
        3: neg(alpha),
        4: alpha,
        5: add(one(), alpha),
        6: neg(one()),
    }

    # Exact C6 Fourier transform of the six periodic coefficients.
    fourier = []
    for j in range(6):
        total = zero()
        for m, residue in enumerate(powers_of_3):
            total = add(
                total,
                mul(coeff_by_residue[residue], power(zeta6, -j * m)),
            )
        fourier.append(scale(total, Fraction(1, 6)))

    sqrt_minus_3 = sub(zeta6, zeta6_inv)
    i_times_t7 = scale(
        mul(sqrt_minus_3, add(scale(alpha, 2), one())), Fraction(1, 3)
    )
    c1 = scale(add(one(), i_times_t7), Fraction(1, 2))
    c5 = scale(sub(one(), i_times_t7), Fraction(1, 2))
    assert_zero("Fourier coefficient c0", fourier[0])
    assert_zero("Fourier coefficient c2", fourier[2])
    assert_zero("Fourier coefficient c3", fourier[3])
    assert_zero("Fourier coefficient c4", fourier[4])
    assert_zero("Fourier coefficient c1-(1+i*t7)/2", sub(fourier[1], c1))
    assert_zero("Fourier coefficient c5-(1-i*t7)/2", sub(fourier[5], c5))

    # Primitive order-6 Gauss sum tau(chi), and quadratic Gauss sum g(chi_7).
    tau = zero()
    for m, residue in enumerate(powers_of_3):
        tau = add(tau, mul(chi_values[m], power(zeta7, residue)))
    legendre = {1: 1, 2: 1, 3: -1, 4: 1, 5: -1, 6: -1}
    gauss_quadratic = zero()
    for residue, sign in legendre.items():
        gauss_quadratic = add(
            gauss_quadratic, scale(power(zeta7, residue), sign)
        )
    assert_zero("quadratic Gauss sum squared plus 7", add(
        mul(gauss_quadratic, gauss_quadratic), scale(one(), 7)
    ))

    # Exact root-number relation:
    # tau(chi) = -i*sqrt(7)*(1-i*t7)/(1+i*t7).
    # Here i*sqrt(7) is the quadratic Gauss sum and i*t7 is above.
    phase = mul(
        neg(gauss_quadratic),
        mul(sub(one(), i_times_t7), inverse(add(one(), i_times_t7))),
    )
    assert_zero("exact order-6 Gauss/root-number phase", sub(tau, phase))

    print("T301-B exact cyclotomic audit: PASS")
    print("Field: Q(zeta_42), basis 1,zeta_42,...,zeta_42^11")
    print("f3 Fourier support: characters chi and conjugate chi only")
    print("Gauss phase: exact, not a floating-point comparison")


if __name__ == "__main__":
    main()
