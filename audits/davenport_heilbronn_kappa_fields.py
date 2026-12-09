#!/usr/bin/env python3
"""Algebraic-degree audit of the Davenport-Heilbronn kappa parameters.

For an odd primitive Dirichlet character chi mod q, the normalized Gauss
sum on the critical line is the phase

    W(chi) = (2/sqrt(q)) * sum_{a=1}^{(q-1)/2} chi(a) sin(2 pi a / q),

|W| = 1, and the phase-matching condition (1 + i k)/(1 - i k) = W gives

    kappa = Im(W) / (1 + Re(W))          (sign flips with chi <-> chi-bar)

This script computes kappa_q for the characters used in the
Davenport-Heilbronn-type constructions and determines the algebraic
degree of each kappa_q by evaluating candidate minimal polynomials
(found with PARI/GP algdep) at 120-digit precision.

FIELD CORRECTION: for odd q, sin(2 pi a/q) is real but generally lies in
Q(zeta_{4q})^+, not Q(zeta_q); the expression (zeta_q^a-zeta_q^-a)/(2i)
requires adjoining i. Including the character values and sqrt(q), a safe
ambient field for these cases is Q(zeta_lcm(4q, order))^+. Thus kappa_q
is real and its degree divides the degree of that real ambient field.
Do not infer that it lies in Q(zeta_q) from the appearance of zeta_q.

Verified degrees and fields (PARI/GP nfdisc + nfsubfields):
  q=5  (order-4 char)  : deg 4, field disc 2000
  q=7  (order-6 char)  : deg 6, field disc 2^6*3^3*7^4;
                         Q(kappa_7) = Q(zeta_7)^+(sqrt(3)) -- cyclic
                         sextic with subfields Q, Q(sqrt(3)),
                         Q(zeta_7)^+ (=Q(kappa_7^2), disc 49), itself.
                         kappa_7^2 satisfies z^3-249z^2+171z-27.
                         NOTE: kappa_7 is real, so it does NOT lie in
                         Q(zeta_7) (a CM field); the earlier claim that
                         it "generates Q(zeta_7)" was wrong.
  q=13 (order-4 char)  : deg 4, field disc 2^10*13^3 (35152)

Field subtleties verified:
  - kappa_q is REAL: a safe ambient field is the real cyclotomic field
    Q(zeta_lcm(4q, order))^+ (see FIELD CORRECTION above). In
    particular kappa_q does NOT generate the CM field Q(zeta_q).
  - sqrt(7) is NOT in Q(zeta_7)^+ (that field is cubic, disc 49, and
    has no quadratic subfields; the unique quadratic subfield of
    Q(zeta_7) is Q(sqrt(-7))). The chord formula for kappa_7 contains
    sqrt(7) explicitly, but the VALUE kappa_7 does not need it: the
    sextic field's only quadratic subfield is Q(sqrt(3)).
  - The heptagon chords s1,d2,d3 themselves satisfy
    x^6-7x^4+14x^2-7 (degree 6, NOT cubic): their field contains
    Q(sqrt(7)) and the cyclic cubic Q(zeta_7)^+ (nfdisc 49) but not
    sqrt(3). So the chord formula's natural field is larger than
    Q(kappa_7); kappa_7 lands in the smaller compositum.
  - Sign of kappa is convention-dependent (chi <-> chi-bar); the
    absolute value, the even minimal polynomial and the generated
    field are identical.
  - IDENTIFICATION WITH THE DAVENPORT-HEILBRONN CONSTANT (exact):
    kappa_5 is literally the constant kappa in
        f(s) = (1-i kappa)/2 L(s,chi) + (1+i kappa)/2 L(s,chibar)
    for the odd quartic character chi mod 5.  Its closed form is
        kappa_DH = (sqrt(10-2 sqrt(5)) - 2)/(sqrt(5) - 1)
                 = 0.284079043840412296028291832393...
    and sympy.minpoly gives EXACTLY x^4+2x^3-6x^2-2x+1 -- the same
    quartic as kappa_5.  The DH function is the q=5 member of this
    kappa-family, NOT kappa_7: the two live in different cyclic
    fields (quartic vs sextic).
  - CONSTRUCTIVE field identity (PARI algdep/polredabs):
    kappa_7/sqrt(3) has minimal polynomial x^3+9x^2-x-1 over Q,
    polynomial discriminant 3136 = 2^6*7^2, polredabs
    x^3-x^2-2x+1 -- i.e. the SAME cyclic cubic field as
    2*cos(2*pi/7), namely Q(zeta_7)^+. Hence
        kappa_7 = sqrt(3) * gamma,   gamma in Q(zeta_7)^+
    and Q(kappa_7) = Q(zeta_7)^+(sqrt(3)) exactly (degree 6):
    the sextic minimal polynomial x^6-249x^4+171x^2-27 is the
    minimal polynomial of sqrt(3)*gamma. Since a cubic field has
    no quadratic subfields, sqrt(3) is independent and the degree
    is exactly 6, not merely <=6.
  - EXACT elimination (PARI polresultant):
    resultant_gamma(x^3+9x^2-x-1, y-3*gamma^2) =
    y^3-249y^2+171y-27 identically -- the cubic for kappa_7^2 is
    derived, not fitted. The sextic is its even extension.
  - EXPLICIT CLOSED FORM (sympy remainder = 0 mod minpoly of t):
  - EXPLICIT CLOSED FORM (integer-only polynomial reduction modulo the minpoly of t):
    with t = 2*cos(2*pi/7) (root of x^3+x^2-2x-1),
        gamma = 1 + 2t - 2t^2 = 1 + 4cos(2pi/7) - 8cos^2(2pi/7)
    satisfies gamma^3+9gamma^2-gamma-1 = 0 exactly, hence
        kappa_7 = sqrt(3) * (1 + 2t - 2t^2).
    The three roots of the gamma cubic in this basis are
    1+2t-2t^2 (~0.3840), -9+2t+4t^2 (~-0.2862), -1-4t-2t^2
    (~-9.0978); all six conjugates of kappa_7 are REAL (the field
    is totally real), so the sextic is NOT excluded as a
    symmetric-matrix spectrum.
"""

