#!/usr/bin/env python3
"""T314 exact checks for PSU counting and the binary octahedral quaternion group.

Standard-library only. The PSU calculation checks the article's stated counting
formulae; it does not validate the physical packing interpretation.
The quaternion calculation constructs 2O and checks closure and its 24-element
SO(3) quotient.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product, combinations


def psu_counts(x: Fraction):
    """x = r/r_l. eta=4x^2, R=x^3, Phi=eta/R."""
    if x <= 0:
        raise ValueError("radius ratio x must be positive")
    eta = 4 * x * x
    volume = x * x * x
    return {"x": x, "surface_eta": eta, "volume_R": volume,
            "phi": eta / volume}


def check_psu():
    out = psu_counts(Fraction(4))
    assert out == {
        "x": Fraction(4), "surface_eta": Fraction(64),
        "volume_R": Fraction(64), "phi": Fraction(1)
    }
    assert psu_counts(Fraction(2))["phi"] == 2
    assert psu_counts(Fraction(8))["phi"] == Fraction(1, 2)
    return out


# A quaternion coordinate is stored as (a,b), representing (a+b*sqrt(2))/2.
Scalar = tuple[int, int]
Quaternion = tuple[Scalar, Scalar, Scalar, Scalar]
ZERO: Scalar = (0, 0)
ONE: Scalar = (2, 0)
NEG_ONE: Scalar = (-2, 0)


def qscalar_neg(x: Scalar) -> Scalar:
    return (-x[0], -x[1])


def qmul(x: Quaternion, y: Quaternion) -> Quaternion:
    a, b, c, d = x
    e, f, g, h = y

    def raw_mul(u: Scalar, v: Scalar):
        p, q = u
        r, s = v
        return (p*r + 2*q*s, p*s + q*r)  # numerator over 4

    def combine(terms):
        u = sum(sign * raw_mul(left, right)[0] for sign, left, right in terms)
        v = sum(sign * raw_mul(left, right)[1] for sign, left, right in terms)
        if u % 2 or v % 2:
            raise ArithmeticError("Hamilton product left the half-integral lattice")
        return (u // 2, v // 2)

    return (
        combine([(1,a,e),(-1,b,f),(-1,c,g),(-1,d,h)]),
        combine([(1,a,f),(1,b,e),(1,c,h),(-1,d,g)]),
        combine([(1,a,g),(-1,b,h),(1,c,e),(1,d,f)]),
        combine([(1,a,h),(1,b,g),(-1,c,f),(1,d,e)]),
    )


def qconj(x: Quaternion) -> Quaternion:
    return (x[0], qscalar_neg(x[1]), qscalar_neg(x[2]), qscalar_neg(x[3]))


def norm_sq(x: Quaternion) -> Fraction:
    total_a = 0
    total_b = 0
    for a, b in x:
        total_a += a*a + 2*b*b
        total_b += 2*a*b
    if total_b != 0 or total_a % 4:
        raise ArithmeticError("unexpected irrational/nonintegral norm square")
    return Fraction(total_a, 4)


def binary_octahedral_group():
    elements = set()
    # 8 coordinate units: ±1, ±i, ±j, ±k.
    for idx in range(4):
        for sign in (-1, 1):
            coords = [ZERO] * 4
            coords[idx] = (2 * sign, 0)
            elements.add(tuple(coords))
    # 16 Hurwitz units (±1 ± i ± j ± k)/2.
    for signs in product((-1, 1), repeat=4):
        elements.add(tuple((s, 0) for s in signs))
    # 24 units with exactly two nonzero coordinates ±1/sqrt(2).
    for i, j in combinations(range(4), 2):
        for si, sj in product((-1, 1), repeat=2):
            coords = [ZERO] * 4
            coords[i] = (0, si)
            coords[j] = (0, sj)
            elements.add(tuple(coords))
    return elements


def rotate_basis(q: Quaternion, basis_index: int) -> Quaternion:
    basis = [ZERO, ZERO, ZERO, ZERO]
    basis[basis_index] = (2, 0)
    pure = tuple(basis)
    return qmul(qmul(q, pure), qconj(q))


def check_binary_octahedral():
    group = binary_octahedral_group()
    one = (ONE, ZERO, ZERO, ZERO)
    minus_one = (NEG_ONE, ZERO, ZERO, ZERO)
    assert len(group) == 48
    assert all(norm_sq(q) == 1 for q in group)
    assert one in group and minus_one in group
    for q in group:
        for r in group:
            assert qmul(q, r) in group
    rotations = set()
    for q in group:
        images = tuple(rotate_basis(q, i) for i in (1, 2, 3))
        rotations.add(images)
    assert len(rotations) == 24
    assert all(rotate_basis(one, i) == rotate_basis(minus_one, i)
               for i in (1, 2, 3))
    return {"binary_group_order": len(group), "rotation_group_order": len(rotations),
            "central_kernel_order": 2}


def main():
    psu = check_psu()
    binary = check_binary_octahedral()
    print("T314 exact audit: PASS")
    print(f"PSU at r=2l=4r_l: eta={psu['surface_eta']}, R={psu['volume_R']}, Phi={psu['phi']}")
    print(f"Quaternionic lift: |2O|={binary['binary_group_order']}, |O|={binary['rotation_group_order']}, kernel={binary['central_kernel_order']}")
    print("Scope: algebraic checks only; no physical validation or Q6-to-PSU bijection claimed.")


if __name__ == "__main__":
    main()
