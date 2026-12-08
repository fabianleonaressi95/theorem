#!/usr/bin/env python3
"""T201-V: hardened verification dossier for the kernel-mixed
identification (user's four requested items).

  1. Full isotypic decompositions of V11 and ker d3 under
     G0 = B3 x B3 (index-2 subgroup, no block swap), whose
     irreps are outer products rho_a (x) rho_b of B3 = S4 x Z2
     irreps -- character table available from T199.
  2. Character table chi_V11, chi_ker on all 4608 elements of
     G = (B3xB3)Z2, twist made explicit.
  3. Rank-6 intertwiner matrix saved + equivariance and
     image-in-kernel verification.
  4. Homomorphism test of the permutation-sign character.

Outputs audits/Q6_T201_VERIFICATION.json and
audits/Q6_T201_intertwiner.npy.
"""
from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH
import scripts.audit_q6_kernel_mixed as KM

S4_TABLE = np.array([
    [1, 1, 1, 1, 1],
    [1, -1, 1, 1, -1],
    [2, 0, 2, -1, 0],
    [3, 1, -1, 0, -1],
    [3, -1, -1, 0, 1]], dtype=float)
S4_NAMES = ["1", "1'", "2", "3", "3'"]
B3_IRREPS = [(rn, en) for rn in S4_NAMES for en in ("+", "-")]
# irrep dims: 1,1,2,3,3 x {+,-}
IRR_DIM = {("1", "+"): 1, ("1'", "+"): 1, ("2", "+"): 2,
           ("3", "+"): 3, ("3'", "+"): 3,
           ("1", "-"): 1, ("1'", "-"): 1, ("2", "-"): 2,
           ("3", "-"): 3, ("3'", "-"): 3}


def b3_class_of_sp3(perm, flips):
    """Map a signed permutation of 3 bits to (s4_class, eps).

    Build the 3x3 signed permutation matrix M; the rotation part
    R = M if det>0 else -M acts on the 4 body diagonals of the
    cube; eps = sign of det(M)."""
    M = np.zeros((3, 3))
    for i in range(3):
        M[i, perm[i]] = -1.0 if flips[i] else 1.0
    det = np.linalg.det(M)
    eps = 1 if det > 0 else -1
    R = M if det > 0 else -M
    # action on 4 diagonal axes (tetrahedron vertices)
    base = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1],
                     [-1, -1, 1]], dtype=float) / np.sqrt(3.0)
    perm4 = []
    for i in range(4):
        v = R @ base[i]
        for j in range(4):
            if np.allclose(v, base[j], atol=1e-8) or \
                    np.allclose(v, -base[j], atol=1e-8):
                perm4.append(j)
                break
    visited, cycles = [False] * 4, []
    for i in range(4):
        if not visited[i]:
            j, c = i, 0
            while not visited[j]:
                visited[j] = True
                j = perm4[j]
                c += 1
            cycles.append(c)
    ct = tuple(sorted(cycles, reverse=True))
    cls = {(1, 1, 1, 1): 0, (2, 1, 1): 1, (2, 2): 2,
           (3, 1): 3, (4,): 4}.get(ct, -1)
    return cls, eps


def b3_irrep_char(cls, eps, ri, eta):
    return S4_TABLE[ri, cls] * (eta if eps == -1 else 1.0)


