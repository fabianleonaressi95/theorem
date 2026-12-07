"""Modular certificate for the T177 antipode grading (pencil form).

The Hodge spectrum is that of the GENERALIZED pencil
    A1 v = lambda M1 v      (A1 = M1 d0 M0^{-1} d0^T M1 + d1^T M2 d1),
not of A1 alone. Exact over Q (certify_q6_signed_rep_exact.py):
  [Gamma,A1]=0, [Gamma,M1]=0 (M1 invariance checked exactly: the
  antipode permutes identical strata), Gamma^2=I, R_g^T A1 R_g=A1.

This script certifies MODULO primes p (~2^20, float64-exact matmul):
  (a) tr((M1^{-1}A1)^k) = sum_i m_i lambda_i^k, k=0..10 -> the
      observed multiplicities;
  (b) m(t)=prod(t-lambda_i) satisfies m(M1^{-1}A1)=0;
  (c) for each lambda_i: every F_p vector in ker(A1-lambda_i M1)
      is killed by (Gamma - s_i I), s_i = observed +/-1 sign.
"""
from __future__ import annotations

import pickle
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# signs are for J1 = -P_e (canonical); they are the negative of the
# G = P_e D_antipode convention used in the first pass.
SPECTRUM = [
    (Fraction(12, 7),    6, -1),
    (Fraction(24, 13),  15, +1),
    (Fraction(36, 11),  40, -1),
    (Fraction(312, 79), 15, +1),
    (Fraction(16, 3),   45, +1),
    (Fraction(132, 19), 20, -1),
    (Fraction(60, 7),   24, -1),
    (Fraction(144, 13), 15, +1),
    (Fraction(72, 5),    5, +1),
    (Fraction(84, 5),    6, -1),
    (Fraction(24, 1),    1, +1),
]
PRIMES = [1048507, 1048517, 1048549]
NE = 192


def frac_mod(fr, p, inv):
    d = fr.denominator
    if d not in inv:
        inv[d] = pow(d % p, p - 2, p)
    return (fr.numerator % p) * inv[d] % p


def to_mod_p_float(A_frac, p):
    inv = {}
    M = np.empty((NE, NE), dtype=np.float64)
    for i, row in enumerate(A_frac):
        for j, x in enumerate(row):
            M[i, j] = frac_mod(x, p, inv)
    return M


def inv_mod_p(Mi, p):
    """Inverse of integer matrix Mi (entries already mod p) via
    Gauss-Jordan on [Mi|I] with int64 arithmetic (p < 2^21)."""
    n = Mi.shape[0]
    aug = np.concatenate([Mi.astype(np.int64),
                          np.eye(n, dtype=np.int64)], axis=1)
    for c in range(n):
        piv = -1
        for r in range(c, n):
            if aug[r, c] % p:
                piv = r
                break
        assert piv >= 0, f"singular mod {p} at col {c}"
        aug[[c, piv]] = aug[[piv, c]]
        iv = pow(int(aug[c, c]) % p, p - 2, p)
        aug[c] = (aug[c] * iv) % p
        f = aug[:, c] % p
        f[c] = 0
        aug = (aug - np.outer(f, aug[c])) % p
    return aug[:, n:].astype(np.float64)


def rref_kernel_mod_p(Bi, p):
    """Kernel basis of integer matrix Bi mod p via vectorized
    Gauss-Jordan; returns list of int64 kernel vectors."""
    M = Bi.astype(np.int64).copy() % p
    nr, nc = M.shape
    pivots = []
    r = 0
    for c in range(nc):
        col = M[r:, c] % p
        nz = np.nonzero(col)[0]
        if len(nz) == 0:
            continue
        piv = r + int(nz[0])
        M[[r, piv]] = M[[piv, r]]
        iv = pow(int(M[r, c]) % p, p - 2, p)
        M[r] = (M[r] * iv) % p
        f = M[:, c] % p
        f[r] = 0
        M = (M - np.outer(f, M[r])) % p
        pivots.append(c)
        r += 1
        if r == nr:
            break
    free = [c for c in range(nc) if c not in set(pivots)]
    basis = []
    for fcol in free:
        v = np.zeros(nc, dtype=np.int64)
        v[fcol] = 1
        for k, pc in enumerate(pivots):
            v[pc] = (-int(M[k, fcol])) % p
        basis.append(v)
    return basis


