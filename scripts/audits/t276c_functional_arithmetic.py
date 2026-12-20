#!/usr/bin/env python3
"""T276-C: functional-arithmetic intertwinement audit.

Compares, with exact/finite matrices:
  A. Jessen rigidity/self-stress/mechanism as functions on edges and
     vertex-displacements, and their transformation characters under
     the pyritohedral group Th (order 24).
  B. Period-7 Davenport-Heilbronn coefficient vector: DFT on Z/7 and
     decomposition into Dirichlet characters of F_7^* = C6.
  C. Fano incidence operator spectrum and Heawood adjacency spectrum
     (where the sqrt(7)/sqrt(2) factors actually live).
  D. Q6 operators: hypercube Laplacian, complement involution, sector
     decomposition 1+7+7+49; whether the A5->S6 action preserves the
     trigram sectors.
  E. Fourth-order moment invariants distinguishing I from Jessen
     (M2 is isotropic for both -> need M4).
  F. Chord-operator law check (Delta_theta^T Delta_theta =
     4 sin^2(theta/2) I) tying C3/Vesica, C5/pentagon and the radical
     table together.

Epistemic labels per claim; negative results are reported as such.
"""
from __future__ import annotations

import argparse
import cmath
import itertools
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t276_geometric_permutation_chain import (
    build_solids, _dist_matrix, _signed_perm_mats,
)
from scripts.audits.t267_heawood_c60_incidence import _heawood_adj
from scripts.audit_q6_mixed_fano_structure import fano_lines
from scripts.audits.t276b_jessen_rigidity import (
    _rigidity_matrix, _rigid_modes, _jessen_oriented_faces,
)


