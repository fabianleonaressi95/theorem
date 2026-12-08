#!/usr/bin/env python3
"""T199: effective symmetry group of the Q6 carrier vs the
coordinate decomposition 1+7+7+49.

The rep x sign splitting is a COORDINATE choice.  This audit
determines the actual isometry group of the embedded point set X
and tests whether the ANOVA sectors are symmetry-adapted.

Steps:
  1. All 48 signed permutation matrices (B3 = S4 x Z2): which
     preserve X?
  2. EXACT isometry group via congruent triangles + Kabsch --
     proves maximality instead of assuming B3.
  3. Orbits on the 64 vertices.
  4. ANOVA sector invariance test (rep-only functions).
  5. Permutation character decomposed into B3 = S4 x Z2 irreps.

Outputs audits/Q6_SYMMETRY_REP.json.
"""
from __future__ import annotations

import itertools
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_q6_discrete_cartan as DC


def signed_permutations():
    mats = []
    for perm in itertools.permutations(range(3)):
        P = np.zeros((3, 3))
        for i, j in enumerate(perm):
            P[i, j] = 1.0
        for signs in itertools.product((1.0, -1.0), repeat=3):
            mats.append(P @ np.diag(signs))
    return np.asarray(mats)


def preserves_X(M, X, tol=1e-9):
    Y = (M @ X.T).T
    return all(np.min(np.linalg.norm(X - y, axis=1)) < tol
               for y in Y)


def kabsch_both(P, Q):
    """Both isometries (proper + improper) mapping P->Q.

    P,Q are (3,3) with points as ROWS.  M = sum p_i q_i^T; the
    orthogonal Procrustes solution is R = V diag(1,1,+-1) U^T with
    M = U S V^T (numpy Vt = V^T)."""
    Pc = P - P.mean(0)
    Qc = Q - Q.mean(0)
    U, _, Vt = np.linalg.svd(Pc.T @ Qc)
    base = Vt.T @ U.T
    d = np.sign(np.linalg.det(base)) or 1.0
    out = []
    for sgn in (d, -d):
        Dm = np.diag([1.0, 1.0, sgn])
        R = Vt.T @ Dm @ U.T
        t = Q.mean(0) - R @ P.mean(0)
        out.append((R, t))
    return out


def exact_isometry_group(X):
    n = len(X)
    D = np.linalg.norm(X[:, None, :] - X[None, :, :], axis=2)
    v0, v1, v2 = 0, 1, 5
    d01, d02, d12 = D[v0, v1], D[v0, v2], D[v1, v2]
    group, seen = [], set()
    for w0 in range(n):
        for w1 in range(n):
            if abs(D[w0, w1] - d01) > 1e-8:
                continue
            for w2 in range(n):
                if abs(D[w0, w2] - d02) > 1e-8 or \
                        abs(D[w1, w2] - d12) > 1e-8:
                    continue
                for R, t in kabsch_both(X[[v0, v1, v2]],
                                        X[[w0, w1, w2]]):
                    Y = (R @ X.T).T + t
                    if all(np.min(np.linalg.norm(X - y, axis=1))
                           < 1e-6 for y in Y):
                        key = (tuple(np.round(R, 7).ravel()),
                               tuple(np.round(t, 7)))
                        if key not in seen:
                            seen.add(key)
                            group.append((R, t))
    return group


def vertex_perm(M, X):
    Y = (M @ X.T).T
    return np.array([int(np.argmin(np.linalg.norm(X - y, axis=1)))
                     for y in Y])


def s4_class_of_rotation(R, base):
    perm = []
    for i in range(4):
        v = R @ base[i]
        for j in range(4):
            if np.allclose(v, base[j], atol=1e-8) or \
                    np.allclose(v, -base[j], atol=1e-8):
                perm.append(j)
                break
    visited, cycles = [False] * 4, []
    for i in range(4):
        if not visited[i]:
            j, c = i, 0
            while not visited[j]:
                visited[j] = True
                j = perm[j]
                c += 1
            cycles.append(c)
    ct = tuple(sorted(cycles, reverse=True))
    return {(1, 1, 1, 1): 0, (2, 1, 1): 1, (2, 2): 2,
            (3, 1): 3, (4,): 4}.get(ct, -1)


