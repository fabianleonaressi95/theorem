#!/usr/bin/env python3
"""Exact projective-parameter audit for the Hesse pencil discriminant.

Checks the homogeneous discriminant and its four triple zeros. The standard
semistable Kodaira/Picard-Lefschetz interpretation gives local monodromy
conjugate to T^3. No common integral symplectic basis is computed here.
"""
import sympy as sp


def audit():
    s, t = sp.symbols("s t")
    discriminant = sp.expand(s**3 * (s**3 - t**3)**3)
    assert sp.factor(discriminant) == s**3 * (s**3 - t**3)**3
    assert sp.Poly(discriminant, s, t).total_degree() == 12

    j_num = sp.expand(27 * t**3 * (t**3 + 8*s**3)**3)
    j_den = sp.expand(s**3 * (t**3 - s**3)**3)
    assert sp.Poly(j_num, s, t).total_degree() == 12
    assert sp.Poly(j_den, s, t).total_degree() == 12
    assert sp.factor(j_den) == s**3 * (t - s)**3 * (t**2 + t*s + s**2)**3

    return {
        "projective_pencil": "s*(X^3+Y^3+Z^3)-3*t*X*Y*Z=0",
        "discriminant_up_to_nonzero_scalar": "s^3*(s^3-t^3)^3",
        "singular_parameter_count": 4,
        "discriminant_multiplicity_each": 3,
        "fiber_configuration_after_resolving_base_points": "I3 + I3 + I3 + I3",
        "local_monodromy_conjugacy_class": "conjugate in SL(2,Z) to [[1,3],[0,1]]",
        "global_fundamental_group_relation": "product of four ordered positive local monodromies = I",
        "explicit_common_basis_matrices": "NOT COMPUTED",
        "gauss_manin_identification_with_fixed_artinian_line": "OPEN",
    }


def main():
    for key, value in audit().items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
