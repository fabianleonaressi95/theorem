#!/usr/bin/env python3
"""Exact finite checks for the Vesica/triphase/Spin(3) bridge.

The C6 lift and Lorentz metric checks use exact rational arithmetic.
The central-pair and local spin-gauge checks audit the algebraic identities.
"""
from fractions import Fraction as F


def q3(a=0, b=0):
    """Return a + b*sqrt(3), with rational coefficients."""
    return (F(a), F(b))


def add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def neg(x):
    return (-x[0], -x[1])


def mul(x, y):
    return (x[0] * y[0] + 3 * x[1] * y[1],
            x[0] * y[1] + x[1] * y[0])


ZERO = q3()
ONE = q3(1)
HALF = q3(F(1, 2))
SQRT3_HALF = q3(0, F(1, 2))


def qmul(x, y):
    """Hamilton product for (scalar, i, j, k) in Q(sqrt(3))."""
    a, b, c, d = x
    e, f, g, h = y
    scalar = add(add(mul(a, e), neg(mul(b, f))),
                 add(neg(mul(c, g)), neg(mul(d, h))))
    i = add(add(mul(a, f), mul(b, e)),
            add(mul(c, h), neg(mul(d, g))))
    j = add(add(mul(a, g), neg(mul(b, h))),
            add(mul(c, e), mul(d, f)))
    k = add(add(mul(a, h), mul(b, g)),
            add(neg(mul(c, f)), mul(d, e)))
    return (scalar, i, j, k)


def qpow(x, n):
    out = (ONE, ZERO, ZERO, ZERO)
    for _ in range(n):
        out = qmul(out, x)
    return out


def mm(a, b):
    bt = tuple(zip(*b))
    return tuple(tuple(sum((x * y for x, y in zip(row, col)), F(0))
                       for col in bt) for row in a)


def tr(a):
    return tuple(zip(*a))


def m_add(a, b):
    return tuple(tuple(x + y for x, y in zip(ra, rb))
                 for ra, rb in zip(a, b))


def m_sub(a, b):
    return tuple(tuple(x - y for x, y in zip(ra, rb))
                 for ra, rb in zip(a, b))


def lorentz_boost_x():
    # v=3/5, gamma=5/4, gamma*v=3/4; exact rational boost.
    return (
        (F(5, 4), F(-3, 4), F(0), F(0)),
        (F(-3, 4), F(5, 4), F(0), F(0)),
        (F(0), F(0), F(1), F(0)),
        (F(0), F(0), F(0), F(1)),
    )


def local_dirac_covariance_check():
    """Check D'psi'=S D psi and gamma'D'psi'=S gamma D psi exactly.

    This is the local gauge-cancellation identity for a 2-component
    spinor fibre. It is not a construction of a 4D gamma representation.
    """
    s = ((F(1), F(1)), (F(0), F(1)))
    s_inv = ((F(1), F(-1)), (F(0), F(1)))
    ds = ((F(0), F(1)), (F(0), F(0)))
    omega = ((F(1), F(2)), (F(3), F(4)))
    gamma = ((F(0), F(1)), (F(1), F(0)))
    psi = ((F(2),), (F(5),))
    dpsi = ((F(7),), (F(11),))

    omega_prime = m_sub(mm(mm(s, omega), s_inv), mm(ds, s_inv))
    psi_prime = mm(s, psi)
    dpsi_prime = m_add(mm(ds, psi), mm(s, dpsi))

    d_cov_psi = m_add(dpsi, mm(omega, psi))
    d_cov_psi_prime = m_add(dpsi_prime, mm(omega_prime, psi_prime))
    if d_cov_psi_prime != mm(s, d_cov_psi):
        return False

    gamma_prime = mm(mm(s, gamma), s_inv)
    return mm(gamma_prime, d_cov_psi_prime) == mm(s, mm(gamma, d_cov_psi))


def audit():
    # Unit quaternion lifting a 120-degree rotation.
    q = (HALF, SQRT3_HALF, ZERO, ZERO)
    one = (ONE, ZERO, ZERO, ZERO)
    minus_one = (neg(ONE), ZERO, ZERO, ZERO)
    qbar = (HALF, (F(0), F(-1, 2)), ZERO, ZERO)
    assert qmul(q, qbar) == one
    assert qpow(q, 3) == minus_one
    assert qpow(q, 6) == one

    # Vesica / equilateral chord: (3/2)^2 + (sqrt(3)/2)^2 = 3.
    chord_squared = F(9, 4) + F(3, 4)
    assert chord_squared == 3

    # Central parity: pair each matrix rho(g) with rho(zg)=-rho(g).
    sample = (
        ((F(2), F(1)), (F(0), F(3))),
        ((F(-1), F(4)), (F(5), F(2))),
    )
    for matrix in sample:
        paired = m_add(matrix, tuple(tuple(-x for x in row) for row in matrix))
        assert paired == ((0, 0), (0, 0))

    # Exact Lorentz metric invariance Lambda^T eta Lambda = eta.
    lam = lorentz_boost_x()
    eta = (
        (F(-1), F(0), F(0), F(0)),
        (F(0), F(1), F(0), F(0)),
        (F(0), F(0), F(1), F(0)),
        (F(0), F(0), F(0), F(1)),
    )
    assert mm(mm(tr(lam), eta), lam) == eta

    # Local spin-gauge cancellation in the covariant derivative and Dirac action.
    assert local_dirac_covariance_check()

    print("Triphase/Spin(3) exact audit: PASS")
    print("  q^3 = -1 and q^6 = 1 in Q(sqrt(3))")
    print("  Vesica/triphase chord squared = 3")
    print("  central-odd paired sum = 0")
    print("  Lambda^T eta Lambda = eta (exact rational arithmetic)")
    print("  D'psi' = S D psi and gamma'D'psi' = S gamma D psi (exact)")


if __name__ == "__main__":
    audit()
