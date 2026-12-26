#!/usr/bin/env python3
"""Exact D5 character audit for the 5+1 coordinate action on Q6.

The dihedral group D5 has order 10. Its action on six coordinate labels is
the pentagon action on five labels plus one fixed label. It induces an action
on k-subsets, hence on Walsh weight-k spaces. All multiplicities below are
computed from integer fixed-subset counts and exact algebraic character sums.
"""
from math import comb, cos, pi, isclose


def fixed_by_rotation(k):
    # A rotation fixes only the empty/full 5-cycle, independently of
    # whether the extra fixed coordinate is selected.
    return int(k in (0, 1, 5, 6))


def fixed_by_reflection(k):
    # A pentagon reflection has cycle type 1^1 2^2 on five labels;
    # the extra coordinate is fixed, giving 1^2 2^2 on six labels.
    coeff = [0] * 7
    for fixed_selected in range(3):
        for transpositions_selected in range(3):
            degree = fixed_selected + 2 * transpositions_selected
            coeff[degree] += comb(2, fixed_selected) * comb(2, transpositions_selected)
    return coeff[k]


def multiplicity(k, character_at_rotation, character_at_reflection):
    dim = comb(6, k)
    rot_fixed = fixed_by_rotation(k)
    refl_fixed = fixed_by_reflection(k)
    # D5 conjugacy classes: 1 (size 1), {r,r^-1} (size 2),
    # {r^2,r^-2} (size 2), reflections (size 5).
    # All reflections are conjugate because the polygon has odd order.
    return (dim + 2 * rot_fixed * character_at_rotation
            + 2 * rot_fixed * character_at_reflection
            + 5 * refl_fixed * character_at_reflection) / 10


def main():
    odd_weights = (1, 3, 5)
    # The sign representation is trivial on rotations and -1 on reflections.
    sign_multiplicities = []
    trivial_multiplicities = []
    two_dimensional = {1: [], 2: []}
    for k in odd_weights:
        dim = comb(6, k)
        rot = fixed_by_rotation(k)
        refl = fixed_by_reflection(k)
        sign = (dim + 4 * rot - 5 * refl) / 10
        trivial = (dim + 4 * rot + 5 * refl) / 10
        sign_multiplicities.append(sign)
        trivial_multiplicities.append(trivial)
        for j in (1, 2):
            c1 = 2 * cos(2 * pi * j / 5)
            c2 = 2 * cos(4 * pi * j / 5)
            # Inner product: (2*dim + 4*c1 + 4*c2)/10.
            mult = (2 * dim + 2 * c1 + 2 * c2) / 10
            two_dimensional[j].append(mult)

    assert sign_multiplicities == [0.0, 0.0, 0.0]
    assert trivial_multiplicities == [2.0, 4.0, 2.0]
    for j in (1, 2):
        expected = [1.0, 4.0, 1.0]
        assert all(isclose(a, b, abs_tol=1e-10)
                   for a, b in zip(two_dimensional[j], expected))

    print("PASS: sign representation multiplicities in Q6 odd weights 1,3,5 =", sign_multiplicities)
    print("PASS: trivial multiplicities in Q6 odd weights 1,3,5 =", trivial_multiplicities)
    print("PASS: each 2D irreducible multiplicities in weights 1,3,5 =", two_dimensional[1])
    print("PASS: each 2D irreducible multiplicities in weights 1,3,5 =", two_dimensional[2])
    print("CONCLUSION: no D5-equivariant embedding of 3D icosahedral restrictions")
    print("            into the Q6 odd sector for this coordinate-permutation action.")


if __name__ == "__main__":
    main()