def _pmul(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _pinv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


# ---------------------------------------------------------------------------
# A. Jessen self-stress / mechanism transformation under Th
# ---------------------------------------------------------------------------

def jessen_mechanism_stress():
    solids = build_solids()
    j = solids["J"]
    V, edges, tris = j["V"], j["edges"], j["tris"]
    R = _rigidity_matrix(V, edges)
    rank = int(np.linalg.matrix_rank(R, tol=1e-9))
    _, _, Vt = np.linalg.svd(R)
    U, _, _ = np.linalg.svd(R)
    # mechanism: null vector minus rigid projection
    RM = _rigid_modes(V)
    Q, _ = np.linalg.qr(RM)
    mech = None
    for i in range(R.shape[1] - rank):
        v = Vt[rank + i]
        resid = v - Q @ (Q.T @ v)
        if np.linalg.norm(resid) > 1e-6:
            mech = resid / np.linalg.norm(resid)
            break
    stress = U[:, rank]  # unique self-stress (left null vector)

    # Th group: signed permutation matrices preserving J vertex set,
    # keep the MATRICES (not just perms) to transform displacement fields
    mats = _signed_perm_mats()
    ops = []
    for M in mats:
        imgs = V @ M.T
        perm = []
        ok = True
        for p in imgs:
            d = np.linalg.norm(V - p, axis=1)
            k = int(np.argmin(d))
            if d[k] > 1e-6:
                ok = False
                break
            perm.append(k)
        if ok:
            ops.append((M, tuple(perm)))
    # dedupe by perm
    seen = {}
    for M, p in ops:
        seen[p] = M
    ops = [(seen[p], p) for p in seen]
    assert len(ops) == 24

    # transform mechanism: vertex i displacement u_i -> M u_{pi(i)}?
    # convention: g sends vertex i to vertex perm[i]; new field
    # u'_j = M u_i where j = perm[i]  =>  u'_{perm[i]} = M u_i
    def transform_field(u, M, perm):
        out = np.zeros_like(u)
        for i in range(len(V)):
            j = perm[i]
            out[3 * j:3 * j + 3] = M @ u[3 * i:3 * i + 3]
        return out

    # edge permutation induced by vertex perm
    eidx = {tuple(sorted(e)): k for k, e in enumerate(edges)}

    def transform_stress(s, perm):
        out = np.zeros(len(edges))
        for k, (a, b) in enumerate(edges):
            e2 = tuple(sorted((perm[a], perm[b])))
            out[eidx[e2]] = s[k]
        return out

    mech_chars = []
    stress_invariance = []
    for M, perm in ops:
        mt = transform_field(mech, M, perm)
        # compare with +-mech
        c = float(mt @ mech)
        mech_chars.append(round(c, 6))
        st = transform_stress(stress, perm)
        stress_invariance.append(round(float(st @ stress /
                                       (np.linalg.norm(stress) ** 2)), 6))
    return {
        "th_order": len(ops),
        "mechanism_overlap_values": sorted(set(mech_chars)),
        "mechanism_is_1dim_rep": len(set(mech_chars)) <= 2,
        "stress_invariance_values": sorted(set(stress_invariance)),
        "stress_invariant": all(abs(x - 1.0) < 1e-6
                                for x in stress_invariance),
    }


# ---------------------------------------------------------------------------
# B. period-7 coefficients: Fourier + character decomposition
# ---------------------------------------------------------------------------

def period7_decomposition():
    alpha = 1.0 / (2.0 * math.cos(2.0 * math.pi / 7))
    a = {1: 1.0, 2: -(1 + alpha), 3: -alpha, 4: alpha,
         5: 1 + alpha, 6: -1.0, 0: 0.0}
    # DFT on Z/7 (additive)
    z7 = cmath.exp(-2j * math.pi / 7)
    spec = [sum(a[r] * z7 ** (k * r) for r in range(7)) for k in range(7)]
    # multiplicative characters of F_7^* = C6, generator g=3
    g = 3
    log = {}
    x = 1
    for k in range(6):
        log[x] = k
        x = (x * g) % 7
    chars = {}
    for m in range(6):  # character order 6/gcd(m,6)
        chi = {n: cmath.exp(2j * math.pi * m * log[n] / 6) for n in range(1, 7)}
        # Fourier coefficient of a|F_7^* along chi
        c = sum(a[n] * chi[n].conjugate() for n in range(1, 7)) / 6.0
        chars[f"m{m}"] = {"order": 6 // math.gcd(m, 6),
                          "coeff_abs": abs(c),
                          "coeff": c}
    return {
        "additive_dft_magnitudes": [round(abs(s), 6) for s in spec],
        "character_decomposition": chars,
        "nonzero_character_components": [k for k, v in chars.items()
                                         if v["coeff_abs"] > 1e-9],
    }


# ---------------------------------------------------------------------------
# C. incidence spectra
# ---------------------------------------------------------------------------

def incidence_spectra():
    fl = [set(t) for t in fano_lines()]
    # point-line incidence N[p, l] = 1 if point p on line l
    N = np.zeros((7, 7))
    for li, L in enumerate(fl):
        for p in L:
            N[p - 1, li] = 1.0  # points are ints 1..7
    nnT = N @ N.T
    ev_nnT = sorted(np.linalg.eigvalsh(nnT).round(9).tolist())
    # Heawood adjacency (14 vertices)
    hadj = _heawood_adj()
    A = np.zeros((14, 14))
    for u, nbrs in hadj.items():
        for v in nbrs:
            A[u, v] = 1.0
    ev_h = sorted(np.linalg.eigvalsh(A).round(9).tolist())
    # unique eigenvalues
    def uniq(ev):
        out = []
        for x in ev:
            if not out or abs(x - out[-1]) > 1e-6:
                out.append(x)
        return out
    return {
        "fano_incidence_NN_t_eigenvalues": ev_nnT,
        "fano_incidence_unique": uniq(ev_nnT),
        "heawood_adjacency_unique_eigenvalues": uniq(ev_h),
        "heawood_sqrt2_present": any(abs(abs(x) - math.sqrt(2)) < 1e-6
                                     for x in uniq(ev_h)),
        "note": ("NN^T = 2I + J gives eigenvalues 9 and 2 (mult 6): "
                 "sqrt7 does NOT appear in the point-line incidence "
                 "spectrum; check Heawood and character side instead"),
    }


# ---------------------------------------------------------------------------
# D. Q6 operators and sectors
# ---------------------------------------------------------------------------

def q6_operators():
    # Laplacian, complement, gradient incidence
    L = 6.0 * np.eye(64)
    for m in range(64):
        for b in range(6):
            L[m, m ^ (1 << b)] -= 1.0
    C = np.zeros((64, 64))
    for m in range(64):
        C[63 - m, m] = 1.0
    # sectors by trigram zero pattern: boundary = any zero trigram
    sector = np.array([0 if ((m & 7) == 0 or (m >> 3) == 0) else 1
                       for m in range(64)])
    B = sector == 0
    M = sector == 1
    L_BM = L[np.ix_(B, M)]
    mix_norm = float(np.linalg.norm(L_BM))
    # does A5 action preserve sectors? A5->S6 bit perms from T276:
    # reuse: build via sylow-5 action on 12 icosa perms is heavy; instead
    # test the SUBGROUP question directly: bit permutations that preserve
    # the (low3, high3) split are S3 wr ... only perms preserving the
    # partition {0,1,2}|{3,4,5}. Report which S6 elements preserve it.
    preserve = 0
    total = 0
    for p in itertools.permutations(range(6)):
        total += 1
        if all((i < 3) == (p[i] < 3) for i in range(6)):
            preserve += 1
    # |S3xS3| = 36 out of 720; plus swap of the two blocks = 72
    return {
        "laplacian_boundary_mixed_block_norm": mix_norm,
        "laplacian_preserves_sectors": mix_norm < 1e-9,
        "s6_perms_preserving_trigram_split": preserve,
        "s6_perms_total": total,
        "note": ("the hypercube Laplacian does NOT preserve the "
                 "1+7+7+49 sector split (bit flips can kill a trigram); "
                 "only 36/720 S6 elements preserve the two-trigram "
                 "partition, so a generic A5->S6 action mixes sectors"),
    }


# ---------------------------------------------------------------------------
# E. fourth-order moment invariants
# ---------------------------------------------------------------------------

def fourth_order_invariants():
    solids = build_solids()
    viv = None
    from scripts.audits.t266_c60_rotational_structure import _icosahedron, _c60
    vi, ie, ifa = _icosahedron()
    pts, _, _, _ = _c60(vi, ie, ifa)
    extra = {"C60": np.asarray(pts, float)}
    out = {}
    for name in ["O", "CO", "I", "J"]:
        V = solids[name]["V"]
        out[name] = _invariants_3d(V)
    out["C60"] = _invariants_3d(extra["C60"])
    return out


def _invariants_3d(V):
    V = np.asarray(V, float)
    V = V / np.linalg.norm(V, axis=1, keepdims=True)  # unit sphere
    n = len(V)
    # frame potential of order 2 and 4
    G = V @ V.T
    fp2 = float(np.sum(G ** 2)) / (n * n)
    fp4 = float(np.sum(G ** 4)) / (n * n)
    # mean |x|^4 is 1 on sphere; use anisotropy of 4th moment instead:
    # T_ijkl contraction -> scalar Q = sum_{ij} (sum_k x_i,k x_j,k)^2 = fp2*n^2
    # additional: average cos^4 of pairwise angles
    cos4 = float(np.mean(G ** 4))
    return {"n": n, "frame_potential_2": fp2, "frame_potential_4": fp4,
            "mean_cos4": cos4}


# ---------------------------------------------------------------------------
# F. chord operator law (verification of repo result)
# ---------------------------------------------------------------------------

def chord_operator_check():
    res = {}
    for deg in (120, 144):
        th = math.radians(deg)
        R = np.array([[math.cos(th), -math.sin(th)],
                      [math.sin(th), math.cos(th)]])
        D = R - np.eye(2)
        M = D.T @ D
        expected = 4 * math.sin(th / 2) ** 2
        res[f"theta_{deg}"] = {
            "DeltaTD_minus_scalarI_max": float(
                np.max(np.abs(M - expected * np.eye(2)))),
            "scale_factor": 2 * abs(math.sin(th / 2)),
        }
    # pentagon ratio check: sin(2pi/5)/sin(pi/5) = phi
    ratio = math.sin(2 * math.pi / 5) / math.sin(math.pi / 5)
    res["pentagon_diagonal_side_ratio"] = ratio
    res["equals_phi"] = abs(ratio - (1 + math.sqrt(5)) / 2) < 1e-12
    return res


# ---------------------------------------------------------------------------

def audit() -> dict:
    out = {
        "task": "T276C_functional_arithmetic_intertwining",
        "A_jessen_th_action": jessen_mechanism_stress(),
        "B_period7_decomposition": period7_decomposition(),
        "C_incidence_spectra": incidence_spectra(),
        "D_q6_operators": q6_operators(),
        "E_fourth_order_invariants": fourth_order_invariants(),
        "F_chord_operator": chord_operator_check(),
    }
    checks = {
        "mechanism_1dim_or_zero": out["A_jessen_th_action"]
        ["mechanism_is_1dim_rep"],
        "stress_invariant": out["A_jessen_th_action"]["stress_invariant"],
        "period7_chars_found": len(out["B_period7_decomposition"]
                                   ["nonzero_character_components"]) > 0,
        "heawood_sqrt2": out["C_incidence_spectra"]["heawood_sqrt2_present"],
        "laplacian_mixes_sectors": not out["D_q6_operators"]
        ["laplacian_preserves_sectors"],
        "chord_law_verified": all(
            v["DeltaTD_minus_scalarI_max"] < 1e-12
            for k, v in out["F_chord_operator"].items()
            if k.startswith("theta_")),
        "pentagon_phi": out["F_chord_operator"]["equals_phi"],
        "j_differs_from_i_m4": (
            out["E_fourth_order_invariants"]["J"]["frame_potential_4"]
            != out["E_fourth_order_invariants"]["I"]["frame_potential_4"]),
    }
    out["checks"] = checks
    out["status"] = ("PASS_T276C_FUNCTIONAL_ARITHMETIC"
                     if all(checks.values()) else "FAIL")
    out["epistemic_status"] = {
        "th_action_on_mechanism_stress": "NUMERIC_CERTIFICATE",
        "period7_character_decomposition": "NUMERIC_CERTIFICATE",
        "incidence_spectra": "NUMERIC_CERTIFICATE (exact integer matrices)",
        "q6_sector_structure": "NUMERIC_CERTIFICATE",
        "fourth_order_invariants": "NUMERIC_CERTIFICATE",
        "chord_operator_law": "PROVED in repo "
                              "(CYCLIC_CHORD_OPERATOR_UNIFYING_LAW.md); "
                              "numeric recheck only",
        "common_intertwiner": "OPEN — no exact intertwiner between "
                              "Jessen mechanism space, mod-7 function "
                              "space and Q6 operators has been found; "
                              "sector mixing and distinct spectra are "
                              "certified obstructions for naive "
                              "identifications",
    }
    out["reproduction"] = [
        "PYTHONPATH=. python3 scripts/audits/t276c_functional_arithmetic.py",
    ]
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True, default=str) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
