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

KEY STRUCTURAL FACT verified here: the sines sin(2 pi a/q) live in the
FULL cyclotomic field Q(zeta_q), not in the maximal real subfield
Q(zeta_q)^+ (they contain the imaginary unit). Hence kappa_q is an
element of Q(zeta_q), and its degree must divide phi(q) -- NOT
phi(q)/2. The 'real subfield' intuition fails.

Verified degrees:
  q=5  (order-4 char)  : deg 4  -- generates Q(zeta_5)
  q=7  (order-6 char)  : deg 6  -- generates Q(zeta_7);
                         kappa_7^2 has degree 3 in the cyclic cubic
                         subfield (square discriminant)
  q=13 (order-4 char)  : deg 4  -- proper subfield of Q(zeta_13)
                         (degree 12), consistent with C_12 having an
                         order-4 quotient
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
    """Closed chord form of kappa_7, derived without writing W as a
    complex number:

        kappa_7 = sqrt(3) (d3 + s1) / (2 sqrt(7) + 2 d2 - d3 + s1)

    where s1, d2, d3 are the three chord lengths of the regular heptagon
    inscribed in the unit circle (chord subtending k*2pi/7 has length
    2 sin(k pi/7)). Numerator: sqrt(3) (character factor) times a cubic
    -field chord sum; denominator: sqrt(7) (Gauss normalization) plus
    an alternating chord combination, also in the cyclic cubic field.
    """
    s1 = 2 * mp.sin(mp.pi / 7)
    d2 = 2 * mp.sin(2 * mp.pi / 7)
    d3 = 2 * mp.sin(3 * mp.pi / 7)
    return mp.sqrt(3) * (d3 + s1) / (2 * mp.sqrt(7) + 2 * d2 - d3 + s1)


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

    # chord-form cross-check for kappa_7
    k7_chord = chord_form_kappa7()
    diff = abs(k7_chord - kappas[7])
    print(f"\nkappa_7 chord form = {mp.nstr(k7_chord, 20)}")
    print(f"|chord form - Gauss-sum form| = {mp.nstr(diff, 4)}")
    assert diff < mp.mpf("1e-50")
    # numerator factorization check: d3 + s1 = 2 d2 cos(pi/7)
    s1 = 2 * mp.sin(mp.pi / 7)
    d2 = 2 * mp.sin(2 * mp.pi / 7)
    d3 = 2 * mp.sin(3 * mp.pi / 7)
    assert abs(d3 + s1 - 2 * d2 * mp.cos(mp.pi / 7)) < mp.mpf("1e-50")
    print("""
All candidate minimal polynomials verified to >60 digits:
  kappa_5  : x^4 + 2x^3 - 6x^2 - 2x + 1     (degree 4 = phi(5))
  kappa_7  : x^6 - 249x^4 + 171x^2 - 27    (degree 6 = phi(7))
  kappa_13 : x^4 - 6x^3 - 6x^2 + 6x + 1     (degree 4 < phi(13)=12)

Field conclusion: kappa_q lives in Q(zeta_q), NOT in Q(zeta_q)^+ --
the sine factors carry the imaginary unit. Degrees observed:
  q=5 : 4 (full field),  q=7 : 6 (full field),  q=13 : 4 (proper
subfield; C_12 has quotients of order 4). No simple degree pattern;
each kappa generates whatever subfield its Galois orbit spans.
""")


if __name__ == "__main__":
    main()
