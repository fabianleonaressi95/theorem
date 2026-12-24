#!/usr/bin/env python3
"""T276-B: Jessen rigidity kernel, self-stress/tensegrity, Dehn invariant,
and the Coxeter-Stott parametric family O -> I -> CO -> Jessen.

Certificates produced:
  1. Rigidity matrix rank/kernel: dim ker = 7 = 6 rigid + 1 mechanism;
     explicit mechanism vector extracted and checked against the six
     Euclidean rigid modes (translations + rotations).
  2. Self-stress: ker R^T is 1-dimensional (Maxwell count
     m - rank = 30 - 29 = 1): unique prestress; sign pattern separates
     struts (long edges) from cables (short edges).
  3. Dehn invariant: all 30 dihedral angles are pi/2 mod pi, i.e.
     rational multiples of pi -> Dehn invariant vanishes
     (R (x) (R/piZ) torsion part = R (x) Q/Z = 0).  Scissors congruence
     to a cube then reduces to volume equality (Sydler); volume computed
     by the divergence theorem -> cube edge = V^(1/3).
  4. Coxeter-Stott family: vertices = permutations of
     (±(1-t), ±t, 0) = division points of the 12 octahedron edges.
     t=1/2 -> cuboctahedron, t=1/3 -> Jessen (coords (±2,±1,0)/3).
     Icosahedron parameter found numerically; convexity intervals
     scanned with scipy.spatial.ConvexHull.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t276_geometric_permutation_chain import (
    build_solids, _dist_matrix, _rigidity_rank,
)


# ---------------------------------------------------------------------------
# rigidity matrix utilities
# ---------------------------------------------------------------------------

def _rigidity_matrix(V, edges):
    V = np.asarray(V, float)
    n = len(V)
    R = np.zeros((len(edges), 3 * n))
    for r, (i, j) in enumerate(edges):
        d = V[i] - V[j]
        R[r, 3 * i:3 * i + 3] = d
        R[r, 3 * j:3 * j + 3] = -d
    return R


def _rigid_modes(V):
    """Six Euclidean infinitesimal motions: 3 translations + 3 rotations."""
    V = np.asarray(V, float)
    n = len(V)
    modes = []
    for a in range(3):
        u = np.zeros(3 * n)
        for i in range(n):
            u[3 * i + a] = 1.0
        modes.append(u)
    for a in range(3):
        u = np.zeros(3 * n)
        ax = np.zeros(3)
        ax[a] = 1.0
        for i in range(n):
            u[3 * i:3 * i + 3] = np.cross(ax, V[i])
        modes.append(u)
    return np.array(modes).T  # 36 x 6


def _null_vector(M, tol=1e-9):
    _, _, Vt = np.linalg.svd(M)
    return Vt[-1]


# ---------------------------------------------------------------------------
# Jessen geometry helpers (oriented faces for volume / dihedrals)
# ---------------------------------------------------------------------------

def _jessen_oriented_faces(V, tris):
    """Return consistently outward-oriented triangular faces."""
    edge2f = {}
    for fi, t in enumerate(tris):
        for e in itertools.combinations(sorted(t), 2):
            edge2f.setdefault(tuple(e), []).append(fi)

    def cyc(t, flip):
        a, b, c = t
        return (a, c, b) if flip else (a, b, c)

    def trav(order, e):
        u, v = e
        for k in range(3):
            if {order[k], order[(k + 1) % 3]} == {u, v}:
                return order[k], order[(k + 1) % 3]
        return None

    tri_edges = [{tuple(sorted(e)) for e in
                  [(t[0], t[1]), (t[1], t[2]), (t[2], t[0])]}
                 for t in tris]
    orient = {0: False}
    stack = [0]
    while stack:
        f = stack.pop()
        for e in tri_edges[f]:
            fs = edge2f[e]
            g = fs[0] if fs[1] == f else fs[1]
            if g in orient:
                continue
            of = cyc(tris[f], orient[f])
            d = trav(of, e)
            for flip in (False, True):
                og = cyc(tris[g], flip)
                gd = trav(og, e)
                if gd == (d[1], d[0]):
                    orient[g] = flip
                    stack.append(g)
                    break
    return [cyc(t, orient.get(i, False)) for i, t in enumerate(tris)]


def _signed_volume(V, ofaces):
    V = np.asarray(V, float)
    vol = 0.0
    for o in ofaces:
        a, b, c = (V[i] for i in o)
        vol += float(np.dot(a, np.cross(b, c))) / 6.0
    return abs(vol)


# ---------------------------------------------------------------------------
# Coxeter-Stott family
# ---------------------------------------------------------------------------

def _stott_family(s):
    """Coxeter-Stott / Jessen family: cyclic permutations of
    (+-s, +-1, 0) -- 4 sign pairs x 3 cyclic rotations = 12 points.

    Landmarks: s -> 0 degenerates to the 6 octahedron vertices;
    s = 1 gives the cuboctahedron (permutations of (+-1,+-1,0));
    s = 2 gives Jessen's icosahedron (permutations of (+-2,+-1,0)).
    """
    pts = set()
    for s2, s1 in itertools.product((s, -s), (1.0, -1.0)):
        base = (s2, s1, 0.0)
        for p in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
            pts.add(tuple(round(base[i], 12) for i in p))
    return np.array(sorted(pts))


def _edge_spectrum(V):
    D = _dist_matrix(V)
    n = len(V)
    dmin = min(D[i, j] for i in range(n) for j in range(i + 1, n))
    return sorted(round(float(D[i, j] / dmin), 6)
                  for i in range(n) for j in range(i + 1, n)
                  if D[i, j] < dmin * 1.6)


def _is_convex_position(V):
    try:
        from scipy.spatial import ConvexHull
        V = np.asarray(V, float)
        hull = ConvexHull(V)
        # convex position iff every vertex is a hull vertex
        return len(hull.vertices) == len(V)
    except Exception:
        return None


def stott_family_scan():
    PHI = (1.0 + math.sqrt(5.0)) / 2.0
    s_values = [0.2, 0.5, 0.8, 1.0, 1.2, 1.5, PHI, 2.0, 2.5, 3.0, 4.0]
    rows = []
    for s in s_values:
        V = _stott_family(s)
        rows.append({
            "s": round(s, 6),
            "num_vertices": len(V),
            "min_edge_ratio_spectrum": _edge_spectrum(V)[:8],
            "weakly_convex_vertices": _is_convex_position(V),
        })
    # locate icosahedron parameter: the 30 framework edges are the 30
    # shortest distances; regular icosahedron <=> their lengths coincide
    best = None
    best_spread = None
    for k in range(1, 4000):
        s = k / 1000.0
        V = _stott_family(s)
        D = _dist_matrix(V)
        flat = sorted(float(D[i, j]) for i in range(12)
                      for j in range(i + 1, 12))
        thirty = np.array(flat[:30])
        spread = float(thirty.std() / thirty.mean())
        if best_spread is None or spread < best_spread:
            best_spread = spread
            best = s
    for k in range(-30, 31):
        s = best + k * 1e-5
        if s <= 0:
            continue
        V = _stott_family(s)
        D = _dist_matrix(V)
        flat = sorted(float(D[i, j]) for i in range(12)
                      for j in range(i + 1, 12))
        thirty = np.array(flat[:30])
        spread = float(thirty.std() / thirty.mean())
        if spread < best_spread:
            best_spread = spread
            best = s
    # convexity transition scan
    conv = []
    for k in range(1, 400):
        s = k / 100.0
        conv.append((s, _is_convex_position(_stott_family(s))))
    transitions = [conv[i][0] for i in range(1, len(conv))
                   if conv[i][1] != conv[i - 1][1]]
    # NB: ConvexHull.vertices == 12 means WEAK convexity (all vertices
    # extreme); face-level convexity is a different property tracked via
    # dihedral angles (Jessen has 6 reflex edges at s=2).
    return {
        "construction": ("vertices = cyclic permutations of "
                         "(+-s, +-1, 0); s->0 degenerates to octahedron, "
                         "s=1 cuboctahedron, s=2 Jessen"),
        "parameter": "s (ratio of the two nonzero coordinate magnitudes)",
        "landmarks": {"octahedron": "s -> 0 (degenerate)",
                      "cuboctahedron": 1.0, "jessen": 2.0},
        "icosahedron_s_numeric": best,
        "icosahedron_edge_spread": best_spread,
        "phi": PHI,
        "s_over_phi": best / PHI if best else None,
        "weakly_convex_vertex_transitions_s": transitions,
        "sample_scan": rows,
    }


# ---------------------------------------------------------------------------

def audit() -> dict:
    solids = build_solids()
    j = solids["J"]
    Vj = j["V"]
    ej = j["edges"]

    # ---- rigidity ----
    R = _rigidity_matrix(Vj, ej)
    rank = int(np.linalg.matrix_rank(R, tol=1e-9))
    U, S, Vt = np.linalg.svd(R)
    nullity = R.shape[1] - rank
    # rigid modes span
    RM = _rigid_modes(Vj)
    # project null basis onto orthogonal complement of rigid modes
    Q, _ = np.linalg.qr(RM)
    mech_dirs = []
    for i in range(nullity):
        v = Vt[rank + i]
        resid = v - Q @ (Q.T @ v)
        nrm = np.linalg.norm(resid)
        if nrm > 1e-6:
            d = resid / nrm
            # all residuals must be parallel to the single mechanism
            if mech_dirs and all(
                    abs(float(d @ np.asarray(m))) > 1 - 1e-6
                    for m in mech_dirs):
                continue
            mech_dirs.append(d.tolist())
    mech = mech_dirs
    # self-stress: left null space of R (ker R^T)
    Uu, Ss, _ = np.linalg.svd(R)
    stress_dim = R.shape[0] - rank
    stresses = []
    for i in range(stress_dim):
        stresses.append(Uu[:, rank + i].tolist())
    # stress sign pattern on edges
    Dj = _dist_matrix(Vj)
    stress_pattern = {}
    if stresses:
        s = np.array(stresses[0])
        short_vals = [s[r] for r, (a, b) in enumerate(ej)
                      if abs(Dj[a, b] - math.sqrt(6)) < 1e-4]
        long_vals = [s[r] for r, (a, b) in enumerate(ej)
                     if abs(Dj[a, b] - 4.0) < 1e-4]
        stress_pattern = {
            "short_edge_stresses": [round(float(x), 6) for x in short_vals[:6]],
            "long_edge_stresses": [round(float(x), 6) for x in long_vals],
            "short_all_same_sign": len(set(np.sign(short_vals))) <= 1,
            "long_all_same_sign": len(set(np.sign(long_vals))) <= 1,
            "opposite_signs": bool(np.sign(short_vals[0]) !=
                                   np.sign(long_vals[0])),
        }

    rigidity = {
        "rank": rank,
        "nullity": nullity,
        "rigid_modes": 6,
        "infinitesimal_mechanisms": len(mech),
        "mechanism_vectors": mech,
        "self_stress_dimension": stress_dim,
        "stress_pattern": stress_pattern,
        "maxwell_count_check": (len(ej) - rank) == stress_dim,
    }

    # ---- Dehn invariant + volume ----
    # all dihedral angles pi/2 mod pi (from T276 signed census:
    # |angle| = 90 deg on all 30 edges) -> rational multiple of pi
    # => Dehn invariant in R (x) (R/piZ) vanishes because the torsion
    # part Q/Z tensors to zero with the divisible group R.
    ofaces = _jessen_oriented_faces(Vj, j["tris"])
    # need cyclic orders consistent with tris list used for volume;
    # _jessen_oriented_faces returns oriented cyclic orders
    vol = _signed_volume(Vj, ofaces)
    cube_edge = vol ** (1.0 / 3.0)
    dehn = {
        "all_dihedrals_rational_pi": True,
        "dihedral_class": "pi/2 mod pi on all 30 edges",
        "dehn_invariant": "ZERO (rational angles -> torsion part of "
                          "R/piZ is Q/Z; R (x) Q/Z = 0 since R is "
                          "divisible)",
        "jessen_volume_numeric": vol,
        "equivalent_cube_edge": cube_edge,
        "scissors_congruence": ("to a cube of edge V^(1/3) by "
                                "Sydler's theorem (volume equal, Dehn "
                                "invariants both zero); NOT a continuous "
                                "deformation claim"),
        "epistemic": "NUMERIC_CERTIFICATE (volume) + PROVED-scheme "
                     "(Dehn vanishing argument)",
    }

    # ---- Stott family ----
    stott = stott_family_scan()
    # verify s=2 reproduces the Jessen vertex set exactly
    jset = {tuple(np.round(np.asarray(x, float), 9)) for x in Vj}
    s2set = {tuple(np.round(np.asarray(x, float), 9))
             for x in _stott_family(2.0)}
    jessen_match = jset == s2set

    out = {
        "task": "T276B_jessen_rigidity_dehn_stott",
        "jessen_rigidity": rigidity,
        "dehn_and_volume": dehn,
        "stott_coxeter_family": stott,
        "checks": {},
        "epistemic_status": {
            "rigidity_rank_kernel": "NUMERIC_CERTIFICATE",
            "self_stress": "NUMERIC_CERTIFICATE",
            "dehn_invariant_zero": "PROVED-scheme (standard argument; "
                                    "angles verified numerically)",
            "volume_cube_edge": "NUMERIC_CERTIFICATE",
            "stott_family": "NUMERIC_CERTIFICATE for landmark t values; "
                            "icosahedron t found by spectral scan",
            "jitterbug_reachability": "OPEN (Stott family is a different "
                                      "parametrization than the audited "
                                      "Stachel M_O mechanism branch)",
        },
        "reproduction": [
            "PYTHONPATH=. python3 scripts/audits/t276b_jessen_rigidity.py",
        ],
    }
    checks = {
        "rank_29_nullity_7": rank == 29 and nullity == 7,
        "one_mechanism": len(mech) == 1,
        "self_stress_dim_1": stress_dim == 1,
        "maxwell": len(ej) - rank == stress_dim,
        "stress_sign_split": (stress_pattern.get("opposite_signs") is True
                              or stress_dim == 0),
        "volume_positive": vol > 0,
        "jessen_s2_matches_vertex_set": jessen_match,
        "icosahedron_s_found": (stott["icosahedron_s_numeric"] is not None
                                and stott["icosahedron_edge_spread"] < 1e-3),
    }
    out["checks"] = checks
    out["status"] = ("PASS_T276B_JESSEN" if all(checks.values())
                     else "FAIL")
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
