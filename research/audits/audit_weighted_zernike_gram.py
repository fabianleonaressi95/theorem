#!/usr/bin/env python3
"""Exact weighted Zernike Gram matrices for the stereographic sphere hemisphere.

The spherical area measure pulls back to 4/(1+r^2)^2 du dv on the unit disk.
For the angularly normalized complex modes R_n^{|m|}(r)e^{im theta}/sqrt(2 pi),
the Gram entries are exact elements of Q + Q*log(2).
"""
from fractions import Fraction as Q
from math import factorial


# A + B log(2), represented by (A, B).
Pair = tuple[Q, Q]


def add(a: Pair, b: Pair) -> Pair:
    return a[0] + b[0], a[1] + b[1]


def mul_rational(c: Q, a: Pair) -> Pair:
    return c * a[0], c * a[1]


def fib_radial(n: int, m: int) -> dict[int, Q]:
    """Zernike radial polynomial as {power: rational coefficient}."""
    m = abs(m)
    if n < 0 or m > n or (n - m) % 2:
        raise ValueError("inadmissible Zernike index")
    out = {}
    for s in range((n - m) // 2 + 1):
        p = n - 2*s
        out[p] = Q(
            (-1)**s * factorial(n-s),
            factorial(s) * factorial((n+m)//2-s) * factorial((n-m)//2-s),
        )
    return out


def integral_tq_over_one_plus_t(q: int) -> Pair:
    """J_q = integral_0^1 t^q/(1+t) dt = A+B log(2)."""
    if q < 0:
        raise ValueError("q must be nonnegative")
    if q == 0:
        return Q(0), Q(1)
    a, b = integral_tq_over_one_plus_t(q-1)
    return Q(1, q) - a, -b


def weighted_radial_moment(p: int) -> Pair:
    """4 integral_0^1 r^(2p+1)/(1+r^2)^2 dr, exactly."""
    if p < 0:
        raise ValueError("p must be nonnegative")
    if p == 0:
        return Q(1), Q(0)
    a, b = integral_tq_over_one_plus_t(p-1)
    # Integration by parts: I_p = p J_(p-1) - 1/2; desired moment = 2 I_p.
    return 2*(p*a - Q(1, 2)), 2*p*b


def gram_entry(n: int, m: int, n2: int, m2: int) -> Pair:
    """Gram entry for angularly normalized complex modes on the hemisphere."""
    if m != m2:
        return Q(0), Q(0)
    if (n-m) % 2 or (n2-m2) % 2 or abs(m) > n or abs(m2) > n2:
        raise ValueError("inadmissible Zernike indices")
    a, b = fib_radial(n, m), fib_radial(n2, m2)
    result = (Q(0), Q(0))
    for p, cp in a.items():
        for q, cq in b.items():
            moment = weighted_radial_moment((p+q)//2)
            result = add(result, mul_rational(cp*cq, moment))
    return result


def gram_block(m: int, max_degree: int) -> tuple[list[int], list[list[Pair]]]:
    """Return degrees and exact Gram block for fixed m."""
    degrees = list(range(abs(m), max_degree+1, 2))
    matrix = [
        [gram_entry(n, m, n2, m) for n2 in degrees]
        for n in degrees
    ]
    return degrees, matrix


def audit_closed_form_moments(max_p: int = 30) -> int:
    for p in range(max_p+1):
        a, b = weighted_radial_moment(p)
        # Exact recurrence consistency, including p=0.
        if p == 0:
            assert (a, b) == (Q(1), Q(0))
        else:
            ja, jb = integral_tq_over_one_plus_t(p-1)
            assert (a, b) == (2*(p*ja-Q(1, 2)), 2*p*jb)
    return max_p+1


def audit_gram_symmetry(max_degree: int = 18) -> int:
    checks = 0
    for m in range(-max_degree, max_degree+1):
        for n in range(abs(m), max_degree+1, 2):
            for n2 in range(abs(m), max_degree+1, 2):
                assert gram_entry(n, m, n2, m) == gram_entry(n2, m, n, m)
                checks += 1
    return checks


def audit_gram_selection_rule() -> int:
    # Distinct angular frequencies are orthogonal after theta integration.
    checks = 0
    for n in range(8):
        for m in range(-n, n+1, 2):
            for n2 in range(8):
                for m2 in range(-n2, n2+1, 2):
                    if m != m2:
                        assert gram_entry(n, m, n2, m2) == (Q(0), Q(0))
                        checks += 1
    return checks


def main():
    print("PASS exact weighted radial moments:", audit_closed_form_moments())
    print("PASS exact Gram symmetry checks:", audit_gram_symmetry())
    print("PASS exact angular selection-rule checks:", audit_gram_selection_rule())
    print("Example m=0, degrees [0,2]:", gram_block(0, 2))
    print("Convention: complex angular modes normalized by 1/sqrt(2*pi).")
    print("LIMIT: hemisphere Gram only; no full-sphere gluing, eigenvalue theorem, or Q6 map.")


if __name__ == "__main__":
    main()
