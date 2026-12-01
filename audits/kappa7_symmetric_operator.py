#!/usr/bin/env python3
"""Spectral realization of kappa_7 and the circulant obstruction.

Context: audits/davenport_heilbronn_kappa_fields.py proves
    Q(kappa_7) = Q(zeta_7)^+(sqrt(3)),  [Q(kappa_7):Q] = 6,
    minimal polynomial S(x) = x^6 - 249x^4 + 171x^2 - 27,
    Galois group C(6), and kappa_7 = sqrt(3)*(1+2t-2t^2) with
t = 2cos(2pi/7).  This script asks which linear operator can have the
six conjugates of kappa_7 as its spectrum, and proves a sharp
obstruction for symmetry-based candidates.

Results verified here:

1. OBSTRUCTION (circulant family).  On the centered simplex V0 of the
   heptagon (or any space carrying the regular rep of C_n), a real
   operator diagonal in the group eigenbasis has eigenvalues
   lambda_k = lambda_{n-k} (reality), hence multiplicities.  The
   chord-weighted family G7(w1,w2,w3) = w1 S1 + w2 S2 + w3 S3 has
   characteristic polynomial prod_{k=1..3} (x - lambda_k)^2 -- a
   perfect square -- and can NEVER equal S(x), whose six roots are
   distinct.  The same argument with n=6 gives spectrum multiplicity
   pattern {1,1,2,2} for C6-equivariant diagonal operators, so no
   C6-symmetric family works either.

2. CANONICAL REALIZATION.  Multiplication by kappa_7 on the field
   K = Q(kappa_7) is a Q-linear operator whose characteristic
   polynomial is exactly S(x).  It is self-adjoint for the trace form
   Tr(xy), so in a trace-orthonormal basis it is a real symmetric
   6x6 matrix with the six conjugates as eigenvalues.  The trace
   form Gram matrix has INTEGER entries (kappa_7 is an algebraic
   integer; power sums are computed by Newton's identities, exact).

3. GALOIS ACTION.  sigma(m_kappa) = m_{sigma(kappa)}: the Galois
   group C6 permutes the six multiplication operators; m_kappa itself
   is NOT C6-invariant (that would force eigenvalue multiplicities).
   Any transport to another C6-module (e.g. the six coordinate
   direction classes of Q6, also the regular rep -- see
   q6_c6_gauss_vesica_intertwiner.py) is defined only up to the
   intertwiner choice, which is the precise open problem.
"""

import mpmath as mp

mp.mp.dps = 80

# S(x) = x^6 - 249 x^4 + 171 x^2 - 27, ascending coeffs c0..c6
C = [mp.mpf(-27), 0, mp.mpf(171), 0, mp.mpf(-249), 0, mp.mpf(1)]
N = 6


def power_sums(c, n, mmax):
    """p_m = sum of m-th powers of the roots of monic poly (ascending)."""
    e = [mp.mpf(0)] * (n + 1)
    e[0] = mp.mpf(1)
    for k in range(1, n + 1):
        e[k] = (-1) ** k * c[n - k] / c[n]
    p = [mp.mpf(0)] * (mmax + 1)
    p[0] = mp.mpf(n)
    for k in range(1, mmax + 1):
        if k <= n:
            s = mp.mpf(0)
            for i in range(1, k):
                s += (-1) ** (i - 1) * e[i] * p[k - i]
            p[k] = s + (-1) ** (k - 1) * k * e[k]
        else:
            s = mp.mpf(0)
            for i in range(1, n + 1):
                s += (-1) ** (i - 1) * e[i] * p[k - i]
            p[k] = s
    return p


def conjugates_kappa7():
    """The six real roots: +-sqrt(3)*gamma_i, gamma_i roots of
    x^3+9x^2-x-1."""
    gam = [r.real for r in mp.polyroots([1, 9, -1, -1])]
    return sorted([mp.sqrt(3) * g for g in gam]
                  + [-mp.sqrt(3) * g for g in gam])


def chord_circulant_spectrum():
    """Eigenvalues of the symmetric chord-weighted C7 on V0."""
    s1 = 2 * mp.sin(mp.pi / 7)
    d2 = 2 * mp.sin(2 * mp.pi / 7)
    d3 = 2 * mp.sin(3 * mp.pi / 7)
    lam = []
    for k in (1, 2, 3):
        lam.append(2 * (s1 * mp.cos(2 * mp.pi * k / 7)
                        + d2 * mp.cos(4 * mp.pi * k / 7)
                        + d3 * mp.cos(6 * mp.pi * k / 7)))
    return lam  # each with multiplicity 2 on V0


def symmetric_multiplication_operator():
    """m_kappa7 in a trace-orthonormal basis: real symmetric 6x6."""
    p = power_sums(C, N, 2 * N)
    G = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            G[i, j] = p[i + j]
    E, V = mp.eigsy(G)
    assert min(E) > 0, "trace form must be positive definite"
    D = mp.diag(mp.matrix([1 / mp.sqrt(x) for x in E]))
    B = V * D * V.T
    Mcomp = mp.zeros(N, N)  # companion of S in power basis
    for i in range(N - 1):
        Mcomp[i + 1, i] = 1
    for i in range(N):
        Mcomp[i, N - 1] = -C[i]
    M = B * G * Mcomp * B
    M = (M + M.T) / 2
    return sorted(mp.eigsy(M)[0])


def main():
    conj = conjugates_kappa7()
    print("kappa_7 conjugates:",
          [mp.nstr(x, 12) for x in conj])

    # 1) obstruction: chord circulant spectrum is a doubled triple
    lam = chord_circulant_spectrum()
    print("\nchord-circulant distinct eigenvalues (each x2):",
          [mp.nstr(x, 10) for x in lam])
    assert len(set(mp.nstr(x, 30) for x in lam)) == 3
    # S(x) has six DISTINCT real roots -> not a perfect square
    assert len(set(mp.nstr(x, 30) for x in conj)) == 6
    print("=> no (w1,w2,w3) gives chi_T7 = S(x): spectrum would be a "
          "perfect square, S has simple roots")

    # 2) canonical symmetric realization
    ev = symmetric_multiplication_operator()
    err = max(abs(a - b) for a, b in zip(ev, conj))
    print("\nsymmetric m_kappa7 eigenvalues:",
          [mp.nstr(x, 12) for x in ev])
    print("max |eigenvalue - conjugate| =", mp.nstr(err, 4))
    assert err < mp.mpf("1e-40")

    # 3) power sums sanity: Tr(kappa^m) integers, odd powers vanish
    p = power_sums(C, N, 6)
    print("\nTr(kappa^m), m=0..6:",
          [mp.nstr(p[m], 8) for m in range(7)])
    assert all(abs(p[m] - mp.nint(p[m])) < mp.mpf("1e-60")
               for m in range(7))

    print("\nRESULT: sextic spectrum is realized by field multiplication "
          "(real symmetric in trace-orthonormal basis); excluded for "
          "all C_n-equivariant diagonal families by eigenvalue "
          "multiplicity. Transport to Q6 direction space remains OPEN "
          "(intertwiner choice).")


if __name__ == "__main__":
    main()
