#!/usr/bin/env python3
"""Sector coupling matrix for the Q6 ANOVA decomposition.

For every pair of sectors (A,B) in {1, 7_L, 7_R, 49} and every
output sector C, compute the bilinear product map

    (f,g) -> P_C( (P_A f) * (P_B g) )        (pointwise product)

restricted to the sector subspaces, and certify:
  - which channels (A,B) -> C are identically ZERO
  - the rank of each nonzero channel (full vs reduced)

Sector subspaces of C[T x T] (dim 64), T = F_2^3:
  1   : constants                                   (dim 1)
  7_L : functions of a only, mean-zero in a         (dim 7)
  7_R : functions of b only, mean-zero in b         (dim 7)
  49  : V (x) V, mean-zero in each factor           (dim 49)

Predictions checked against the twisted-Leibniz defect table
of audit_q6_leibniz_sectors:
  7L x 7L -> {1,7L};  7L x 7R -> {49};
  7L x 49 -> {7R,49};  49 x 49 -> {1,7L,7R,49}.

Output: audits/Q6_SECTOR_COUPLING.json
"""
import itertools
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "Q6_SECTOR_COUPLING.json"
N = 8
rng = np.random.default_rng(3)

# ---------- sector bases --------------------------------------------
def mean_zero_basis():
    """Basis of V = {f on T : sum f = 0}, dim 7.
    u_a(x) = delta_{x,a} - 1/8 for a = 0..6."""
    cols = []
    for a in range(7):
        v = -np.full(N, 1.0 / N)
        v[a] += 1.0
        cols.append(v)
    return np.array(cols).T          # 8 x 7


U = mean_zero_basis()                  # 8 x 7 basis of V
ONES8 = np.ones(N)


def kron_basis():
    """Return dict sector -> matrix (64 x d) whose columns span
    the sector subspace of C[T x T] = C^8 (x) C^8."""
    # index convention: flat = a*8 + b  (a = first factor)
    sectors = {}
    # 1 : constants
    sectors["1"] = np.ones((N * N, 1))
    # 7_L : u_a (x) 1_b  -> depends only on a, mean-zero in a
    cols = []
    for j in range(7):
        M = np.outer(U[:, j], ONES8).reshape(-1)   # a-major? check
        cols.append(M)
    sectors["7_L"] = np.array(cols).T
    # 7_R : 1_a (x) u_b
    cols = []
    for j in range(7):
        M = np.outer(ONES8, U[:, j]).reshape(-1)
        cols.append(M)
    sectors["7_R"] = np.array(cols).T
    # 49 : u_a (x) u_b
    cols = []
    for i in range(7):
        for j in range(7):
            cols.append(np.outer(U[:, i], U[:, j]).reshape(-1))
    sectors["49"] = np.array(cols).T
    return sectors


# ---------- ANOVA projectors as 64x64 matrices ------------------------
def anova_projectors():
    """Explicit 64x64 projector matrices for sectors 1,7L,7R,49."""
    I8 = np.eye(N)
    J8 = np.ones((N, N)) / N
    # C[T] = 1 (+) V : projector onto constants = J8, onto V = I-J8
    P1_T = J8
    PV_T = I8 - J8
    # on T x T (Kronecker, first factor = a):
    # 1   : J8 (x) J8
    # 7_L : PV_T (x) J8      [mean-zero in a, constant in b]
    # 7_R : J8 (x) PV_T
    # 49  : PV_T (x) PV_T
    P = {
        "1": np.kron(P1_T, P1_T),
        "7_L": np.kron(PV_T, P1_T),
        "7_R": np.kron(P1_T, PV_T),
        "49": np.kron(PV_T, PV_T),
    }
    return P


SECTOR_NAMES = ["1", "7_L", "7_R", "49"]


def main():
    bases = kron_basis()
    projs = anova_projectors()

    # sanity: bases span the same spaces as projectors
    for name in SECTOR_NAMES:
        B = bases[name]
        # check each basis vector lies in sector: P B = B
        err = np.max(np.abs(projs[name] @ B - B))
        assert err < 1e-10, (name, err)
        # and is annihilated by other sectors
        for other in SECTOR_NAMES:
            if other != name:
                e2 = np.max(np.abs(projs[other] @ B))
                assert e2 < 1e-10, (name, other, e2)

    table = {}
    for A in SECTOR_NAMES:
        for B in SECTOR_NAMES:
            BA, BB = bases[A], bases[B]
            # all pairwise pointwise products: columns = vec(b_i * b_j)
            prods = []
            for i in range(BA.shape[1]):
                for j in range(BB.shape[1]):
                    prods.append(BA[:, i] * BB[:, j])
            M = np.array(prods).T          # 64 x (dA*dB)
            row = {}
            for C in SECTOR_NAMES:
                MC = projs[C] @ M          # projected products
                r = np.linalg.matrix_rank(MC, tol=1e-9)
                if r > 0:
                    row[C] = {"rank": int(r),
                              "channel_dim": int(M.shape[1])}
            table[f"{A} x {B}"] = row if row else {"NULL": True}

    res = {
        "sector_dims": {k: int(v.shape[1]) for k, v in bases.items()},
        "coupling_table": table,
        "interpretation": {
            "rule": "P_C((P_A f)(P_B g)) nonzero channels with ranks; "
                    "NULL = identically zero for all f,g",
            "note": "ranks are dimensions of the image of the "
                    "bilinear product map into sector C",
        },
        "verdict": "see table; compare with twisted-Leibniz "
                   "defect sectors in Q6_LEIBNIZ_SECTORS.json",
    }
    OUT.write_text(json.dumps(res, indent=2, default=str))
    print(json.dumps(res, indent=2, default=str))


if __name__ == "__main__":
    main()
