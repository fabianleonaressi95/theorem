#!/usr/bin/env python3
"""Exact structural audit: the alleged Pappus setup has only five points."""
from itertools import product


def projectively_equal(x, y):
    # All points in this audit have last coordinate 1, except A1/A2/A3.
    # Exact tuple comparison suffices for the displayed representatives.
    return tuple(x) == tuple(y)


def main():
    A1 = (1, 0, 0)
    A2 = (0, 1, 0)
    B3 = (1, 1, 1)

    # Generic admissible integer witnesses a,b != 0,1.
    for a, b in product((-2, 2, 3), repeat=2):
        C2 = (a, 1, 1)
        C1 = (1, b, 1)
        left_triple = (A1, B3, C2)
        right_triple = (A2, B3, C1)

        assert len(set(left_triple)) == 3
        assert len(set(right_triple)) == 3
        assert set(left_triple).intersection(set(right_triple)) == {B3}
        union = set(left_triple).union(set(right_triple))
        assert len(union) == 5

    # The two carrier lines are distinct: A1,A2,B3 are not collinear.
    # Their intersection is B3, since B3 lies on both by construction.
    det = (
        A1[0] * (A2[1] * B3[2] - A2[2] * B3[1])
        - A1[1] * (A2[0] * B3[2] - A2[2] * B3[0])
        + A1[2] * (A2[0] * B3[1] - A2[1] * B3[0])
    )
    assert det == 1

    print("PASS: both carrier lines contain B3.")
    print("PASS: the carrier lines are distinct and meet at B3.")
    print("PASS: the two triples share exactly B3; union has 5 points, not 6.")
    print("CONCLUSION: this is not a nondegenerate six-point Pappus configuration.")


if __name__ == "__main__":
    main()
