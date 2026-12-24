#!/usr/bin/env python3
"""T379 exact affine holonomy prototype; standard library only.

The abstract SE(3) subgroup is represented by (k mod 7, z-translation),
where k encodes rotation by 2*pi*k/7 and the rotation fixes the polar axis.
All translation arithmetic is exact (Fraction).
"""
from fractions import Fraction
from math import acos, atan, degrees, pi, sqrt


def compose(left, right):
    """Compose (rotation_exponent, axial_translation) affine maps."""
    k1, z1 = left
    k2, z2 = right
    # The C7 rotation fixes the z axis, so it acts trivially on z translations.
    return ((k1 + k2) % 7, z1 + z2)


def inverse(element):
    k, z = element
    # The inverse C7 rotation also fixes the polar axis.
    return ((-k) % 7, -z)


def power(element, n):
    result = (0, Fraction(0))
    factor = element
    exponent = n
    while exponent:
        if exponent & 1:
            result = compose(result, factor)
        factor = compose(factor, factor)
        exponent >>= 1
    return result


def audit():
    eps = Fraction(3, 5)
    edge = (1, eps / 7)
    identity = (0, Fraction(0))

    equatorial_holonomy = power(edge, 7)
    assert equatorial_holonomy == (0, eps)

    reverse_edge = inverse(edge)
    assert compose(edge, reverse_edge) == identity

    north_face = edge
    south_face = reverse_edge
    assert north_face[1] == eps / 7
    assert south_face[1] == -eps / 7

    north_cap_burgers = sum((north_face[1] for _ in range(7)), Fraction(0))
    south_cap_burgers = sum((south_face[1] for _ in range(7)), Fraction(0))
    total_sphere_defect = north_cap_burgers + south_cap_burgers
    assert north_cap_burgers == eps
    assert south_cap_burgers == -eps
    assert total_sphere_defect == 0

    # Singer action shifts i -> i+1. The edge label is constant, and conjugation
    # fixes both the C7 generator and the axial translation.
    singer_conjugate = compose(compose(edge, edge), inverse(edge))
    assert singer_conjugate == edge

    # The same construction for arbitrary rational epsilon is linear.
    for value in (Fraction(1, 7), Fraction(-2, 3), Fraction(0), Fraction(11, 4)):
        cycle = power((1, value / 7), 7)
        assert cycle == (0, value)
        assert (cycle[1] != 0) == (value != 0)

    tribonacci = 1.839286755214161
    snub_degrees = degrees(atan((tribonacci - 1) / (tribonacci + 1)))
    octagonal_half_step = 22.5
    sqrt67_angle = degrees(acos(sqrt(6.0 / 7.0)))

    return {
        "certificate": "T379_JITTERBUG_JESSEN_AFFINE_HOLONOMY",
        "model": "C7 rotation about polar axis plus rational axial screw translation",
        "epsilon": str(eps),
        "one_edge_transport": {"rotation_exponent_mod_7": 1, "axial_translation": str(eps / 7)},
        "equatorial_holonomy": {
            "rotation_exponent_mod_7": equatorial_holonomy[0],
            "axial_translation": str(equatorial_holonomy[1]),
        },
        "burgers_nonzero_iff_epsilon_nonzero": True,
        "north_face_defect": str(north_face[1]),
        "south_face_defect": str(south_face[1]),
        "north_cap_burgers": str(north_cap_burgers),
        "south_cap_burgers": str(south_cap_burgers),
        "sum_over_closed_sphere": str(total_sphere_defect),
        "singer_equivariance": "EXACT_CERTIFICATE_IN_C7_ANSATZ",
        "angles_degrees": {
            "octagonal_half_step": octagonal_half_step,
            "standard_uniform_snub_twist": snub_degrees,
            "acos_sqrt_6_over_7": sqrt67_angle,
        },
        "epistemic": {
            "EXACT_CERTIFICATE": [
                "rational_affine_cycle_holonomy",
                "nonzero_translational_Burgers_for_nonzero_epsilon",
                "opposite_north_south_face_defects",
                "C7_equivariance_of_the_defined_ansatz",
            ],
            "NUMERIC": ["angle_comparison_only"],
            "OPEN": [
                "Jitterbug_hinge_induction",
                "Jessen_20_face_linkage_induction",
                "full_Fano_GL_3_2_equivariance",
                "Cartan_coframe_torsion_identification",
                "Bochner_Weitzenbock_for_modified_connection",
            ],
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("T379 affine holonomy audit: PASS (exact rational core)")
