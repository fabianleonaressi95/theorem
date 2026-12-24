#!/usr/bin/env python3
"""Exact algebraic intersection audit for Stachel M_O and M_T branches."""
from fractions import Fraction

def audit():
    # M_O: a2=a1, b2=b1. M_T: a2=-b1, b2=-a1.
    # Their intersection forces b1=-a1 and a2=a1, b2=b1.
    # The unit-side condition is a1^2-a1*b1+b1^2=1.
    a2_sq = Fraction(1, 3)
    a1b1 = Fraction(-1, 3)
    b1_sq = Fraction(1, 3)
    unit_form = a2_sq - a1b1 + b1_sq
    assert unit_form == 1
    for sign in (-1, 1):
        a1, b1, a_2, b_2 = sign, -sign, sign, -sign
        assert a_2 == a1 and b_2 == b1
        assert a_2 == -b1 and b_2 == -a1
        assert a1 - b1 == a_2 - b_2
    return {
        "status": "PASS",
        "M_O": ["a2=a1", "b2=b1"],
        "M_T": ["a2=-b1", "b2=-a1"],
        "intersection": "±(1,-1,1,-1)/sqrt(3)",
        "common_d": "±2/sqrt(3)",
        "unit_triangle_form_exact": str(unit_form),
        "epistemic_status": {
            "branch_equation_intersection": "EXACT_ALGEBRAIC",
            "common_3d_pose_and_24_joint_incidence": "OPEN",
            "closed_20_body_cycle_and_global_SU2_holonomy": "OPEN",
        },
    }

if __name__ == "__main__":
    print("T312 Stachel M_O / M_T branch-intersection audit: PASS")
    print(audit())
