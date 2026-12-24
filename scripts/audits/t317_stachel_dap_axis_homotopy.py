#!/usr/bin/env python3
"""Exact axis-level homotopy for the Stachel M_O -> M_T DAP collapse.

The four unoriented tetrahedral face-normal lines are represented by
A=(1,1,1), B=(1,1,-1), C=(1,-1,1), D=(1,-1,-1), all normalized by sqrt(3).

We construct two independent continuous rotations:
  A(t) = Rot_{B/sqrt(3)}(-2*pi*t/3) A/sqrt(3)
  D(t) = Rot_{C/sqrt(3)}(-2*pi*t/3) D/sqrt(3).

The first DAP pair (A(t),B) and second pair (C,D(t)) each preserve their
internal angle. At t=1, A(1)=-C and D(1)=-B, so as unoriented lines
both pairs become the same target pair {B,C}.

This is an exact path in the space of *two DAP axis pairs only*.
It is NOT a realization of all 24 revolute incidences or a full 3D
20-body linkage motion.
"""

from math import acos, degrees

A = (1, 1, 1)
B = (1, 1, -1)
C = (1, -1, 1)
D = (1, -1, -1)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v))


def cross(u, v):
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def add(u, v):
    return tuple(x + y for x, y in zip(u, v))


def scale(k, u):
    return tuple(k * x for x in u)


def endpoint_numerator(first, axis):
    """Numerator N for Rot_{axis/sqrt(3)}(-120deg)(first/sqrt(3))=N/(2sqrt(3))."""
    return add(add(scale(-1, first), axis), scale(-1, cross(axis, first)))


def audit():
    # All four vectors are unit after division by sqrt(3).
    assert all(dot(v, v) == 3 for v in (A, B, C, D))

    # The two initial DAP pairs have the same exact cosine 1/3.
    assert dot(A, B) == 1
    assert dot(C, D) == 1

    # Exact Rodrigues endpoint identities at -120 degrees.
    # R_B(-2pi/3) A = -C and R_C(-2pi/3) D = -B.
    assert endpoint_numerator(A, B) == scale(-2, C)
    assert endpoint_numerator(D, C) == scale(-2, B)

    # The target pairs coincide as unoriented lines:
    # {A(1),B}={-C,B}={C,B} and {C,D(1)}={C,-B}={C,B}.
    target_1 = frozenset(("B", "C"))
    target_2 = frozenset(("C", "B"))
    assert target_1 == target_2

    # Rotations preserve the dot product, hence both DAP pair angles
    # remain arccos(1/3) throughout the continuous paths.
    angle = degrees(acos(1 / 3))
    assert 70.5 < angle < 70.6

    return {
        "status": "PASS",
        "construction": "two independent -120 degree rotations about fixed DAP partner axes",
        "M_O_pairs": [["A", "B"], ["C", "D"]],
        "M_T_pairs_as_unoriented_lines": [["B", "C"], ["B", "C"]],
        "exact_endpoint_1": "Rot_B(-2pi/3) A = -C",
        "exact_endpoint_2": "Rot_C(-2pi/3) D = -B",
        "preserved_pairwise_cosines": ["1/3", "1/3"],
        "preserved_unoriented_axis_angle_degrees": angle,
        "path_continuity": "EXACT_FROM_ROTATION_FORMULA",
        "axis_pair_collapse": "EXACT",
        "all_24_revolute_incidences": "NOT_TESTED",
        "full_20_body_pose_path": "OPEN",
        "global_SU2_holonomy": "OPEN",
        "epistemic_status": "EXACT_AXIS_LEVEL_CONSTRUCTION_ONLY",
    }


if __name__ == "__main__":
    print(audit())
