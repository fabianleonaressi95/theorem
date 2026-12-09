#!/usr/bin/env python3
"""Exact certificate: generic rank of F(U)=d1^U d0^U is 57.

Specialization: link phases in {0,pi/2,pi,3pi/2} (4th roots of
unity) -> all entries of F are GAUSSIAN INTEGERS.
Config: rng(7015) -> k[ax,tl] in {0,1,2,3}, phase = i^k.

Arithmetic is exact in Z[i]: transport phases are products of
oriented units g_k^{td} (g^{-1}=conj g), d0 head = g_e,
tail = -1.  F = d1 d0 computed with Gaussian-integer pairs.

Then: exact rank over Q(i), a 57x57 minor with nonzero
determinant in Z[i].  Combined with the proved identity
F(U) W* = 0 (cap-vertex polynomial cancellation), this gives
rank_gen F = 57 and ker F(U) = W* on a dense open set.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_hodge_dirac import Setup
from scripts.audit_q6_hodge_dirac import build_index as bi
from scripts.audit_q6_dirac_index import face_cycle

I = sp.I


def gpow(k):
    """i^k as sympy gaussian int."""
    return [1, I, -1, -I][k % 4]


def build_F_gauss(S):
    rng = np.random.default_rng(7015)
    K = rng.integers(0, 4, (6, 64))
    K = K * S.edge_mask()
    # link unit for canonical edge (ax,tl): i^{K[ax,tl]}
    # d0[e,v]: head -> g_e ; tail -> -1
    # vertex cochain index via int2vidx
    # build sparse dict entries for d0 (ne x nv) and d1 (nf x ne)
    D0 = defaultdict(dict)   # (ei, vco) -> gaussian
    for ei, (ax, tl, hd) in enumerate(S.einfo):
        g = gpow(int(K[ax, tl]))
        D0[(ei, S.int2vidx[hd])] = g
        D0[(ei, S.int2vidx[tl])] = -1
    D1 = defaultdict(dict)   # (fi, ei) -> gaussian
    for fi, face in enumerate(S.c.faces):
        ints = [S.vmap[S.vidx[v]] for v in face]
        V, cyc = face_cycle(ints)
        # oriented unit for cycle edge k: g_k^{td_k}
        units = []
        for ax, tl, td in cyc:
            g = gpow(int(K[ax, tl]))
            units.append(g if td == 1 else sp.conjugate(g))
        for j, (ax, tl, td) in enumerate(cyc):
            ei = S.eidx[(ax, tl)]
            upto = j if td == 1 else j + 1
            prod = sp.Integer(1)
            for k in range(upto):
                prod *= units[k]
            sgn = int(S.d1[fi, ei])
            D1[(fi, ei)] = prod * sgn
    # F[f,v] = sum_e D1[f,e] D0[e,v]
    F = sp.zeros(S.nf, 64)
    for (fi, ei), a in D1.items():
        for (ej, v), b in D0.items():
            if ej == ei:
                F[fi, v] += a * b
    return F


def main():
    S = Setup()
    bi(S)
    F = build_F_gauss(S)
    out = {}
    # exact kernel check on cap vertices
    vidx2int = {v: i for i, v in S.int2vidx.items()}
    cap = [i for i in range(64)
           if bin(vidx2int[i]).count("1") >= 5]
    out["cap_exact_zero"] = all(
        all(F[fi, i] == 0 for fi in range(S.nf)) for i in cap)
    # exact rank
    rk = F.rank()
    out["exact_rank"] = int(rk)
    # extract minor: rref pivot rows/cols on full F
    rr = F.rref()[1]
    piv_cols = sorted(rr)
    sub = F.extract([i for i in range(S.nf)], piv_cols)
    # need 57 rows: rref of sub^T gives pivot rows
    rref_sub = sub.T.rref()
    piv_rows = sorted(rref_sub[1])[:rk]
    minor = F.extract(piv_rows, piv_cols[:rk])
    det = minor.det()
    out["minor_size"] = [minor.rows, minor.cols]
    out["det_nonzero"] = bool(det != 0)
    out["det"] = str(det)
    out["rows"] = piv_rows
    out["cols"] = piv_cols[:rk]
    Path("audits/Q6_RANK57_CERT.json").write_text(
        json.dumps(out, indent=2) + "\n")
    print(json.dumps({k: v for k, v in out.items()
                      if k not in ("rows", "cols")}, indent=2))
    print("det =", det)


if __name__ == "__main__":
    main()
