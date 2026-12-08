#!/usr/bin/env python3
"""T212: torus quotient T^6 = I^6/(opposite faces) -- three
separated levels.

LEVEL 1 (cubical): orbit cell complex of I^6 under the
(Z2)^6 coordinate-flip group.  Orbits of k-cells are
indexed by free-axis sets S subset {0..5}, |S|=k ->
C(6,k) cells.  Boundary: each facet pair cancels -> all
boundary matrices ZERO -> H_k = C(6,k), cohomology =
exterior algebra Lambda* R^6.  Verified numerically.

LEVEL 2 (classical Lefschetz): H*(T^6)=Lambda*(a1..a6).
omega = a1a2 + a3a4 + a5a6 (Kahler form of T^6 as
complex 3-torus).  L^m = cup omega^m : H^k -> H^{k+2m};
verify hard Lefschetz ranks L^{3-k}: H^k -> H^{6-k}.

LEVEL 3 (Adiprasito / symmetry): G0=(B3xB3)Z2 acts on
T^6 by signed permutations of the 6 circle factors
(flips descend to translations).  H^1 = R^6_std carries
the defining rep; chi_{Lambda^k R^6} computed per element;
multiplicities against stored T201 characters
(chi_v11, chi_ker, sgn6) via class-sum inner product.
Face-ring (Adiprasito Thm 9.2) level documented as open.

Outputs audits/Q6_T212_TORUS.json
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scripts.audit_q6_cell_hodge as CH
import scripts.audit_q6_kernel_mixed as KM

ROOT = Path(__file__).resolve().parent.parent


# ---------- LEVEL 1: orbit complex ----------

def torus_cells():
    """Cells of minimal CW structure of T^6: subsets S of
    {0..5}, |S|=k -> C(6,k) cells per degree."""
    cells = {k: [tuple(s) for s in itertools.combinations(
        range(6), k)] for k in range(7)}
    return cells


def orbit_complex_check():
    """Verify: the quotient of the cubical boundary by the
    flip group gives ZERO boundary.  Direct check: for each
    orbit k-cell S, its two facets along axis a in S land
    in the same orbit (S\\{a}) with opposite cubical signs
    -> cancel.  We verify by constructing the orbit boundary
    from the ambient B_{k} and summing orbit contributions."""
    faces = CH.faces_by_dim(6)
    cells = torus_cells()
    # map each ambient k-cell to its orbit key S (sorted free
    # axes) -- orbit determined by S alone
    def orbit_key(cell):
        S, f = cell
        return tuple(sorted(S))
    ok = True
    maxres = 0.0
    for k in range(1, 7):
        B = CH.boundary_matrix(k, faces)   # ambient
        # orbit boundary matrix: rows = orbits(k-1), cols =
        # orbits(k); entry = sum of ambient incidences over
        # all ambient cells in each orbit pair
        orow = {c: i for i, c in enumerate(cells[k - 1])}
        ocol = {c: i for i, c in enumerate(cells[k])}
        OB = np.zeros((len(cells[k - 1]), len(cells[k])))
        for j, c in enumerate(faces[k]):
            colsum = {}
            for r in np.nonzero(np.abs(B[:, j]) > 1e-12)[0]:
                ok_ = orbit_key(faces[k - 1][r])
                colsum[ok_] = colsum.get(ok_, 0.0) + B[r, j]
            for ok_, v in colsum.items():
                OB[orow[ok_], ocol[orbit_key(c)]] += v
        maxres = max(maxres, float(np.abs(OB).max()))
        if np.abs(OB).max() > 1e-9:
            ok = False
    return {"all_boundaries_zero": bool(ok),
            "max_orbit_boundary_entry": maxres,
            "cell_counts": {str(k): len(cells[k])
                            for k in cells}}


# ---------- LEVEL 2: exterior algebra + Lefschetz ----------

def exterior_basis():
    return {k: list(itertools.combinations(range(6), k))
            for k in range(7)}


def wedge(A, B):
    """A,B frozensets/bitmasks of basis indices; return
    (sign, union) or None if overlap."""
    if A & B:
        return None
    # sign = (-1)^{#{(i,j): i<j, i in B, j in A}}
    inv = sum(1 for i in B for j in A if i < j)
    return ((-1) ** (inv % 2), A | B)


def lefschetz_ranks():
    basis = exterior_basis()
    idx = {k: {s: i for i, s in enumerate(basis[k])}
           for k in basis}
    # omega = a0a1 + a2a3 + a4a5  (pairs within each Q3?  use
    # consecutive pairing; also test sector pairing a0a3+..)
    def omega_pairs(pairing):
        om = []
        for a, b in pairing:
            om.append((frozenset((a, b)), 1.0))
        return om
    pairings = {
        "consecutive": [(0, 1), (2, 3), (4, 5)],
        "sector": [(0, 3), (1, 4), (2, 5)],
        "mixed": [(0, 4), (1, 5), (2, 3)],
    }
    out = {}
    for name, pairs in pairings.items():
        om = omega_pairs(pairs)
        maps = {}
        for k in range(4):          # L: H^k -> H^{k+2}
            # L(h) = omega cup h ; compute rank on basis
            rows = []
            target = k + 2
            for h in basis[k]:
                hf = frozenset(h)
                vec = np.zeros(len(basis[target]))
                for (os_, s) in om:
                    w = wedge(os_, hf)
                    if w is not None:
                        sg, un = w
                        vec[idx[target][tuple(sorted(un))]] += \
                            s * sg
                rows.append(vec)
            M = np.array(rows).T       # target x source
            # rank of L as map H^k->H^{k+2}
            r = int(np.linalg.matrix_rank(M)) if M.size \
                else 0
            maps[str(k)] = {
                "dim_src": len(basis[k]),
                "dim_tgt": len(basis[target]),
                "rank_L": r,
                "injective": bool(r == len(basis[k])),
                "surjective": bool(r == len(basis[target])),
            }
        # L^2 and L^3 compositions for the middle degrees
        def cup_vec(vec_k, vec_k2):
            pass
        out[name] = maps
    # hard Lefschetz check for 'consecutive': need L^m ranks
    # L^{3-k}: H^k -> H^{6-k}: compute iterates
    hl = {}
    pairs = pairings["consecutive"]
    om = omega_pairs(pairs)
    for k in range(4):
        # apply L (3-k) times symbolically via matrix reps
        # build L_k matrix target x source for each step
        def Lmat(kk):
            tgt = kk + 2
            M = np.zeros((len(basis[tgt]), len(basis[kk])))
            for j, h in enumerate(basis[kk]):
                hf = frozenset(h)
                for (os_, s) in om:
                    w = wedge(os_, hf)
                    if w is not None:
                        sg, un = w
                        M[idx[tgt][tuple(sorted(un))], j] += \
                            s * sg
            return M
        # iterate from k to 6-k
        Mtot = None
        cur = k
        steps = 3 - k
        # represent current space basis dims
        for _ in range(steps):
            Lm = Lmat(cur)
            Mtot = Lm if Mtot is None else Lm @ Mtot
            cur += 2
        r = int(np.linalg.matrix_rank(Mtot)) if Mtot is not None \
            else len(basis[k])
        hl[str(k)] = {
            "L_power": steps,
            "dim_src": len(basis[k]),
            "dim_tgt": len(basis[6 - k]),
            "rank": r,
            "iso": bool(r == len(basis[k])
                         == len(basis[6 - k]))}
    return {"L_maps_consecutive_sector_mixed": out,
            "hard_lefschetz_consecutive": hl}


# ---------- LEVEL 3: G0 characters on H* ----------

def sp6_matrix(elem):
    """6x6 signed permutation matrix of the torus factor
    action: lo acts on axes 0-2, hi on 3-5, swap exchanges
    the two blocks.  Flips act as translations on T^6 but
    on H^1 (translation-invariant forms) they act trivially;
    the linear part is the permutation."""
    lo, hi, swap = elem
    # axis permutation: build mapping old axis -> new axis
    # lo=(perm,flips): bit i of output = bit perm[i] of input
    # ^ flip_i  => axis perm[i] maps to position i.
    M = np.zeros((6, 6))
    blocks = [(0, lo), (3, hi)]
    if swap:
        blocks = [(3, lo), (0, hi)]
    for base, (perm, flips) in blocks:
        for i in range(3):
            src = base + perm[i]
            dst = base + i
            M[dst, src] = 1.0 if not flips[i] else -1.0
    return M


def chi_exterior(elem, k):
    """Trace of Lambda^k M for signed permutation M:
    e_k of eigenvalues; compute via char poly coeffs."""
    M = sp6_matrix(elem)
    # eigenvalues of signed permutation: product over cycles
    # sign*root; easier: trace on Lambda^k = e_k(eig).
    # Use: trace(Lambda^k M) = coeff relation via det(I+tM):
    # det(I+tM)=sum_k t^k tr(Lambda^k M)?? Actually
    # det(I - tM) = sum (-1)^k tr(Lambda^k M) t^k... check sign:
    # det(I+tM)=prod(1+t lam_i)=sum e_k t^k = sum tr(Lam^k)t^k
    coeffs = np.poly(M)          # det(tI - M): signs flipped
    # tr(Lambda^k M) = e_k(lam) = (-1)^k * coeff of t^{6-k}
    # in det(tI-M) = prod(t-lam).  e_k = (-1)^k a_{6-k} where
    # a_j coeff of t^j.
    p = np.poly(M)               # highest first
    # p[j] = coeff of t^{6-j}
    res = []
    for kk in range(7):
        # e_kk = (-1)^kk * p[6-kk]
        res.append(((-1) ** kk) * p[6 - kk])
    return res[k]


def symmetry_analysis():
    d = np.load(ROOT / "audits/Q6_T201_characters.npz",
                allow_pickle=True)
    chi_v11 = d["chi_v11"].astype(float)
    chi_ker = d["chi_ker"].astype(float)
    sgn6 = d["sgn6"].astype(float)
    elems = list(KM.gen_group())
    assert len(elems) == len(chi_v11) == 4608
    G = len(elems)
    # chi of Lambda^k R^6 per element
    out = {}
    targets = {"chi_v11": chi_v11, "chi_ker": chi_ker,
               "sgn6": sgn6}
    for k in range(7):
        chi_k = np.array([chi_exterior(e, k)
                          for e in elems])
        mults = {}
        for name, ch in targets.items():
            # multiplicity = (1/|G|) sum chi_k * conj(ch)
            # characters real here
            m = float(np.sum(chi_k * ch)) / G
            mults[name] = round(m, 6)
        # self-check: sum |chi|^2/|G| should be integer =
        # number of irreps in Lambda^k counted w/ mult
        out[str(k)] = {
            "dim": int(round(chi_k[0].real)) if k == 0 else
            int(round(__import__("math").comb(6, k))),
            "trace_identity_check": float(
                np.sum(np.abs(chi_k) ** 2)) / G,
            "multiplicities_vs_T201": mults,
        }
    return out


def run():
    out = {}
    out["level1_orbit_complex"] = orbit_complex_check()
    out["level2_lefschetz"] = lefschetz_ranks()
    out["level3_symmetry"] = symmetry_analysis()
    out["level3_note"] = (
        "Adiprasito face-ring level (Thm 9.2, biased "
        "Poincare duality on triangulated T^6) NOT built -- "
        "requires triangulation + Artinian reduction; "
        "documented as open.  chi products are formal "
        "characters; multiplicities rounded to 6 decimals.")
    path = ROOT / "audits/Q6_T212_TORUS.json"
    path.write_text(json.dumps(out, indent=2, default=float))
    print(json.dumps(out, indent=2, default=float)[:6000])


if __name__ == "__main__":
    run()
