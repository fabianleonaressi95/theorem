#!/usr/bin/env python3
"""T201: representation-theoretic identification of the two 49s.

ker d_3 (T198) is a 49-dim subrepresentation of C_3 under the
symmetry group of the combinatorial 6-cube.  The mixed ANOVA
sector V11 (T196) is a 49-dim subrepresentation of C^0 under the
same group, where the cube axes split as {sign bits 0-2} |
{rep bits 3-5}.

The relevant group is the wreath product
    G = (B3 x B3) rtimes Z2   (order 4608)
of signed permutations preserving the axis split
(setwise).  B3=48 acts on the embedded point set X, but only
16 of its elements preserve the Hamming edges -- the combinatorial
cube has a LARGER symmetry group than the carrier embedding.

Decisive test: dim Hom_G(V11, ker d3) = (1/|G|) sum_g chi_V11(g)
chi_ker(g).  If =1 the two 49-spaces are isomorphic as G-reps and
an explicit intertwiner can be averaged out.

Outputs audits/Q6_KERNEL_MIXED.json.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH


# ---------- group G = (B3 x B3) rtimes Z2 on 6-bit labels ------

def signed_perms_3():
    """48 signed permutations of 3 bits: (perm, flips).
    Action on a 3-bit value v: out_i = v_{perm[i]} XOR flip_i."""
    out = []
    for perm in itertools.permutations(range(3)):
        for flips in itertools.product((0, 1), repeat=3):
            out.append((perm, flips))
    return out


def apply_sp3(v, perm, flips):
    out = 0
    for i in range(3):
        bit = (v >> perm[i]) & 1
        out |= ((bit ^ flips[i]) << i)
    return out


def gen_group():
    """Yield (low_sp, high_sp, swap) actions on 6-bit labels."""
    sps = signed_perms_3()
    for lo in sps:
        for hi in sps:
            for swap in (0, 1):
                yield (lo, hi, swap)


def vertex_perm_of(elem):
    """Permutation array p[64]: image of vertex label g."""
    lo, hi, swap = elem
    p = np.empty(64, dtype=np.int64)
    for g in range(64):
        low, high = g & 7, g >> 3
        if swap:
            low, high = high, low
        nl = apply_sp3(low, *lo)
        nh = apply_sp3(high, *hi)
        p[g] = (nh << 3) | nl
    return p


# ---------- cell permutation on 3-cells ------------------------

def faces_and_cells():
    faces = CH.faces_by_dim(6)
    cells3 = faces[3]
    index = {c: i for i, c in enumerate(cells3)}
    return faces, cells3, index


def cell_perm_of(elem, cells3, index):
    """Permutation of the 160 three-cells under bit-affine map."""
    lo, hi, swap = elem
    # build the 6-bit affine map on labels: first the (possibly
    # swapped) signed perms act on low/high triples
    p = vertex_perm_of(elem)          # reuse: image of each vertex
    # a 3-cell = (free_axes S, fixed_bits); image determined by
    # image of its vertex set -- but cheaper: apply bit map to
    # cell coordinates directly.  The bit map on positions:
    # positions 0-2 get lo-perm/flips, 3-5 get hi-perm/flips,
    # swap exchanges the two triples.
    # Simpler robust route: map each cell via its vertices once
    # per group element is too slow (4608*160).  Instead derive
    # the affine bit map from vertex_perm_of on basis labels.
    # bit j of label g: image bit = p[g] bit.  The map is affine:
    # img = A g XOR c  over GF(2)^6.  Extract A columns and c.
    c = p[0]
    A = np.zeros((6, 6), dtype=np.int64)
    for j in range(6):
        A[:, j] = np.array([((p[1 << j] ^ c) >> b) & 1
                            for b in range(6)])
    # A must be a permutation matrix for cube automorphisms
    pcell = np.empty(160, dtype=np.int64)
    psgn = np.ones(160)
    for j, (S, fixed) in enumerate(cells3):
        # free axes map: axis a -> position b with A[b,a]=1
        pi = [int(np.argmax(A[:, a])) for a in range(6)]
        eps = [int(c >> b) & 1 for b in range(6)]
        free2 = tuple(sorted(pi[a] for a in S))
        fb = 0
        inv = [0] * 6
        for a in range(6):
            inv[pi[a]] = a
        for b in range(6):
            if b in free2:
                continue
            a = inv[b]
            va = (fixed >> a) & 1
            if va ^ eps[b]:
                fb |= (1 << b)
        # orientation sign of the induced map on the oriented
        # cell: permutation sign of S -> pi(S) times (-1) per
        # flipped FREE axis
        Ssorted = sorted(S)
        imgs = [pi[a] for a in Ssorted]
        # permutation taking sorted images into free2 order
        order = [free2.index(x) for x in imgs]
        # sign of permutation 'order'
        inv_cnt = sum(1 for i in range(len(order))
                      for j in range(i + 1, len(order))
                      if order[i] > order[j])
        sgn = -1.0 if inv_cnt % 2 else 1.0
        for a in S:
            if eps[pi[a]]:
                sgn = -sgn
        pcell[j] = index[(free2, fb)]
        psgn[j] = sgn
    return pcell, psgn


def perm_sign(perm):
    m = len(perm)
    inv = sum(1 for i in range(m) for j in range(i + 1, m)
              if perm[i] > perm[j])
    return -1.0 if inv % 2 else 1.0


def mixed_basis():
    rep = np.repeat(np.arange(8), 8)
    sign = np.tile(np.arange(8), 8)
    rk, sk = [], []
    for k in range(1, 8):
        v = np.zeros(8); v[k] = 1.0; v[0] = -1.0
        rk.append(v)
    for s in range(1, 8):
        v = np.zeros(8); v[s] = 1.0; v[0] = -1.0
        sk.append(v)
    B = np.column_stack(
        [np.outer(rk[a], sk[b])[rep, sign]
         for a in range(7) for b in range(7)])
    B, _ = np.linalg.qr(B)
    return B


def run():
    faces, cells3, cindex = faces_and_cells()
    D3 = CH.boundary_matrix(3, faces)          # (240,160)
    _, sv, Vt = np.linalg.svd(D3, full_matrices=True)
    rank = int((sv > 1e-9 * sv[0]).sum())
    Q = Vt[rank:].T                            # (160,49)
    QQT = Q @ Q.T                              # projector onto ker

    B11 = mixed_basis()                        # (64,49)
    C11 = B11 @ B11.T                          # projector onto V11

    # sanity: is ker d3 invariant under G with SIGNED cell
    # permutations?  P_g e_j = sgn_j e_{pc[j]}
    test_elems = [next(gen_group()),
                  (signed_perms_3()[1], signed_perms_3()[7], 1)]
    inv_errs = []
    for e in test_elems:
        pc, ps = cell_perm_of(e, cells3, cindex)
        PQ = np.zeros((160, 160))
        PQ[pc, np.arange(160)] = ps
        inv_errs.append(float(np.abs(D3 @ (PQ @ Q)).max()))

    # character inner product over all of G, plain and twisted
    # by honest 1-dim characters of the cube-automorphism group:
    # det of the 6x6 signed-permutation linear part, sign of its
    # permutation part, swap parity -- all genuine homomorphisms.
    def cube_chars(elem):
        """Honest 1-dim characters read off the TRUE affine map
        img = sigma(x) XOR c on GF(2)^6 extracted from the vertex
        permutation: det = sgn(sigma)*(-1)^|c|, psign = sgn(sigma),
        swap parity from the element flag."""
        pv = vertex_perm_of(elem)
        c6 = int(pv[0])
        sig = [0] * 6
        for j in range(6):
            sig[j] = int(np.argmax(
                [(int(pv[1 << j]) ^ c6) >> b & 1
                 for b in range(6)]))
        # sig[j] = output position of input bit j (forward perm)
        psign = perm_sign(sig)
        det = -psign if bin(c6).count("1") % 2 else psign
        return det, psign, (-1.0 if elem[2] else 1.0)

    twists = {
        "trivial": lambda c: 1.0,
        "det6": lambda c: c[0],
        "perm6_sign": lambda c: c[1],
        "swap_parity": lambda c: c[2],
        "det6_x_swap": lambda c: c[0] * c[2],
    }
    hom = {k: 0.0 for k in twists}
    n = 0
    sps = signed_perms_3()
    ar64 = np.arange(64)
    for lo in sps:
        for hi in sps:
            for swap in (0, 1):
                e = (lo, hi, swap)
                pv = vertex_perm_of(e)
                chi_v = float(np.sum(C11[pv, ar64]))
                pc, ps = cell_perm_of(e, cells3, cindex)
                chi_k = float(np.sum(ps * QQT[pc, np.arange(160)]))
                cc = cube_chars(e)
                for name, tw in twists.items():
                    hom[name] += chi_v * chi_k * tw(cc)
                n += 1
    hom = {k: v / n for k, v in hom.items()}

    out = {
        "group_order": n,
        "ker_d3_dim": 49,
        "V11_dim": 49,
        "sample_invariance_errs": inv_errs,
        "dim_Hom_G(V11, ker_d3)": hom,
        "isomorphic_as_G_reps": bool(
            abs(hom["trivial"] - 1.0) < 1e-6),
        "isomorphic_up_to_twist": {
            k: bool(abs(v - 1.0) < 1e-6)
            for k, v in hom.items() if k != "trivial"},
        "note": ("Hom-dim 1 => unique intertwiner up to scale; "
                 "0 => different representations; >1 => "
                 "multiplicity."),
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_KERNEL_MIXED.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    run()
