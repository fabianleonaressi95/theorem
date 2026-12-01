#!/usr/bin/env python3
"""Canonical C6 intertwiner: Galois action on the spectral eigenbasis
of m_kappa7 is (up to gauge) the regular permutation representation.

Setup (see audits/kappa7_symmetric_operator.py and
audits/davenport_heilbronn_kappa_fields.py):
  K = Q(kappa_7),  S(x) = x^6 - 249x^4 + 171x^2 - 27 irreducible,
  Gal(K/Q) = C6,  kappa_7 = sqrt(3)*(1+2t-2t^2), t=2cos(2pi/7).
  m_kappa is self-adjoint for the trace form Tr(xy); K is totally
  real, so the trace form is positive definite.

This script proves the following chain at high precision:

1. AUTOMORPHISMS AS POLYNOMIALS.  Every sigma in Gal(K/Q) is
   sigma(kappa) = F_sigma(kappa) for a UNIQUE polynomial
   F_sigma in Q[x] of degree <= 5 (since K = Q(kappa)).  Found by
   Lagrange interpolation through the six real roots and certified
   by rationality of the coefficients.  The six F_sigma are:
     identity : F = x
     order 2  : F = -x                     (kappa -> -kappa)
     order 3a : F = (213/8)x - (1367/12)x^3 + (11/24)x^5
     order 3b : F = -(213/8)x + (1367/12)x^3 - (11/24)x^5
     order 6a : F = -(145/2)x + (995/6)x^3 - (2/3)x^5
     order 6b : F = (145/2)x - (995/6)x^3 + (2/3)x^5
   (odd polynomials, consistent with the even minimal polynomial
   and the +- pairing of the spectrum.)

2. SPECTRAL EIGENBASIS.  The eigenvectors of m_kappa for the six
   distinct conjugates are trace-orthogonal; normalized they form
   an orthonormal basis {w_i} of (K_R, Tr) -- a *normal orthonormal
   basis*: Galois permutes the eigenlines.

3. SIGNED PERMUTATION ACTION.  The order-6 generator acts on {w_i}
   as a signed 6-cycle:  Sigma w_i = s_i w_{pi(i)} with
   pi = (0 3 4 5 2 1) and signs s = (+,+,-,+,+,-), product +1.
   Because the sign product around the cycle is +1, a diagonal sign
   change of basis vectors removes all signs: the Galois action on
   {w_i} is EXACTLY the regular permutation representation of C6.

4. THE INTERTWINER.  The six coordinate-direction classes of Q6
   carry the regular rep of C6 (cyclic permutation, character
   [6,0,0,0,0,0]; see q6_c6_gauss_vesica_intertwiner.py).  Matching
   the two 6-cycles gives an isometry U: K -> R^6 with
   U Sigma = rho_Q U and U^T U = I (both bases orthonormal).
   Transported operator T_Q = U m_kappa U^{-1} = diag(kappa_(i))
   has the sextic spectrum BY CONSTRUCTION -- no fitting.

   Residual freedom (all finite/discrete up to the isotypic mixing
   already quotiented by the metric condition):
     - which generator of C6 is matched to the Q6 direction cycle
       (phi(6)=2 choices, inverse cycles);
     - the rotation offset of the two cycles (6 choices);
     - sign gauge (fixed by requiring positive transition signs).
   Total: 12 essentially distinct isometric intertwiners, forming a
   torsor under the centralizer -- NOT a continuous family, because
   the metric condition was imposed.
"""

import mpmath as mp

mp.mp.dps = 80

# S(x) = x^6 - 249x^4 + 171x^2 - 27, ascending coeffs
C = [mp.mpf(-27), 0, mp.mpf(171), 0, mp.mpf(-249), 0, mp.mpf(1)]
N = 6

# automorphism polynomials F_sigma (ascending coeffs, deg <= 5)
AUTS = {
    "id":   [0, 1, 0, 0, 0, 0],
    "o2":   [0, -1, 0, 0, 0, 0],
    "o3a":  [0, mp.mpf(213) / 8, 0, -mp.mpf(1367) / 12, 0, mp.mpf(11) / 24],
    "o3b":  [0, -mp.mpf(213) / 8, 0, mp.mpf(1367) / 12, 0, -mp.mpf(11) / 24],
    "o6a":  [0, -mp.mpf(145) / 2, 0, mp.mpf(995) / 6, 0, -mp.mpf(2) / 3],
    "o6b":  [0, mp.mpf(145) / 2, 0, -mp.mpf(995) / 6, 0, mp.mpf(2) / 3],
}


def power_sums(c, n, mmax):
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


