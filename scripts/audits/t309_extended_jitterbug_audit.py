#!/usr/bin/env python3
"""T309 numerical regression audit; standard library only.

Floating-point checks of the supplied piecewise coordinate model.
Not a formal proof and not an identification with external geometry.
"""
from math import acos, atan, cos, isclose, pi, sin, sqrt

DEG = pi / 180.0
TOL = 2e-10


def close(x, y, tol=TOL):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x, y, x-y)


def internal(theta_deg):
    s_deg = theta_deg - (60.0 if theta_deg <= 60.0 else 180.0)
    s = s_deg * DEG
    a = (cos(s) + sin(s) / sqrt(3.0)) / sqrt(2.0)
    b = (cos(s) - sin(s) / sqrt(3.0)) / sqrt(2.0)
    radius2 = a*a + b*b
    gap = sqrt(2.0) * (cos(s) - abs(sin(s)) / sqrt(3.0))
    return s_deg, a, b, radius2, gap


def alpha_from_theta(theta_deg):
    rhs = sin((120.0-theta_deg)*DEG) * sqrt(2.0/3.0)
    rhs = max(-1.0, min(1.0, rhs))
    return (acos(rhs) / DEG) - 45.0


def external(theta_deg):
    alpha_deg = alpha_from_theta(theta_deg)
    alpha = alpha_deg * DEG
    a, b = cos(alpha)/sqrt(2.0), sin(alpha)/sqrt(2.0)
    h = (a+b + sqrt((a+b)**2 + 4*a*b))/2.0
    radius2 = h*h + 0.5
    gap = min(sqrt(2*(h-a)**2 + 4*b*b),
              sqrt(2*(h-b)**2 + 4*a*a))
    return alpha_deg, a, b, h, radius2, gap


def phi_b(theta):
    if theta <= 60.0:
        return -theta
    if theta <= 180.0:
        return theta-120.0
    return 240.0-theta


def tribonacci_root():
    lo, hi = 1.8, 1.9
    for _ in range(100):
        mid = (lo+hi)/2
        f = mid**3-mid**2-mid-1
        if f > 0:
            hi = mid
        else:
            lo = mid
    return (lo+hi)/2


def main():
    # Cover both internal arcs, 0..60 and 180..240 degrees.
    for i in range(961):
        theta = i*0.25
        if theta <= 60.0 or theta >= 180.0:
            s, a, b, r2, gap = internal(theta)
            close(2*a*a + 2*b*b - 2*a*b, 1.0)
            close(r2, 1/3 + (2/3)*cos(s*DEG)**2)
            close(gap, 2*min(a,b))

    for theta in [60.0+i*0.25 for i in range(481)]:
        alpha, a, b, h, r2, gap = external(theta)
        close(h*h-(a+b)*h-a*b, 0.0)
        assert h > 0 and 0 <= alpha <= 90
        close(r2, h*h+0.5)

    close(internal(60.0)[3], external(60.0)[4])
    close(external(180.0)[4], internal(180.0)[3])
    close(internal(60.0)[4], sqrt(2.0))
    close(external(60.0)[5], 0.0)
    close(internal(180.0)[4], sqrt(2.0))
    close(external(180.0)[5], 0.0)

    close(phi_b(60.0-1e-8), phi_b(60.0+1e-8), 3e-8)
    close(phi_b(180.0-1e-8), phi_b(180.0+1e-8), 3e-8)

    for theta in [0.0, 7.5, 37.76, 60.0, 180.0, 212.5, 240.0]:
        mirror = 240.0-theta
        if theta <= 60.0 or theta >= 180.0:
            _, a, b, *_ = internal(theta)
            _, am, bm, *_ = internal(mirror)
            close(a, bm)
            close(b, am)
        else:
            al, a, b, h, r2, g = external(theta)
            alm, am, bm, hm, r2m, gm = external(mirror)
            close(alm, 90.0-al)
            close(a, bm)
            close(b, am)
            close(h, hm)
            close(r2, r2m)
            close(g, gm)

    a = b = 0.5
    h = (a+b + sqrt((a+b)**2+4*a*b))/2
    close(h/a, 1+sqrt(2))
    close(h*h+0.5, (5+2*sqrt(2))/4)

    t = tribonacci_root()
    close(t**3, t**2+t+1, 1e-12)
    alpha = atan(1/t)
    close(sin(alpha)/cos(alpha), 1/t)
    close(atan(1/t), pi/4-atan((t-1)/(t+1)))

    phi = (1+sqrt(5))/2
    s_abs = atan(sqrt(3)/(phi**3))
    s = -s_abs
    a = (cos(s)+sin(s)/sqrt(3))/sqrt(2)
    b = (cos(s)-sin(s)/sqrt(3))/sqrt(2)
    close(b/a, phi)

    print("T309 numerical audit: PASS")
    print("Internal rigidity/radius/gap; external quadratic/radius;")
    print("branch radii and branch-dependent gap; phi_B joins; mirror;")
    print("silver, Tribonacci, and golden-ratio landmark identities.")
    print("Classification: NUMERIC regression; exact claims are derived in the note.")


if __name__ == "__main__":
    main()