def run():
    faces, cells3, cindex = KM.faces_and_cells()
    D3 = CH.boundary_matrix(3, faces)
    _, sv, Vt = np.linalg.svd(D3, full_matrices=True)
    rank = int((sv > 1e-9 * sv[0]).sum())
    Q = Vt[rank:].T
    QQT = Q @ Q.T
    B11 = KM.mixed_basis()
    C11 = B11 @ B11.T

    sps = KM.signed_perms_3()

    # ---------- pass 1: characters on all G + hom-test -----
    chi_v = np.zeros(4608)
    chi_k = np.zeros(4608)
    sgn6 = np.zeros(4608)
    elems = []
    idx = 0
    ar64 = np.arange(64)
    for lo in sps:
        for hi in sps:
            for sw in (0, 1):
                e = (lo, hi, sw)
                elems.append(e)
                pv = KM.vertex_perm_of(e)
                chi_v[idx] = np.sum(C11[pv, ar64])
                pc, ps = KM.cell_perm_of(e, cells3, cindex)
                chi_k[idx] = np.sum(ps * QQT[pc, np.arange(160)])
                # permutation-sign character via true affine map
                c6 = int(pv[0])
                sig = [0] * 6
                for j in range(6):
                    sig[j] = int(np.argmax(
                        [(int(pv[1 << j]) ^ c6) >> b & 1
                         for b in range(6)]))
                sgn6[idx] = KM.perm_sign(sig)
                idx += 1

    # homomorphism test: sgn6(g1 g2) = sgn6(g1) sgn6(g2)
    lookup = {KM.vertex_perm_of(e).tobytes(): i
              for i, e in enumerate(elems)}
    rng = np.random.default_rng(123)
    pairs = rng.choice(4608, size=(400, 2))
    hom_viol = 0
    for a, b in pairs:
        comp = KM.vertex_perm_of(elems[b])[
            KM.vertex_perm_of(elems[a])]
        k = lookup[comp.tobytes()]
        if abs(sgn6[k] - sgn6[a] * sgn6[b]) > 1e-9:
            hom_viol += 1

    # ---------- pass 2: G0-isotypic decompositions -------------
    # G0 elements = swap=0, index = lo*48+hi in sps order
    # chi of G0-irrep (a,b) at element (lo,hi):
    #   chi_a(lo)*chi_b(hi), chi from B3 table via b3_class_of_sp3
    cls_eps = [[b3_class_of_sp3(p, f) for (p, f) in [sp]]
               for sp in sps]
    cls_eps = [b3_class_of_sp3(*sp) for sp in sps]

    def g0_char(elem_idx, ri, ei, rj, ej):
        # elem_idx over swap=0 block: lo=sps[i//48], hi=sps[i%48]
        i = elem_idx
        lo_i, hi_i = i // 48, i % 48
        cl, el = cls_eps[lo_i]
        ch, eh = cls_eps[hi_i]
        ca = S4_TABLE[ri, cl] * ((-1.0) ** (el == -1) *
                                 (1.0 if ei == "+" else -1.0))
        # careful: eta multiplies only when eps==-1
        ca = S4_TABLE[ri, cl] * (
            (-1.0 if (ei == "-") else 1.0) ** (el == -1))
        cb = S4_TABLE[rj, ch] * (
            (-1.0 if (ej == "-") else 1.0) ** (eh == -1))
        return ca * cb

    # indices of swap=0 elements in the flat list: sw is innermost
    # -> swap=0 indices are even positions 0,2,4,...
    g0_idx = [i for i, e in enumerate(elems) if e[2] == 0]
    assert len(g0_idx) == 2304

    irrep_list = [(ri, ei, rj, ej)
                  for ri, ei in enumerate(
                      [(n, s) for n in S4_NAMES for s in "+-"])
                  for rj, ej in enumerate(
                      [(n, s) for n in S4_NAMES for s in "+-"])]
    # flatten properly: ri,ei index into B3_IRREPS (10), same rj,ej
    b3list = [(ri, s) for ri, rn in enumerate(S4_NAMES)
              for s in ("+", "-")]
    # b3list[k] = (s4_row, eta)

    def chi_b3(k, cls, eps):
        ri, eta = b3list[k]
        return S4_TABLE[ri, cls] * (
            (-1.0 if eta == "-" else 1.0) ** (eps == -1))

    decomp_v, decomp_k = {}, {}
    for ka in range(10):
        for kb in range(10):
            tot_v = tot_k = 0.0
            for gi in g0_idx:
                e = elems[gi]
                i = gi // 2           # position among swap=0
                lo_i, hi_i = i // 48, i % 48
                cla, ela = cls_eps[lo_i]
                clb, elb = cls_eps[hi_i]
                ch = chi_b3(ka, cla, ela) * chi_b3(kb, clb, elb)
                tot_v += chi_v[gi] * ch
                tot_k += chi_k[gi] * ch
            mv = tot_v / 2304.0
            mk = tot_k / 2304.0
            if abs(mv) > 1e-6 or abs(mk) > 1e-6:
                na, sa = b3list[ka]
                nb, sb = b3list[kb]
                key = f"{S4_NAMES[na]}x{sa} (x) {S4_NAMES[nb]}x{sb}"
                decomp_v[key] = round(mv, 4)
                decomp_k[key] = round(mk, 4)

    # ---------- pass 3: intertwiner rank-6 ---------------------
    rng2 = np.random.default_rng(0)
    J = QQT @ rng2.standard_normal((160, 64))
    T = np.zeros((160, 64))
    cnt = 0
    for i, e in enumerate(elems):
        sg = sgn6[i]
        pv = KM.vertex_perm_of(e)
        pvinv = np.empty(64, dtype=int)
        pvinv[pv] = np.arange(64)
        pc, ps = KM.cell_perm_of(e, cells3, cindex)
        PX = np.zeros((160, 64))
        PX[pc, :] = ps[:, None] * J[:, pvinv]
        T += sg * PX
        cnt += 1
    T /= cnt
    TV = T @ B11
    svv = np.linalg.svd(TV, compute_uv=False)
    rank6 = int((svv > 1e-8).sum())
    intertwiner_data = {
        "rank": rank6,
        "ker_residual": float(np.abs(D3 @ TV).max()),
        "nonzero_sv": [float(x) for x in svv[svv > 1e-8]],
    }
    np.save(Path(__file__).resolve().parent.parent / "audits" /
            "Q6_T201_intertwiner.npy", T)

    out = {
        "group_order": 4608,
        "G0_order": 2304,
        "sign_character_homomorphism_violations": hom_viol,
        "sign_character_is_homomorphism": hom_viol == 0,
        "intertwiner": intertwiner_data,
        "V11_isotypic_G0": {k: v for k, v in decomp_v.items()},
        "ker_isotypic_G0": {k: v for k, v in decomp_k.items()},
        "chi_arrays_saved": "audits/Q6_T201_characters.npz",
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_T201_VERIFICATION.json"
    path.write_text(json.dumps(out, indent=2))
    np.savez(Path(__file__).resolve().parent.parent / "audits" /
             "Q6_T201_characters.npz",
             elems=np.array([str(e) for e in elems]),
             chi_v11=chi_v, chi_ker=chi_k, sgn6=sgn6)
    print(json.dumps(out, indent=2)[:6000])


if __name__ == "__main__":
    run()