def main():
    A = pickle.load(open("/tmp/A1_exact.pkl", "rb"))
    # exact M1 as Fraction dict -> dense mod p
    from scripts.audit_q6_singular_feec_refinement import (
        build_q6_two_skeleton_refinement)
    from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
    complex_ = build_q6_two_skeleton_refinement(1)
    _, M1sp, _ = assemble_l2_masses(complex_)
    M1c = M1sp.tocoo()
    M1_frac = {}
    for i, j, v in zip(M1c.row, M1c.col, M1c.data):
        M1_frac[(int(i), int(j))] = Fraction(float(v)).limit_denominator(10**9)

    from scripts.certify_q6_signed_rep_exact import perm_sign_matrices
    # canonical chain-map involution J1 = -P_e (see
    # certify_q6_antipode_chain_map.py); grading signs s_lambda are
    # those of J1, i.e. opposite to the G=Pe*D convention.
    edges = [tuple(e) for e in complex_.edges]
    eidx = {e: i for i, e in enumerate(edges)}
    def eanti(edge):
        a, b = edge
        ta = tuple(1 - x for x in a); tb = tuple(1 - x for x in b)
        return eidx[(ta, tb) if ta < tb else (tb, ta)]
    perm = [eanti(e) for e in edges]
    sgn = [-1] * NE
    invp = [0] * NE
    for j, i in enumerate(perm):
        invp[i] = j
    sgn_i = [int(x) for x in sgn]

    dims = [m for _, m, _ in SPECTRUM]
    signs = [s for _, _, s in SPECTRUM]
    report = {}
    for p in PRIMES:
        print(f"prime {p}", flush=True)
        inv_cache = {}
        Am = to_mod_p_float(A, p)
        Mm = np.zeros((NE, NE))
        for (i, j), x in M1_frac.items():
            Mm[i, j] = frac_mod(x, p, inv_cache)
        Mi = Mm.astype(np.int64) % p
        Minv = inv_mod_p(Mi, p)
        H = np.mod(Minv @ Am, p)          # M1^{-1} A1 mod p
        # powers and traces
        Pk = [np.eye(NE)]
        for k in range(1, 12):
            Pk.append(np.mod(Pk[-1] @ H, p))
        tr = [int(round(np.trace(Pk[k]))) % p for k in range(11)]
        # Vandermonde solve for multiplicities
        lams = [frac_mod(l, p, {}) for l, _, _ in SPECTRUM]
        V = [[pow(lams[i], k, p) for i in range(11)] for k in range(11)]
        M = [V[k] + [tr[k]] for k in range(11)]
        for c in range(11):
            piv = next(r for r in range(c, 11) if M[r][c] % p)
            M[c], M[piv] = M[piv], M[c]
            iv = pow(M[c][c] % p, p - 2, p)
            M[c] = [(x * iv) % p for x in M[c]]
            for r in range(11):
                if r != c and M[r][c] % p:
                    f = M[r][c] % p
                    M[r] = [(a - f * b) % p for a, b in zip(M[r], M[c])]
        mults = [M[k][11] for k in range(11)]
        # minimal polynomial of H
        coeff = [1]
        for lm in lams:
            new = [0] * (len(coeff) + 1)
            for k, c0 in enumerate(coeff):
                new[k] = (new[k] - lm * c0) % p
                new[k + 1] = (new[k + 1] + c0) % p
            coeff = new
        mH = np.zeros((NE, NE))
        for k in range(12):
            if coeff[k] % p:
                mH = (mH + coeff[k] * Pk[k]) % p
        minpoly_zero = bool(np.all(mH == 0))
        # grading: J1 = p(H) with p interpolating (lambda_i, s_i).
        # If J1 == p(H) mod p as matrices, J1 acts as s_i on the
        # lambda_i-eigenspace.  p via Vandermonde solve mod p.
        # unknowns c_0..c_10 : sum_k c_k lambda_i^k = s_i
        Vp = [[pow(lams[i], k, p) for k in range(11)] for i in range(11)]
        Mp = [Vp[i] + [signs[i] % p] for i in range(11)]
        for c in range(11):
            piv = next(r for r in range(c, 11) if Mp[r][c] % p)
            Mp[c], Mp[piv] = Mp[piv], Mp[c]
            iv = pow(Mp[c][c] % p, p - 2, p)
            Mp[c] = [(x * iv) % p for x in Mp[c]]
            for r in range(11):
                if r != c and Mp[r][c] % p:
                    f = Mp[r][c] % p
                    Mp[r] = [(a - f * b) % p for a, b in zip(Mp[r], Mp[c])]
        coeffs = [Mp[k][11] for k in range(11)]
        pH = np.zeros((NE, NE))
        for k in range(11):
            if coeffs[k] % p:
                pH = (pH + coeffs[k] * Pk[k]) % p
        # J1 = -P_e mod p
        Jm = np.zeros((NE, NE))
        for j, i in enumerate(perm):
            Jm[i, j] = (-1) % p
        poly_match = bool(np.array_equal(pH % p, Jm % p))
        grad = [{"lambda": str(l), "s": s_, "via": "J1=p(H)"}
                for l, _, s_ in SPECTRUM]
        report[p] = {"multiplicities": mults, "expected": dims,
                     "mult_match": mults == dims,
                     "minpoly_zero": minpoly_zero, "traces": tr,
                     "grading": grad, "J1_eq_pH_modp": poly_match}
        print(f"  mult_match={mults == dims} minpoly0={minpoly_zero} "
              f"J1=p(H): {poly_match}", flush=True)
    import json
    json.dump(report, open("/tmp/grading_modp.json", "w"), indent=1,
              default=str)
    print("saved /tmp/grading_modp.json")


if __name__ == "__main__":
    main()