def run():
    X, _ = DC.reconstruct_seed()
    B3 = signed_permutations()
    keep = [M for M in B3 if preserves_X(M, X)]

    group = exact_isometry_group(X)
    g_set = {tuple(np.round(R, 7).ravel()) for R, t in group}
    b3_set = {tuple(np.round(M, 7).ravel()) for M in B3}
    extra = g_set - b3_set
    missing = b3_set - g_set

    perms = [vertex_perm(M, X) for M in keep]
    perms_all = perms

    # orbits
    seen_v = np.zeros(64, bool)
    orbits = []
    for v in range(64):
        if seen_v[v]:
            continue
        orb, stack = set(), [v]
        while stack:
            u = stack.pop()
            if u in orb:
                continue
            orb.add(u)
            seen_v[u] = True
            for p in perms:
                stack.append(int(p[u]))
        orbits.append(sorted(orb))
    orbit_info = [{"size": len(o),
                   "shells": sorted(set(i // 8 for i in o))}
                  for o in orbits]

    # ANOVA sector invariance: test each of the 4 sector subspaces.
    # V00 = constants; V10 = rep-only (const on sign fibers);
    # V01 = sign-only (const on rep fibers); V11 = mixed residual.
    rep = np.repeat(np.arange(8), 8)
    sign = np.tile(np.arange(8), 8)

    def sector_of(f):
        """Return which sectors a function has support in."""
        C = f.reshape(8, 8)
        rm, cm = C.mean(1, keepdims=True), C.mean(0, keepdims=True)
        gm = C.mean()
        has00 = abs(gm) > 1e-9
        has10 = np.abs(rm - gm).max() > 1e-9
        has01 = np.abs(cm - gm).max() > 1e-9
        has11 = np.abs(C - rm - cm + gm).max() > 1e-9
        return has00, has10, has01, has11

    # test basis functions for each sector
    tests = {
        "V10_rep_only": [float(k == 1) for k in rep],
        "V01_sign_only": [float(s == 1) for s in sign],
        "V11_mixed": None,  # filled below with pure sector-3 function
        "V10b_rep_only": [float(k == 4) for k in rep],
    }
    # pure mixed-sector function: product of centered rep and sign
    # indicators -> only ANOVA sector 3 nonzero
    kr = (rep == 1).astype(float) - (rep == 1).mean()
    ks = (sign == 1).astype(float) - (sign == 1).mean()
    tests["V11_mixed"] = (kr * ks).tolist()
    anova_res = {}
    for name, fv in tests.items():
        f0 = np.asarray(fv)
        own = {i for i, h in enumerate(sector_of(f0)) if h}
        bad = 0
        for p in perms:
            s = {i for i, h in enumerate(sector_of(f0[p])) if h}
            if not s <= own:
                bad += 1
        anova_res[name] = {
            "own_sectors": sorted(own),
            "elements_adding_foreign_sector": bad,
            "invariant": bad == 0}

    # class structure: S4 class x eps
    base = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1],
                     [-1, -1, 1]], dtype=float) / np.sqrt(3.0)
    class_elems = defaultdict(list)
    for i, M in enumerate(keep):
        det = np.linalg.det(M)
        eps = 1 if det > 0 else -1
        R = M if det > 0 else -M
        cls = s4_class_of_rotation(R, base)
        class_elems[(cls, eps)].append(i)

    s4_table = np.array([
        [1, 1, 1, 1, 1],
        [1, -1, 1, 1, -1],
        [2, 0, 2, -1, 0],
        [3, 1, -1, 0, -1],
        [3, -1, -1, 0, 1],
    ], dtype=float)
    s4_names = ["1", "1'", "2", "3", "3'"]

    decomp = {}
    for ri, rname in enumerate(s4_names):
        for eta_name, eta_val in (("+", 1.0), ("-", -1.0)):
            total = 0.0
            for (cls, eps), idxs in class_elems.items():
                chi_p = float(np.sum(perms_all[idxs[0]]
                                     == np.arange(64)))
                chi_irr = s4_table[ri, cls] * (
                    eta_val if eps == -1 else 1.0)
                total += len(idxs) * chi_p * chi_irr
            decomp[f"{rname}x{eta_name}"] = total / len(keep)
    nonzero = {k: round(v, 6) for k, v in decomp.items()
               if abs(v) > 1e-6}

    out = {
        "B3_candidates_preserved": len(keep),
        "exact_isometry_group_order": len(group),
        "extra_isometries_beyond_B3": len(extra),
        "missing_B3_elements": len(missing),
        "group_equals_B3_order48": bool(
            len(extra) == 0 and len(missing) == 0
            and len(group) == 48),
        "orbits": orbit_info,
        "num_orbits": len(orbits),
        "anova": anova_res,
        "class_sizes": {f"cls{c}_eps{e}": len(i)
                        for (c, e), i in class_elems.items()},
        "perm_character_by_class": {
            f"cls{cls}_eps{eps}": float(np.sum(
                perms_all[idxs[0]] == np.arange(64)))
            for (cls, eps), idxs in class_elems.items()},
        "irrep_decomposition": nonzero,
        # sum of m_rho * dim(rho): should equal 64
        "decomp_dim_check": sum(
            v * {"1": 1, "1'": 1, "2": 2, "3": 3, "3'": 3}[
                k.split("x")[0]] for k, v in nonzero.items()),
        "note_49": "B3=S4xZ2 has NO 7-dim irrep (dims 1,1,2,3,3 "
                   "x +/-): the 1+7+7+49 sectors cannot be "
                   "isotypic components of the isometry group",
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_SYMMETRY_REP.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:8000])


if __name__ == "__main__":
    run()
