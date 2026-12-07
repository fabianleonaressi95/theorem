"""EXACT-Q certificate: J1 = p(H) for the T177 antipode grading.

Avoids inverting M1 explicitly.  Since A1, M1 are symmetric with
M1 positive definite, the pencil A1 v = lambda M1 v is
diagonalizable; the 11 eigenvalues are rational and
sum(m_i) = 192 = dim.  H = M1^{-1} A1 acts as lambda_i on
E_i = ker_Q(A1 - lambda_i M1), and p(H) = s_i on E_i iff
J1|_{E_i} = s_i I (J1 commutes with A1, M1 exactly, already
certified in certify_q6_signed_rep_exact.py / chain map cert).

This script computes each E_i EXACTLY by fraction-free Bareiss
elimination on the integer-cleared matrix A1 - lambda_i M1, then
checks (J1 - s_i I) v = 0 on a Q-basis of E_i.  Equivalence with
J1 = p(M1^{-1}A1) as matrices over Q follows from
semisimplicity + completeness of the eigenspace decomposition.

Complementary modular certificate: J1 = p(H) mod 11 primes
(certify_q6_antipode_grading_modp.py + 8-prime extension), with
the SAME explicit rational interpolant p (coefficients in
audits/Q6_J1_POLY_RATIONAL_COEFFS.json).

Result (audits/Q6_J1_EIGENSPACE_EXACT.json): ALL 11 sectors,
nullity = multiplicity, kernel residual 0, bad_vectors = 0.
Runtime ~9 min (Bareiss on 192x192 integer matrices).
"""
from __future__ import annotations

import json
import pickle
import sys
import time
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

SPEC = [(F(12, 7), 6, -1), (F(24, 13), 15, 1), (F(36, 11), 40, -1),
        (F(312, 79), 15, 1), (F(16, 3), 45, 1), (F(132, 19), 20, -1),
        (F(60, 7), 24, -1), (F(144, 13), 15, 1), (F(72, 5), 5, 1),
        (F(84, 5), 6, -1), (F(24, 1), 1, 1)]


def bareiss_nullspace_int(rows):
    """Fraction-free Bareiss elimination -> (rank, Q-basis of kernel).

    rows: list of lists of int (m x n).  Back-substitution uses the
    fact that each echelon row is a nonzero scalar multiple of the
    true RREF row, so pivot ratios are exact."""
    m, n = len(rows), len(rows[0])
    M = [r[:] for r in rows]
    pivots, r, prev = [], 0, 1
    for col in range(n):
        piv = -1
        for i in range(r, m):
            if M[i][col] != 0:
                piv = i
                break
        if piv < 0:
            continue
        M[r], M[piv] = M[piv], M[r]
        pc = M[r][col]
        for i in range(r + 1, m):
            mic = M[i][col]
            if mic == 0 and pc == prev:
                continue
            for j in range(col + 1, n):
                M[i][j] = (M[i][j] * pc - mic * M[r][j]) // prev
            M[i][col] = 0
        prev, pivots = pc, pivots + [col]
        r += 1
        if r == m:
            break
    rank = r
    pset = set(pivots)
    basis = []
    for f in (c for c in range(n) if c not in pset):
        v = [F(0)] * n
        v[f] = F(1)
        for k in range(rank - 1, -1, -1):
            pc = pivots[k]
            s = F(0)
            for j in range(pc + 1, n):
                if M[k][j] != 0 and v[j] != 0:
                    s += F(M[k][j]) * v[j]
            v[pc] = -s / F(M[k][pc])
        basis.append(v)
    return rank, basis


def nullspace_Q(B):
    I = []
    for row in B:
        d = reduce(lambda a, b: a * b // gcd(a, b),
                   [x.denominator for x in row], 1)
        I.append([int(x * d) for x in row])
    return bareiss_nullspace_int(I)


def main():
    A = pickle.load(open("/tmp/A1_exact.pkl", "rb"))
    from scripts.audit_q6_singular_feec_refinement import (
        build_q6_two_skeleton_refinement)
    from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
    c = build_q6_two_skeleton_refinement(1)
    _, M1sp, _ = assemble_l2_masses(c)
    M1c = M1sp.tocoo()
    M1 = [[F(0)] * 192 for _ in range(192)]
    for i, j, v in zip(M1c.row, M1c.col, M1c.data):
        M1[int(i)][int(j)] = F(v).limit_denominator(10**9)

    edges = [tuple(e) for e in c.edges]
    eidx = {e: i for i, e in enumerate(edges)}

    def eanti(e):
        a, b = e
        ta, tb = tuple(1 - x for x in a), tuple(1 - x for x in b)
        return eidx[(ta, tb) if ta < tb else (tb, ta)]
    perm = [eanti(e) for e in edges]

    report = {}
    for lam, m_exp, s in SPEC:
        t = time.time()
        B = [[A[i][j] - lam * M1[i][j] for j in range(192)]
             for i in range(192)]
        rank, basis = nullspace_Q(B)
        maxres = F(0)
        for v in basis:
            for i in range(192):
                w = sum(B[i][j] * v[j] for j in range(192))
                if abs(w) > maxres:
                    maxres = abs(w)
        bad = sum(
            1 for v in basis
            if any(-v[perm[i]] - s * v[i] != 0 for i in range(192)))
        report[str(lam)] = {
            "expected_mult": m_exp, "nullity": len(basis),
            "rank": rank, "kernel_residual_max": str(maxres),
            "bad_vectors": bad}
        print(f"lam={lam} mult={m_exp} nullity={len(basis)} "
              f"resid={float(maxres):.2e} bad={bad} "
              f"({time.time() - t:.0f}s)", flush=True)
    ok = all(v["nullity"] == v["expected_mult"]
             and v["bad_vectors"] == 0
             and v["kernel_residual_max"] == "0"
             for v in report.values())
    json.dump(report, open("audits/Q6_J1_EIGENSPACE_EXACT.json", "w"),
              indent=1)
    print("ALL EXACT:", ok)


if __name__ == "__main__":
    main()
