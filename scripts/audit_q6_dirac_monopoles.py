#!/usr/bin/env python3
"""Lattice Dirac-monopole content of gauged Q6 Dirac D_U.

Two complementary constructions, kept epistemically separate:

(A) DeGrand-Toussaint folded-flux charges.  Link phases
    a_e in (-pi,pi]; plaquette flux F_f = oriented sum (REAL
    lift); folded flux theta_f = F_f mod 2pi in (-pi,pi].
    For each 3-cell c (160 cubes of the 6-cube):
        m_c = (1/2pi) * sum_{f in d c} s(c,f) theta_f  in Z
    automatically, since prod of link holonomies around d c
    is 1 => oriented unfolded flux sum is 0 mod 2pi.  Nonzero
    m_c = Dirac-string piercing = lattice monopole number.
    Strings carrying exactly 2pi are invisible to U(1)
    holonomy — the charge is the only gauge-invariant content.

(B) Punctured-complex topology.  Removing open 3-cells from the
    Q6 cellulation makes their boundaries S^2 classes in H_2.
    Ranks of boundary maps are computed EXACTLY (integer
    Bareiss) over Q for: full complex, minus one 3-cell, minus
    an antipodal pair.  The flux pairing <F, [d c0]>/2pi is the
    lattice Chern number — always 0 for single-valued link
    phases (Stokes), which is WHY the DT/string sector is the
    only place charge can live.

(C) Antipode action on the charge distribution and on H_2
    classes; Dirac spectrum scan LAST (near-zero modes of iD_U).
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_clifford_graph_dirac import (
    gauged_graph_dirac, q6_bits)

PI = np.pi
TWOPI = 2 * PI


# ------------------------------------------------------------------
# cellulation
# ------------------------------------------------------------------

def cube_cells():
    """All 160 3-cells: axis triples i<j<k, base v bits i,j,k=0."""
    bits = q6_bits()
    return [(i, j, k, v) for i, j, k in combinations(range(6), 3)
            for v in range(64)
            if bits[v, i] == 0 and bits[v, j] == 0 and bits[v, k] == 0]


def boundary_signs_3cell(cell):
    """Signed plaquette keys on d(3-cell), outward oriented —
    convention verified in audit_q6_gauged_dirac_antipode."""
    i, j, k, v = cell
    return [((j, k, v), -1), ((j, k, v ^ (1 << i)), +1),
            ((i, k, v), +1), ((i, k, v ^ (1 << j)), -1),
            ((i, j, v), -1), ((i, j, v ^ (1 << k)), +1)]


# ------------------------------------------------------------------
# (A) DeGrand-Toussaint charges
# ------------------------------------------------------------------

def plaquette_fluxes(phases):
    """Unfolded oriented plaquette flux F_f (real), key (i,j,v)."""
    bits = q6_bits()
    F = {}
    for i, j in combinations(range(6), 2):
        for v in range(64):
            if bits[v, i] == 0 and bits[v, j] == 0:
                F[(i, j, v)] = (phases[i, v]
                                + phases[j, v ^ (1 << i)]
                                - phases[j, v]
                                - phases[i, v ^ (1 << j)])
    return F


def fold(x):
    return (x + PI) % TWOPI - PI


def dt_charges(phases):
    """m_c = (1/2pi) sum_{df} theta_f, theta = folded flux."""
    F = plaquette_fluxes(phases)
    theta = {key: fold(val) for key, val in F.items()}
    m = {}
    for cell in cube_cells():
        s = sum(sg * theta[key]
                for key, sg in boundary_signs_3cell(cell))
        m[cell] = s / TWOPI
    return m, theta, F


def charge_stats(m):
    ints = [int(round(v)) for v in m.values()]
    maxerr = max(abs(v - round(v)) for v in m.values())
    hist = {}
    for q in ints:
        hist[q] = hist.get(q, 0) + 1
    return {"max_integrality_error": float(maxerr),
            "histogram": {str(k): v for k, v in sorted(hist.items())},
            "total_charge": int(sum(ints)),
            "n_nonzero": int(sum(1 for q in ints if q != 0))}


def antipode_cell(cell):
    """Image 3-cell under vertex antipode: axes preserved, base
    shifts by complement of the three varying bits."""
    i, j, k, v = cell
    return (i, j, k, v ^ 63 ^ (1 << i) ^ (1 << j) ^ (1 << k))


def antipode_charge_map(m):
    """m_{sigma c} vs m_c: returns list of (m_c, m_sc)."""
    return [(m[c], m.get(antipode_cell(c), None)) for c in m]


# ------------------------------------------------------------------
# (B) punctured topology: exact ranks over Q via Bareiss
# ------------------------------------------------------------------

def _bareiss_rank_int(rows):
    """Rank over Q of integer matrix via fraction-free Bareiss."""
    M = [r[:] for r in rows]
    m, n = len(M), len(M[0])
    r, prev = 0, 1
    for col in range(n):
        piv = -1
        for i in range(r, m):
            if M[i][col] != 0:
                piv = i
                break
        if piv < 0:
            continue
        M[r], M[piv] = M[piv], M[r]
        pc = M[r][col]
        for i in range(r + 1, m):
            mic = M[i][col]
            if mic == 0 and pc == prev:
                continue
            for j in range(col + 1, n):
                M[i][j] = (M[i][j] * pc - mic * M[r][j]) // prev
            M[i][col] = 0
        prev = pc
        r += 1
        if r == m:
            break
    return r


def boundary_maps():
    """d1: C1->C0 (192x64), d2: C2->C1 (240x192), d3: C3->C2
    (160x240) as integer matrices (rows = target cell)."""
    from scripts.audit_q6_singular_feec_refinement import (
        build_q6_two_skeleton_refinement)
    c = build_q6_two_skeleton_refinement(1)

    def tv(t):
        return sum(int(b) << i for i, b in enumerate(t))
    faces = [frozenset(tv(x) for x in f) for f in c.faces]
    fidx = {f: i for i, f in enumerate(faces)}
    cells = cube_cells()
    assert len(cells) == 160 and len(faces) == 240
    d2 = np.zeros((240, 160), dtype=np.int64)
    for ci, (i, j, k, v) in enumerate(cells):
        for key, sg in boundary_signs_3cell((i, j, k, v)):
            a, b, vv = key
            corners = frozenset(
                [vv, vv ^ (1 << a), vv ^ (1 << b),
                 vv ^ (1 << a) ^ (1 << b)])
            d2[fidx[corners], ci] = sg
    return c.d0.toarray().astype(np.int64), \
        c.d1.toarray().astype(np.int64), d2


def homology_h2(d2_boundary, d3_boundary, drop_cells):
    """H_2 = ker(d2) / im(d3 restricted to remaining cells).
    d2_boundary: matrix C2->C1 i.e. shape (192,240) [d1 in FEEC
    notation]; d3_boundary: (240,160).  drop_cells: indices of
    3-cells removed."""
    # ker d2 : nullity of (192 x 240) matrix
    keep = [i for i in range(d3_boundary.shape[1]) if i not in drop_cells]
    D3 = d3_boundary[:, keep]
    # rank computations via Bareiss on integer matrices
    rank_d2 = _bareiss_rank_int([list(r) for r in d2_boundary.T.tolist()])
    # ker dim = 240 - rank(d2)
    rank_d3 = _bareiss_rank_int([list(r) for r in D3.T.tolist()])
    return {"dim_C2": 240, "rank_d2": rank_d2,
            "dim_ker_d2": 240 - rank_d2,
            "rank_d3_kept": rank_d3,
            "dim_H2": (240 - rank_d2) - rank_d3,
            "n_cells_kept": len(keep)}


# ------------------------------------------------------------------
# (C) Dirac spectrum (last)
# ------------------------------------------------------------------

def dirac_small_eigs(phases, n=6):
    D, _ = gauged_graph_dirac(phases)
    H = 1j * D
    H = (H + H.conj().T) / 2
    ev = np.linalg.eigvalsh(H)
    return np.sort(np.abs(ev))[:n].tolist()


def run():
    rng = np.random.default_rng(11)
    bits = q6_bits()
    mask = np.zeros((6, 64))
    for a in range(6):
        for v in range(64):
            if bits[v, a] == 0:
                mask[a, v] = 1.0

    configs = {
        "cold": rng.uniform(-0.2, 0.2, (6, 64)) * mask,
        "hot": rng.uniform(-PI, PI, (6, 64)) * mask,
    }
    # antipode-symmetric hot config: a_{i,sw} = -a_{i,v}
    # (pullback-'conj' invariant => P*U = U)
    phs = np.zeros((6, 64))
    seen = set()
    for a in range(6):
        for v in range(64):
            if bits[v, a] == 0 and (a, v) not in seen:
                w = v ^ (1 << a)
                nw = w ^ 63           # canonical tail of image edge
                val = rng.uniform(-PI, PI)
                phs[a, v] = val
                phs[a, nw] = -val
                seen.add((a, v))
                seen.add((a, nw))
    configs["hot_antipode_symmetric"] = phs * mask
    out = {"dt_charges": {}, "dirac_small_eigs": {}}
    for name, ph in configs.items():
        m, theta, F = dt_charges(ph)
        out["dt_charges"][name] = charge_stats(m)
        # antipode correlation: m_c vs m_{sigma c}
        pairs = [(int(round(m[c])), int(round(m[antipode_cell(c)])))
                 for c in m]
        nz = [(a, b) for a, b in pairs if a != 0 or b != 0]
        out["dt_charges"][name].update({
            "antipode_same": sum(1 for a, b in pairs if a == b),
            "antipode_opp": sum(1 for a, b in pairs if a == -b),
            "antipode_bothzero": sum(1 for a, b in pairs
                                     if a == 0 and b == 0),
            "nonzero_pairs": len(nz),
            "nonzero_m_sc_eq_minus_m_c": sum(
                1 for a, b in nz if b == -a),
            "nonzero_m_sc_eq_plus_m_c": sum(
                1 for a, b in nz if b == a),
        })
        out["dirac_small_eigs"][name] = dirac_small_eigs(ph)

    # (B) punctured topology — exact ranks
    d0, d1_feec, d3 = boundary_maps()
    # d1_feec is (192,64): C1->C0.  For H_2 we need d2: C2->C1
    # which in FEEC naming is d1 (240x192).  Our d3 built as
    # (240,160): C3->C2.
    topo = {}
    topo["full"] = homology_h2(d1_feec.T.copy(), d3, set())
    # remove one 3-cell and an antipodal pair
    cells = cube_cells()
    topo["minus_one"] = homology_h2(
        d1_feec.T.copy(), d3, {0})
    # find an antipodal pair index
    amap = {c: antipode_cell(c) for c in cells}
    pair = None
    for idx, c in enumerate(cells):
        j = cells.index(amap[c])
        if j != idx:
            pair = (idx, j)
            break
    topo["minus_pair"] = homology_h2(
        d1_feec.T.copy(), d3, set(pair))
    topo["antipodal_pair_removed"] = [cells[i] for i in pair]
    out["punctured_topology"] = topo
    return out


def main():
    result = run()
    out = Path("audits/Q6_DIRAC_MONOPOLES.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