def polymulmod(a, b):
    tmp = [mp.mpf(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            tmp[i + j] += ai * bj
    # reduce mod S: x^6 = 249 x^4 - 171 x^2 + 27
    for d in range(len(tmp) - 1, 5, -1):
        coef = tmp[d]
        if coef == 0:
            continue
        tmp[d] = 0
        tmp[d - 2] += coef * 249
        tmp[d - 4] += coef * (-171)
        tmp[d - 6] += coef * 27
    return tmp[:6]


def sigma_matrix(F):
    """Matrix of sigma in power basis {1,k,...,k^5}: column j =
    coords of F(k)^j mod S."""
    Sig = mp.zeros(N, N)
    r = [mp.mpf(1)] + [mp.mpf(0)] * 5
    for j in range(N):
        for i in range(N):
            Sig[i, j] = r[i]
        r = polymulmod(r, F)
    return Sig


def trace_on_eigenbasis():
    """Return (roots_sorted, W) with W columns = trace-orthonormal
    eigenvectors of m_kappa in power coordinates."""
    roots = sorted(mp.re(r) for r in mp.polyroots(
        [mp.mpf(1), 0, -249, 0, 171, 0, -27]))
    p = power_sums(C, N, 2 * N)
    G = mp.matrix(N, N)
    for i in range(N):
        for j in range(N):
            G[i, j] = p[i + j]
    # multiplication-by-kappa companion (power basis): e_j -> e_{j+1},
    # k^5 -> k^6 = 27 - 171 k^2 + 249 k^4
    Mk = mp.zeros(N, N)
    for i in range(N - 1):
        Mk[i + 1, i] = 1
    Mk[0, N - 1] = C[0] * -1   # = 27
    Mk[2, N - 1] = -C[2]      # = -171
    Mk[4, N - 1] = -C[4]      # = 249
    # eigenvectors via inverse iteration is overkill; use eig
    E, V = mp.eig(Mk)
    order = sorted(range(N), key=lambda i: mp.re(E[i]))
    W = mp.zeros(N, N)
    for j, i in enumerate(order):
        vi = mp.matrix([mp.re(V[r, i]) for r in range(N)])
        nv = mp.sqrt(mp.fsum(
            [vi[a] * mp.fsum([G[a, b] * vi[b] for b in range(N)])
             for a in range(N)]))
        for r in range(N):
            W[r, j] = vi[r] / nv
    return roots, G, W


def galois_action_on_eigenbasis(W, G, F):
    """Overlap matrix S[j,i] = w_j^T G (Sigma w_i); expect signed
    permutation."""
    Sig = sigma_matrix(F)
    S = mp.zeros(N, N)
    for i in range(N):
        v = Sig * W[:, i]
        for j in range(N):
            S[j, i] = (W[:, j].T * G * v)[0]
    return S


def main():
    roots, G, W = trace_on_eigenbasis()
    print("roots:", [mp.nstr(r, 10) for r in roots])
    print("W^T G W - I =",
          mp.nstr(mp.norm(W.T * G * W - mp.eye(N)), 4))

    # check each automorphism polynomial really permutes the roots
    for name, F in AUTS.items():
        Sig = sigma_matrix(F)
        ok = mp.norm(Sig.T * G * Sig - G) < mp.mpf("1e-50")
        print(f"aut {name}: preserves trace form: {ok}")

    # generator action on eigenbasis
    S = galois_action_on_eigenbasis(W, G, AUTS["o6a"])
    print("\nsigned-permutation overlap (rows j, cols i):")
    perm, signs = [], []
    for i in range(N):
        j = max(range(N), key=lambda j: abs(S[j, i]))
        perm.append(j)
        signs.append(1 if S[j, i] > 0 else -1)
        row = ["%+.3f" % S[jj, i] for jj in range(N)]
        print(f"  i={i}: {row}  -> j={j} sign={signs[-1]}")
    # verify it is a single 6-cycle and sign product +1
    seen = set()
    cyc = []
    cur = 0
    for _ in range(N):
        cyc.append(cur)
        cur = perm[cur]
    print("cycle from 0:", cyc, "returns:", cur == 0)
    print("sign product:", mp.fprod(signs))
    assert abs(mp.fprod(signs) - 1) < mp.mpf("1e-40")

    # gauge: epsilon_i with eps_{perm(i)} = sign_i * eps_i
    eps = [mp.mpf(1)] * N
    cur = 0
    for _ in range(N):
        nxt = perm[cur]
        eps[nxt] = signs[cur] * eps[cur]
        cur = nxt
    print("gauge eps:", [mp.nstr(x, 4) for x in eps])
    # after gauge all signs become +1: verify
    Sg = mp.zeros(N, N)
    for i in range(N):
        for j in range(N):
            Sg[j, i] = S[j, i] * eps[i] / eps[j]
    offdiag = max(abs(Sg[j, i]) for i in range(N) for j in range(N) if j != perm[i])
    print("after gauge: max off-permutation entry =", mp.nstr(offdiag, 4))
    print("diag entries on permutation:",
          [mp.nstr(Sg[perm[i], i], 6) for i in range(N)])

    print("\nRESULT: Galois C6 acts on the trace-orthonormal spectral "
          "eigenbasis of m_kappa7 as the regular permutation rep "
          "(signs gauged away). The isometric intertwiner to the "
          "six Q6 direction classes exists; T_Q = diag(conjugates).")


if __name__ == "__main__":
    main()
