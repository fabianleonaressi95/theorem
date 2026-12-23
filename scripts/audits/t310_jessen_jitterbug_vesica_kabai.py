#!/usr/bin/env python3
"""T310 regression checks for the exact Jessen/Jitterbug similarity
and the Vesica/Kabai similarity-invariant obstruction.

Standard library only. Floating-point checks supplement the exact derivations
in research/t310_jessen_jitterbug/01_exact_map_and_obstruction.md.
"""
from math import isclose, sqrt

TOL = 1e-12


def close(x, y):
    assert isclose(x, y, rel_tol=TOL, abs_tol=TOL), (x, y, x-y)


def main():
    # Extended Jitterbug internal branch at theta=210 degrees (s=30 degrees).
    # Exact radicals simplify to a=2/sqrt(6), b=1/sqrt(6).
    a = 2.0/sqrt(6.0)
    b = 1.0/sqrt(6.0)
    close(a/b, 2.0)
    close(a*a+b*b, 5.0/6.0)

    # Uniform scaling by sqrt(6) recovers Jessen coordinates (2,1,0).
    scale = sqrt(6.0)
    close(scale*a, 2.0)
    close(scale*b, 1.0)
    close(scale*sqrt(5.0/6.0), sqrt(5.0))

    # Jessen equal-sphere intersection: radius sqrt(5), center separation sqrt(5).
    Rj2 = 5.0
    center_distance2 = 5.0
    plane_distance2 = center_distance2/4.0
    vesica_circle_r2 = Rj2-plane_distance2
    close(plane_distance2, 5.0/4.0)
    close(vesica_circle_r2, 15.0/4.0)
    close(sqrt(vesica_circle_r2)/sqrt(Rj2), sqrt(3.0)/2.0)

    # Scale the Vesica geometry into the Jitterbug coordinate normalization.
    close(Rj2/6.0, 5.0/6.0)
    close(vesica_circle_r2/6.0, 5.0/8.0)
    plane_distance_scaled = (5.0/12.0)/sqrt(5.0/6.0)
    close(plane_distance_scaled, sqrt(5.0/24.0))
    close(plane_distance_scaled/sqrt(5.0/6.0), 0.5)

    # T308/Kabai: sphere radius sqrt(3), plane offset 1/sqrt(3).
    Rk2 = 3.0
    plane_offset2 = 1.0/3.0
    kabai_circle_r2 = Rk2-plane_offset2
    close(kabai_circle_r2, 8.0/3.0)
    vesica_ratio2 = 3.0/4.0
    kabai_ratio2 = kabai_circle_r2/Rk2
    close(kabai_ratio2, 8.0/9.0)
    assert not isclose(vesica_ratio2, kabai_ratio2, rel_tol=0.0, abs_tol=1e-15)

    print("T310 audit: PASS")
    print("Exact Jessen/EJ vertex similarity: scale sqrt(6).")
    print("Vesica normalized circle radius squared: 3/4.")
    print("Kabai normalized circle radius squared: 8/9.")
    print("Similarity obstruction: 3/4 != 8/9.")


if __name__ == "__main__":
    main()
