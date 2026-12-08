#!/usr/bin/env python3
"""T216: does the T201 six-dimensional channel V6 appear in
the torus cohomology H*(T^6) = Lambda* R^6 ?

Method: compute the character chi_V6 of the 6-dim channel
subspace sub64 (64x6 orthonormal basis of vertex functions,
from T201 intertwiner T @ V11 top-6 singular subspace) under
the G0=(B3xB3)Z2 vertex action.  Then inner products
(1/|G|) sum_g chi_V6(g) conj(chi_{Lambda^k R^6}(g)) give
the multiplicity of V6-isotypic content in each H^k(T^6).

If some multiplicity is a positive integer -> V6 embeds in
H^k(T^6) -> first honest channel/cohomology coupling.

Outputs audits/Q6_T216_V6_TORUS.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_kernel_mixed as KM
from scripts.audit_q6_t212_torus import chi_exterior

ROOT = Path(__file__).resolve().parent.parent


def v6_character():
    T = np.load(ROOT / "audits/Q6_T201_intertwiner.npy")
    V11 = KM.mixed_basis()
    Mm = T @ V11
    _, _, vt = np.linalg.svd(Mm, full_matrices=False)
    sub64 = V11 @ vt[:6].T                    # 64 x 6
    elems = list(KM.gen_group())
    chi = np.zeros(len(elems))
    for i, e in enumerate(elems):
        p = KM.vertex_perm_of(e)              # image of g
        # rep on functions: (R f)(v) = f(p^{-1} v); trace of
        # restricted rep = tr(sub64^T P sub64) with
        # (P sub64)[v] = sub64[p^{-1}v].  Build inverse perm.
        inv = np.empty(64, dtype=int)
        inv[p] = np.arange(64)
        # M = sub64^T @ sub64[inv,:]
        M = sub64.T @ sub64[inv, :]
        chi[i] = np.trace(M)
    return chi, elems


def run():
    chi_v6, elems = v6_character()
    G = len(elems)
    out = {"dim_V6": 6, "group_order": G,
           "chi_v6_first5": [float(x) for x in chi_v6[:5]],
           "chi_v6_norm_check": float(
               np.sum(np.abs(chi_v6) ** 2)) / G}
    mults = {}
    for k in range(7):
        chi_k = np.array([chi_exterior(e, k) for e in elems])
        m = float(np.sum(chi_v6 * chi_k)) / G
        mults[str(k)] = round(m, 6)
    out["multiplicity_V6_in_H^k(T6)"] = mults
    # also overlaps with the three stored T201 characters
    d = np.load(ROOT / "audits/Q6_T201_characters.npz",
                allow_pickle=True)
    stored = {"chi_v11": d["chi_v11"].astype(float),
              "chi_ker": d["chi_ker"].astype(float),
              "sgn6": d["sgn6"].astype(float)}
    out["overlaps_vs_T201_chars"] = {
        name: round(float(np.sum(chi_v6 * ch)) / G, 6)
        for name, ch in stored.items()}
    path = ROOT / "audits/Q6_T216_V6_TORUS.json"
    path.write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out, indent=2, default=float))


if __name__ == "__main__":
    run()
