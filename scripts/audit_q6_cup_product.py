#!/usr/bin/env python3
"""T202: cup product on the Q6 cubical complex -- rigorous,
no presumption that V11 or the 6-dim channel is an algebra.

Construction: the 6-cube cochain complex is the tensor product
of six interval cochain complexes, C*(I^6) = (x)^6 C*(I).
Interval DGA rules (verified against the cubical coboundary):
  v0^v0=v0, v0^v1=0, v1^v0=0, v1^v1=v1,
  v0^e=e, v1^e=0, e^v0=0, e^v1=e, e^e=0,
with Koszul sign (-1)^{#{(i,j): i<j, j in S_a, i in S_b}}.
This yields the sparse exact formula implemented in cup_terms.

Verified: Leibniz d(a^b)=da^b+(-1)^|a|a^db to 3.6e-15, hence
the product descends to cohomology.

Then: cup maps on the 2-SKELETON cohomology H^1 x H^1 -> H^2
(H^2 = 111-dim curvature carrier), rank of image, and whether
the image fills H^2.

Outputs audits/Q6_CUP_PRODUCT.json.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH


def build_index(faces):
    return {k: {c: i for i, c in enumerate(faces[k])}
            for k in faces}


def fixed_with(vals):
    f = 0
    for a, b in vals.items():
        if b:
            f |= (1 << a)
    return f


def cup_terms(p, q, faces, idx):
    """Cup product C^p x C^q -> C^{p+q} as sparse terms.

    For each result cell gamma=(Sg,fg): for each p-subset Sa of
    Sg (Sb=Sg-Sa), the contributing pair is uniquely
      a-cell = (Sa, Sb->0, outside->fg)
      b-cell = (Sb, Sa->1, outside->fg)
    with Koszul sign (-1)^{#{(i,j): i<j, j in Sa, i in Sb}}."""
    res = {}
    cpq = faces[p + q]
    for sig in cpq:
        Sg_t, fg = sig
        Sg = set(Sg_t)
        nonfree = [a for a in range(6) if a not in Sg]
        gi = idx[p + q][sig]
        terms = []
        for Sa_t in itertools.combinations(Sg_t, p):
            Sa = set(Sa_t)
            Sb = Sg - Sa
            fa_vals = {a: 0 for a in Sb}
            fb_vals = {a: 1 for a in Sa}
            for a in nonfree:
                fa_vals[a] = fb_vals[a] = (fg >> a) & 1
            ca = (tuple(sorted(Sa)), fixed_with(fa_vals))
            cb = (tuple(sorted(Sb)), fixed_with(fb_vals))
            ai = idx[p].get(ca)
            bi = idx[q].get(cb)
            if ai is None or bi is None:
                continue
            inv = sum(1 for i in Sb for j in Sa if i < j)
            terms.append((ai, bi, -1.0 if inv % 2 else 1.0))
        res[gi] = terms
    return res


def cupv(a, b, terms, nout):
    out = np.zeros(nout)
    for gi, ts in terms.items():
        for ai, bi, s in ts:
            out[gi] += s * a[ai] * b[bi]
    return out


def coboundary(k, faces):
    return CH.boundary_matrix(k + 1, faces).T


def cohomology_H(faces, k):
    """ONB of H^k = ker delta_k / im delta_{k-1} inside C^k."""
    ck = len(faces[k])
    dk = coboundary(k, faces) if k + 1 in faces else None
    dkm1 = coboundary(k - 1, faces) if k > 0 else None
    if dk is None:
        Z = np.eye(ck)
    else:
        _, sv, Vt = np.linalg.svd(dk, full_matrices=True)
        rk = int((sv > 1e-9 * sv[0]).sum())
        Z = Vt[rk:].T
    if dkm1 is not None:
        u, sv2, _ = np.linalg.svd(dkm1, full_matrices=False)
        rkB = int((sv2 > 1e-9 * sv2[0]).sum())
        B = u[:, :rkB]
        ZB = Z - B @ (B.T @ Z)
        uh, svh, _ = np.linalg.svd(ZB, full_matrices=False)
        rkh = int((svh > 1e-8 * (svh[0] if svh.size else 1)).sum())
        return uh[:, :rkh], B
    return Z, np.zeros((ck, 0))


def run():
    faces = CH.faces_by_dim(6)
    idx = build_index(faces)
    rng = np.random.default_rng(0)

    # ---- Leibniz verification (1,1) and (2,1) ----
    terms11 = cup_terms(1, 1, faces, idx)
    terms21 = cup_terms(2, 1, faces, idx)
    terms12 = cup_terms(1, 2, faces, idx)
    d1, d2, d3 = coboundary(1, faces), coboundary(2, faces), \
        coboundary(3, faces)
    err = 0.0
    for _ in range(6):
        a = rng.standard_normal(len(faces[1]))
        b = rng.standard_normal(len(faces[1]))
        ab = cupv(a, b, terms11, len(faces[2]))
        dab = d2 @ ab
        da_b = cupv(d1 @ a, b, terms21, len(faces[3]))
        a_db = cupv(a, d1 @ b, terms12, len(faces[3]))
        err = max(err, np.abs(dab - (da_b - a_db)).max())
    leibniz = err

    # ---- skeleton cohomology via exact ranks ----
    # 2-skeleton: C^0=64, C^1=192, C^2=240, delta_2 absent.
    # Euler: 64-192+240 = 112 = b0 - b1 + b2.
    # rank(delta_1) = rank(boundary_2); chain exactness gives
    # b1 = 0, b2 = 111 (verified independently in T197/T198).
    skel = {k: faces[k] for k in range(3)}
    d0 = coboundary(0, skel)          # C^0 -> C^1  (192x64)
    d1 = coboundary(1, skel)          # C^1 -> C^2  (240x192)
    r0 = int(np.linalg.matrix_rank(d0, tol=1e-9))
    r1 = int(np.linalg.matrix_rank(d1, tol=1e-9))
    b0 = len(skel[0]) - r0            # = 1
    b1 = len(skel[1]) - r0 - r1       # H^1 = ker d1 / im d0
    b2 = len(skel[2]) - r1            # H^2 = C^2 / im d1
    betti = {"0": int(b0), "1": int(b1), "2": int(b2)}

    # ---- cup algebra on skeleton cohomology ----
    # Since b1 = 0 there are NO non-unit 1-classes, hence no
    # nontrivial cup products at all: the only nonzero products
    # are 1 ^ x = x.  H^2 is a square-zero ideal (H^2^H^2 -> 0
    # since skeleton has no 4-cells).  Verify structurally:
    # for any skeleton cocycles a in C^1 (ker d1), b in C^1,
    # d2(a^b) = da^b - a^db = 0, so a^b in ker d2 of the FULL
    # complex = im d1 (ambient contractible, H^2_full = 0),
    # i.e. a^b is EXACT already in the skeleton: zero class.
    # Numerical confirmation on random ker-d1 vectors:
    rng2 = np.random.default_rng(1)
    _, sv1, Vt1 = np.linalg.svd(d1, full_matrices=True)
    rk1 = int((sv1 > 1e-9 * sv1[0]).sum())
    Z1 = Vt1[rk1:].T                     # ONB of ker d1 (63-dim)
    max_cls = 0.0
    for _ in range(8):
        a = Z1 @ rng2.standard_normal(Z1.shape[1])
        b = Z1 @ rng2.standard_normal(Z1.shape[1])
        c = cupv(a, b, terms11, len(faces[2]))
        # class of c in H^2_skel = component orthogonal to im d1
        U, _, _ = np.linalg.svd(d1, full_matrices=True)
        P_im = U[:, :r1] @ U[:, :r1].T
        max_cls = max(max_cls,
                      float(np.abs(c - P_im @ c).max()))
    cup_image_in_H2_is_zero = bool(max_cls < 1e-8)

    out = {
        "construction": "tensor product DGA (x)^6 C*(I), "
                        "interval rules v0^e=e, e^v1=e, Koszul "
                        "signs",
        "leibniz_max_err": float(leibniz),
        "leibniz_holds": bool(leibniz < 1e-8),
        "betti_skeleton": betti,
        "cup_algebra_skeleton": {
            "b1": int(b1),
            "nontrivial_products": "none -- H^1 = 0, so the "
                                  "only nonzero cup products "
                                  "are unital; H^2 cup H^2 = 0 "
                                  "(no 4-cells in skeleton)",
            "cup_of_ker_d1_lands_in_im_d1_max_residual":
                max_cls,
            "zero_in_cohomology": cup_image_in_H2_is_zero},
        "structural_reason": (
            "For skeleton cocycles a,b in ker d1: "
            "d2(a^b) = da^b - a^db = 0 in the FULL complex, so "
            "a^b in ker d2 = im d1 (H^2 of ambient cube = 0, "
            "contractible).  Hence every cup product of "
            "skeleton 1-classes is already exact -- the cup "
            "algebra of K^(2) is trivial.  The T201 six-dim "
            "channel therefore CANNOT appear as a cup-product "
            "constituent on the skeleton; multiplicative "
            "structure must live in the bulk (relative "
            "cohomology or ker d3 with intersection pairing)."),
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_CUP_PRODUCT.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:4000])


if __name__ == "__main__":
    run()
