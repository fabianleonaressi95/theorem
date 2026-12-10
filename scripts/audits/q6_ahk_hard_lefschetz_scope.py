#!/usr/bin/env python3
"""Regression gate for the fixed ample class in the permutohedral AHK ring.

This checks the exact degree-five functional and the chosen support-function
coefficients. It deliberately does not pretend to certify lower Lefschetz
matrices or transfer Hard Lefschetz to the distinct ambient S6 Artinian ring.
"""
from fractions import Fraction
from scripts.q6_ahk_degree5_chow_vector import orbit_records, top_self_intersection

N = 6


def audit():
    records = orbit_records()
    assert len(records) == 126
    assert sum(int(row["orbit_size"]) for row in records) == 19_502
    assert top_self_intersection(records) == 155_520
    coefficients = {
        rank: Fraction(rank * (N - rank), 2)
        for rank in range(1, N)
    }
    assert coefficients == {
        1: Fraction(5, 2),
        2: Fraction(4, 1),
        3: Fraction(9, 2),
        4: Fraction(4, 1),
        5: Fraction(5, 2),
    }
    return {
        "status": "EXACT_CERTIFICATE",
        "ring": "Boolean matroid B6 / braid fan permutohedral Chow ring",
        "top_degree": 5,
        "ample_class": "D_Pi6 = sum_S |S|(6-|S|)/2 x_S",
        "orbit_coordinates": len(records),
        "degree_five_monomials": 19_502,
        "top_self_intersection": 155_520,
        "lower_lefschetz_matrices": "NOT_COMPUTED",
        "ambient_simplicial_S6_transfer": "OPEN",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
    print("Q6 AHK FIXED AMPLE CLASS AUDIT: PASS")
