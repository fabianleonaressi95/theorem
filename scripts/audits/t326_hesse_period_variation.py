#!/usr/bin/env python3
"""Exact rational audit of the Hesse elliptic pencil used in T326.

The audit checks the singular parameter locus, two exact j-values, and
constancy of the genus-one Hodge-line ranks. It does not compute periods,
Gauss-Manin monodromy, or a flat comparison with the Artinian line.
"""
from fractions import Fraction


def hesse_j(lam):
    """Classical j-invariant for X^3+Y^3+Z^3-3*lam*XYZ=0."""
    q = lam ** 3
    if q == 1:
        raise ValueError("singular Hesse parameter")
    return Fraction(27) * q * (q + 8) ** 3 / (q - 1) ** 3


def singular_parameters(lam):
    """Exact criterion from the three projective gradient equations."""
    return lam ** 3 == 1


def audit():
    fermat = Fraction(0)
    second = Fraction(1, 2)
    assert not singular_parameters(fermat)
    assert not singular_parameters(second)
    assert singular_parameters(Fraction(1))
    j0 = hesse_j(fermat)
    jhalf = hesse_j(second)
    assert j0 == 0
    assert jhalf == Fraction(-7414875, 2744)
    assert j0 != jhalf

    # Every smooth plane cubic has genus one, hence both weight-one
    # Hodge lines have rank one throughout the smooth parameter locus.
    return {
        "family": "X^3+Y^3+Z^3-3*lambda*X*Y*Z=0",
        "smoothness_criterion": "lambda^3 != 1",
        "fermat_parameter": "0",
        "second_parameter": "1/2",
        "j_at_0": str(j0),
        "j_at_1_over_2": str(jhalf),
        "j_nonconstant_witness": j0 != jhalf,
        "hodge_line_dimensions_on_smooth_locus": [1, 1],
        "residue_form_affine": "dx/(3*(y^2-lambda*x))",
        "comparison_status": "fiberwise rank-one only; Gauss-Manin/monodromy compatibility OPEN",
    }


def main():
    result = audit()
    print("T326 HESSE PENCIL — EXACT RATIONAL AUDIT")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