import mpmath as mp

mp.mp.dps = 120


def primitive_root(q):
    for g in range(2, q):
        x, n = 1, 0
        while True:
            x = x * g % q
            n += 1
            if x == 1:
                break
        if n == q - 1:
            return g
    raise ValueError(q)


def kappa_for(q, order):
    """kappa for the odd primitive character chi(g^j) = exp(2 pi i j/order),
    g a primitive root mod q."""
    g = primitive_root(q)
    pows, x = {}, 1
    for k in range(q - 1):
        pows[x] = k
        x = x * g % q
    chi = {a: mp.e ** (2j * mp.pi * pows[a] / order) for a in pows}
    assert abs(chi[q - 1] + 1) < mp.mpf("1e-100"), \
        f"character mod {q} is not odd"
    W = mp.mpc(0)
    for a in range(1, (q - 1) // 2 + 1):
        W += chi[a] * mp.sin(2 * mp.pi * a / q)
    W *= 2 / mp.sqrt(q)
    assert abs(abs(W) - 1) < mp.mpf("1e-100"), f"|W| != 1 for q={q}"
    return W, mp.im(W) / (1 + mp.re(W))


def eval_desc(coeffs, x):
    """coeffs: descending powers, e.g. [1,2,-6,-2,1] = x^4+2x^3-6x^2-2x+1."""
    r = mp.mpf(0)
    for c in coeffs:
        r = r * x + c
    return r


# (q, char order, minimal polynomial coeffs descending, degree)
CASES = [
    (5, 4,  [1, 2, -6, -2, 1], 4),     # x^4+2x^3-6x^2-2x+1
    (7, 6,  [1, 0, -249, 0, 171, 0, -27], 6),  # x^6-249x^4+171x^2-27
    (13, 4, [1, -6, -6, 6, 1], 4),     # x^4-6x^3-6x^2+6x+1
]


def chord_form_kappa7():
    """Direct positive-convention chord formula, with W eliminated."""
    s1 = 2 * mp.sin(mp.pi / 7)
    d2 = 2 * mp.sin(2 * mp.pi / 7)
    d3 = 2 * mp.sin(3 * mp.pi / 7)
    vesica_height = mp.sqrt(3)
    numerator = vesica_height * (d3 + s1)
    denominator = 2 * mp.sqrt(7) + 2 * d2 - d3 + s1
    return numerator / denominator


def direct_chord_audit(kappa_gauss):
    """Check the chord derivation without constructing the complex phase.

    A = d2 - d3/2 + s1/2 and B = sqrt(3)(d3+s1)/2.
    Thus kappa = B/(sqrt(7)+A), which is the boxed chord ratio.
    """
    s1 = 2 * mp.sin(mp.pi / 7)
    d2 = 2 * mp.sin(2 * mp.pi / 7)
    d3 = 2 * mp.sin(3 * mp.pi / 7)
    sqrt3, sqrt7 = mp.sqrt(3), mp.sqrt(7)
    A = d2 - d3 / 2 + s1 / 2
    B = sqrt3 * (d3 + s1) / 2
    kappa_from_A_B = B / (sqrt7 + A)
    kappa_from_chords = sqrt3 * (d3 + s1) / (
        2 * sqrt7 + 2 * d2 - d3 + s1
    )
    chord_factor_residual = abs(
        d3 + s1 - 2 * d2 * mp.cos(mp.pi / 7)
    )
    direct_residual = abs(kappa_from_A_B - kappa_from_chords)
    gauss_residual = abs(kappa_gauss - kappa_from_chords)
    assert chord_factor_residual < mp.mpf("1e-90")
    assert direct_residual < mp.mpf("1e-90")
    assert gauss_residual < mp.mpf("1e-90")
    # sqrt(3) is the exact unit-vesica height; this checks its radical value.
    assert abs(sqrt3**2 - 3) < mp.mpf("1e-100")
    return kappa_from_chords, chord_factor_residual, direct_residual, gauss_residual


def reduce_mod_t_minpoly(poly):
    """Reduce Z[t] modulo t^3+t^2-2t-1, returning c0+c1*t+c2*t^2."""
    p = list(poly) + [0] * max(0, 3 - len(poly))
    for k in range(len(p) - 1, 2, -1):
        coeff = p[k]
        if coeff:
            # t^k = -t^(k-1) + 2*t^(k-2) + t^(k-3)
            p[k - 1] -= coeff
            p[k - 2] += 2 * coeff
            p[k - 3] += coeff
    return p[:3]


def exact_mul_t_basis(a, b):
    """Exact multiplication in Z[t]/(t^3+t^2-2t-1)."""
    product = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            product[i + j] += ai * bj
    return reduce_mod_t_minpoly(product)


def exact_q7_basis_audit():
    """Integer-only proof of gamma and kappa^2 polynomial identities."""
    # t = 2*cos(2*pi/7), with t^3+t^2-2*t-1 = 0.
    # gamma = 1+2*t-2*t^2.
    gamma = [1, 2, -2]
    gamma2 = exact_mul_t_basis(gamma, gamma)
    gamma3 = exact_mul_t_basis(gamma2, gamma)
    gamma_residual = [
        gamma3[i] + 9 * gamma2[i] - gamma[i] - (1 if i == 0 else 0)
        for i in range(3)
    ]
    assert gamma2 == [-11, -16, 20]
    assert gamma3 == [101, 146, -182]
    assert gamma_residual == [0, 0, 0]

    # kappa^2 = 3*gamma^2; its cubic is the resultant/elimination polynomial.
    y = [3 * a for a in gamma2]
    y2 = exact_mul_t_basis(y, y)
    y3 = exact_mul_t_basis(y2, y)
    y_residual = [
        y3[i] - 249 * y2[i] + 171 * y[i] - (27 if i == 0 else 0)
        for i in range(3)
    ]
    assert y == [-33, -48, 60]
    assert y_residual == [0, 0, 0]
    return gamma2, gamma3, gamma_residual, y, y_residual


def main():
    print(f"{'q':>3} {'ord':>4} {'kappa':>24} {'|minpoly(kappa)|':>18}")
    kappas = {}
    for q, order, coeffs, deg in CASES:
        W, kappa = kappa_for(q, order)
        kappas[q] = kappa
        resid = abs(eval_desc(coeffs, kappa))
        print(f"{q:>3} {order:>4} {mp.nstr(kappa, 20):>24} "
              f"{mp.nstr(resid, 4):>18}")
        assert resid < mp.mpf("1e-60"), \
            f"kappa_{q} does not satisfy the claimed minimal polynomial"
        assert len(coeffs) - 1 == deg

    # Davenport-Heilbronn identification: kappa_5 equals the closed
    # form (sqrt(10-2 sqrt5)-2)/(sqrt5-1) to full working precision.
    k5 = kappas[5]
    k5_dh = (mp.sqrt(10 - 2 * mp.sqrt(5)) - 2) / (mp.sqrt(5) - 1)
    dh_resid = abs(k5 - k5_dh)
    print(f"\nkappa_5 = {mp.nstr(k5, 30)}")
    print(f"kappa_DH closed form = {mp.nstr(k5_dh, 30)}")
    print(f"|kappa_5 - kappa_DH| = {mp.nstr(dh_resid, 4)}")
    assert dh_resid < mp.mpf("1e-100")

    # Direct chord-only derivation and independent cross-check for q=7.
    (k7_chord, chord_factor_resid, direct_resid,
     gauss_resid) = direct_chord_audit(kappas[7])
    print(f"\nkappa_7 direct chord/vesica form = {mp.nstr(k7_chord, 30)}")
    print(f"heptagon chord-factor residual = {mp.nstr(chord_factor_resid, 5)}")
    print(f"A,B-to-chord algebra residual = {mp.nstr(direct_resid, 5)}")
    print(f"Gauss-to-chord residual = {mp.nstr(gauss_resid, 5)}")

    # constructive field identity: kappa_7/sqrt(3) lies in Q(zeta_7)^+
    # (same cubic field as 2cos(2pi/7); PARI polredabs
    # x^3 - x^2 - 2x + 1). Its minimal polynomial is
    # x^3 + 9x^2 - x - 1 (poly disc 3136 = 2^6*7^2).
    gamma = kappas[7] / mp.sqrt(3)
    gamma_cubic = [mp.mpf(1), mp.mpf(9), mp.mpf(-1), mp.mpf(-1)]
    g_resid = abs(eval_desc(gamma_cubic, gamma))
    print(f"\nkappa_7/sqrt(3) = {mp.nstr(gamma, 20)}")
    print(f"|cubic residual| = {mp.nstr(g_resid, 4)}")
    assert g_resid < mp.mpf("1e-60")

    # Integer-only exact arithmetic in Z[t]/(t^3+t^2-2t-1):
    # no floating-point residual is used for these polynomial identities.
    (gamma2_basis, gamma3_basis, gamma_exact_residual,
     y_basis, y_exact_residual) = exact_q7_basis_audit()
    print(f"exact gamma^2 basis coefficients = {gamma2_basis}")
    print(f"exact gamma^3 basis coefficients = {gamma3_basis}")
    print(f"exact gamma-cubic remainder = {gamma_exact_residual}")
    print(f"exact kappa^2 basis coefficients = {y_basis}")
    print(f"exact kappa^2-cubic remainder = {y_exact_residual}")
    print("""
All candidate minimal polynomials verified to >60 digits:
  kappa_5  : x^4 + 2x^3 - 6x^2 - 2x + 1     (degree 4 = phi(5))
  kappa_7  : x^6 - 249x^4 + 171x^2 - 27    (degree 6 = phi(7))
  kappa_13 : x^4 - 6x^3 - 6x^2 + 6x + 1     (degree 4 < phi(13)=12)

Field conclusion: use real cyclotomic ambient fields Q(zeta_20)^+,
Q(zeta_84)^+, and Q(zeta_52)^+ for q=5,7,13 respectively.
The sine factors are real and require the conductor 4q; the character
values are included by taking the lcm with the character order.
Observed degrees are 4, 6, 4, respectively; these are degrees of the
fields generated by the selected parameters, not automatic full-field
equalities. For q=7 specifically the generated field is exactly
Q(kappa_7) = Q(zeta_7)^+(sqrt(3)): kappa_7/sqrt(3) has minimal
polynomial x^3+9x^2-x-1 (same field as 2cos(2pi/7)), and sqrt(3) is
its unique quadratic subfield.
""")


if __name__ == "__main__":
    main()
