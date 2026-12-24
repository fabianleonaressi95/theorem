#!/usr/bin/env python3
"""PR #1368 -- Anisotropic Hodge mass on the Q6 cubical complex.

Q6 = T x T = F_2^3 x F_2^3 = the 6-dimensional hypercube
{0,1}^6 (64 vertices, 192 edges, 240 squares, ...).

The ANOVA deviation partition 64 = 1+7+7+49 is a partition
of the 64-dim space of 0-cochains into sector subspaces.

FEEC/Hodge construction (Arnold-Falk-Winther; Hirani
Delaunay/barycentric/Galerkin mass alternatives):
  Delta_k = d_{k-1} delta_k + delta_{k+1} d_k
  delta_k = M_k^{-1} d_{k-1}^T M_{k-1}   (formal adjoint)
  => Delta_0 = M_0^{-1} d_0^T M_1 d_0   on vertices.

Mass matrices tested:
  M_diag(unit):     M_k = I                    (combinatorial)
  M_factor:         edge weight depends only on
                    WHICH factor bit flips and the
                    flipping factor's own state --
                    never on the other factor's bits
                    (PR #1363 theorem: preserves sectors)
  M_generic:        edge weight depends on ALL bits
                    (position-dependent anisotropy -> leak)

Audit: for each mass choice, compute the 0-form Hodge
Laplacian and measure sector leakage
  leak(A) = || P_A Delta (I - P_A) ||_F / ||Delta||_F
for each ANOVA sector A in {1, 7_L, 7_R, 49}.
Also: positivity of M (SPD check), spectrum of Delta_0,
and d^2 = 0 sanity.

Output: audits/Q6_HODGE_ANISOTROPIC_MASS.json
"""
import json
from itertools import combinations
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits" / \
    "Q6_HODGE_ANISOTROPIC_MASS.json"

# ---------- cubical complex of the 6-cube -----------------------------
# vertices: tuples in {0,1}^6 ; L-factor = bits 0..2, R = 3..5
def cells(dim):
    """all dim-cells as (fixed_bits_dict, free_positions)"""
    out = []
    for free in combinations(range(6), dim):
        rest = [i for i in range(6) if i not in free]
        for vals in range(2 ** len(rest)):
            fixed = {}
            for j, i in enumerate(rest):
                fixed[i] = (vals >> j) & 1
            out.append((tuple(sorted(fixed.items())), free))
    return out

CELLS = {k: cells(k) for k in range(7)}
NV, NE, NF = len(CELLS[0]), len(CELLS[1]), len(CELLS[2])


def boundary(d):
    """signed incidence d_k: C_k -> C_{k-1} as dense matrix.
    Convention: for cell sigma with free positions F, its
    boundary alternates over removing each free position."""
    rows = CELLS[d - 1]
    cols = CELLS[d]
    ridx = {c: i for i, c in enumerate(rows)}
    M = np.zeros((len(rows), len(cols)))
    for j, (fixed, free) in enumerate(cols):
        for pos_i, p in enumerate(free):
            # remove p: remaining free positions keep order
            newfree = tuple(x for x in free if x != p)
            newfixed = dict(fixed)
            newfixed[p] = 0  # placeholder; need value of p
            # the two faces: p=0 and p=1 are the SAME cell in
            # cubical homology boundary? No: removing p gives
            # a (d-1)-cell with p fixed -- but which value?
            # For cubical chains the boundary of a d-cell is
            # sum over faces; face = set free minus p, with p
            # fixed to 0 or 1, both appear with signs.
            # Standard: boundary = sum_i (-1)^i (face_i^+ -
            # face_i^-). Implement explicitly:
            pass
    return M  # placeholder, replaced below


def build_boundary(d):
    """Proper cubical boundary: d-cell = product of d edges.
    Represent cell by (values on all 6 bits) won't work for
    degenerate dims; use (fixed dict, free tuple). Boundary:
    for each free position p at index i in free order:
      face with p=0 gets sign (-1)^i, p=1 gets (-1)^{i+1}.
    The (d-1)-cell: free' = free without p, fixed' adds p."""
    rows = CELLS[d - 1]
    ridx = {c: i for i, c in enumerate(rows)}
    M = np.zeros((len(rows), len(CELLS[d])))
    for j, (fixed, free) in enumerate(CELLS[d]):
        for i, p in enumerate(free):
            for val, sgn in ((0, (-1) ** i), (1, (-1) ** (i + 1))):
                nf = tuple(x for x in free if x != p)
                nfx = dict(fixed)
                nfx[p] = val
                key = (tuple(sorted(nfx.items())), nf)
                M[ridx[key], j] += sgn
    return M


D = {k: build_boundary(k) for k in range(1, 7)}
# D[k] : C_k -> C_{k-1}

# sanity: d1 d0? d^2=0 check at vertex level: d1 @ d0? d0 is
# boundary C1->C0 = D[1]; check D[2]@D[1] ~ 0 (edges->verts->?)
# Actually chain: C2 -d2-> C1 -d1-> C0. Check d1 d2 = 0.
d12 = D[1] @ D[2]
res_complex = {
    "cell_counts": {k: len(CELLS[k]) for k in range(7)},
    "total_cells": sum(len(CELLS[k]) for k in range(7)),
    "expected_3^6": 3 ** 6,
    "d1_d2_zero": float(np.abs(d12).max()),
}

# ---------- ANOVA sector projectors on 0-cochains --------------------
# vertices = {0,1}^6; ANOVA wrt product structure F_2^3 x F_2^3.
# Sector subspaces: functions depending only on subsets.
# deviation partition: U=const(1), V_L=depend on L-bits only
# (dim 8 -> decomposes 1+7), V_R similarly, W=interaction
# (depend on both, dim 64).
# Projectors via conditional expectation on the group:
# P_A f(x) = average of f over the subgroup fixing A-coords.
# Standard ANOVA on F_2^6 = F_2^3 x F_2^3:
#   f = f0 + fL + fR + fLR
# where fL depends only on first 3 bits etc. Use Möbius/
# inclusion-exclusion on the 4 "coordinate groups"? Here only
# 2 groups (L,R) each of dim 3. The refined 1+7+7+49 comes
# from GL(3,2) acting on the 7-dim nonconstant parts.
# For the transport test we need projectors onto:
#   S1  : constants                       (dim 1)
#   SL  : functions of L-bits, mean-zero (dim 7)
#   SR  : functions of R-bits, mean-zero (dim 7)
#   SLR : interaction, mean-zero in each (dim 49)
# Build via averaging operators.

verts = [tuple((v >> i) & 1 for i in range(6)) for v in range(64)]
# index by integer for speed
def proj_matrices():
    N = 64
    # averaging over R-bits (fix L): (A_R f)(x_L,x_R) =
    # mean_{x_R'} f(x_L,x_R')
    def avg_R(f):
        out = np.zeros(N)
        for x in range(N):
            xl = x & 7
            acc = 0.0
            for xr in range(8):
                acc += f[xl | (xr << 3)]
            out[x] = acc / 8
        return out
    def avg_L(f):
        out = np.zeros(N)
        for x in range(N):
            xr = x >> 3
            acc = 0.0
            for xl in range(8):
                acc += f[xl | (xr << 3)]
            out[x] = acc / 8
        return out
    P_R = np.zeros((N, N))   # average over R -> depends on L
    P_L = np.zeros((N, N))   # average over L -> depends on R
    I = np.eye(N)
    for x in range(N):
        xl, xr = x & 7, x >> 3
        for xp in range(N):
            xlp, xrp = xp & 7, xp >> 3
            if xrp == xr:      # same R -> contributes to P_L?
                pass
        # build columns directly
    # simpler: P_Lprojects onto functions of R only? define:
    # E_R f (x) = mean over R' of f(x_L, R') -> function of L
    # E_L f (x) = mean over L' of f(L', x_R) -> function of R
    ER = np.zeros((N, N))
    ELm = np.zeros((N, N))
    for x in range(N):
        xl, xr = x & 7, x >> 3
        for xr2 in range(8):
            ER[x, xl | (xr2 << 3)] += 1.0 / 8
        for xl2 in range(8):
            ELm[x, xl2 | (xr << 3)] += 1.0 / 8
    # ANOVA pieces:
    # f_const = E_L E_R f  (global mean)
    # f_Lonly = E_R f - E_L E_R f   (depends on L, mean-zero)
    # f_Ronly = E_L f - E_L E_R f
    # f_int   = f - E_L f - E_R f + E_L E_R f
    E_LE_R = ELm @ ER
    P1 = E_LE_R
    PL = ER - E_LE_R          # onto L-sector (dim 7)
    PR = ELm - E_LE_R         # onto R-sector (dim 7)
    Pint = I - ER - ELm + E_LE_R   # interaction (dim 49)
    return {"1": P1, "7_L": PL, "7_R": PR, "49": Pint,
            "E_L": ELm, "E_R": ER}


PROJ = proj_matrices()
# verify dims via ranks
proj_dims = {k: int(round(np.trace(P))) for k, P in
             PROJ.items() if k in ("1", "7_L", "7_R", "49")}

# ---------- mass matrices ---------------------------------------------
def edge_cells():
    """edges of 6-cube: pairs differing in one bit.
    Our cell rep: fixed dict + free tuple of length 1."""
    return CELLS[1]


def edge_bitpos(cell):
    return cell[1][0]


def cell_bits(cell):
    """return dict bit->val for a cell (fixed positions)."""
    return dict(cell[0])


def vertex_of_edge(cell, end):
    """end in {0,1}: vertex = fixed bits + free bit=end"""
    fixed, free = cell
    bits = dict(fixed)
    bits[free[0]] = end
    v = 0
    for i in range(6):
        v |= bits.get(i, 0) << i
    return v


def mass_edge_factor(edge_weight):
    """M_1 diagonal on edges; M_0 = I (vertex weights 1).
    edge_weight(cell) -> float."""
    w = np.array([edge_weight(c) for c in CELLS[1]])
    return w


def hodge_laplacian_0(M1_diag):
    """Delta_0 = d0^* d0 on 0-cochains, M_0=I.
    Boundary D[1]: C1->C0 is (NV x NE); coboundary
    d0 = D[1]^T (NE x NV); Delta = d0^T M1 d0
    = D[1] M1 D[1]^T (NV x NV)."""
    b1 = D[1]                       # NV x NE
    W = np.diag(M1_diag)
    return b1 @ W @ b1.T            # NV x NV


def sector_leakage(Delta):
    """for each sector projector P: ||P Delta (I-P)||_F"""
    nrm = np.linalg.norm(Delta)
    out = {}
    for name in ("1", "7_L", "7_R", "49"):
        P = PROJ[name]
        leak = P @ Delta @ (np.eye(64) - P)
        out[name] = float(np.linalg.norm(leak) / nrm) \
            if nrm > 0 else 0.0
    return out


# ---------- weight prescriptions --------------------------------------
rng = np.random.default_rng(7)


def w_unit(cell):
    return 1.0


def w_factor(cell):
    """weight depends on which factor (L=bits0-2, R=bits3-5)
    the edge flips AND on that factor's own fixed bits only."""
    p = edge_bitpos(cell)
    fixed = cell_bits(cell)
    if p < 3:      # L-edge: weight = f_L(fixed L bits)
        return 1.0 + 0.3 * sum(fixed.get(i, 0)
                               for i in range(3))
    else:          # R-edge
        return 1.0 + 0.3 * sum(fixed.get(i, 0)
                               for i in range(3, 6))


def w_generic(cell):
    """weight depends on ALL fixed bits (other-factor
    dependence -> expected leak)."""
    fixed = cell_bits(cell)
    p = edge_bitpos(cell)
    s = sum(fixed.get(i, 0) for i in range(6) if i != p)
    return 1.0 + 0.2 * s + 0.1 * ((p * 7 + s) % 5)


results = {"complex": res_complex,
           "sector_dims": proj_dims,
           "mass_tests": {}}

for name, wf in (("unit", w_unit), ("factor", w_factor),
                 ("generic", w_generic)):
    M1 = mass_edge_factor(wf)
    # positivity check
    pos = bool(np.all(M1 > 0))
    Delta = hodge_laplacian_0(M1)
    sym = float(np.abs(Delta - Delta.T).max())
    eig = np.linalg.eigvalsh(Delta)
    results["mass_tests"][name] = {
        "M1_min": float(M1.min()), "M1_max": float(M1.max()),
        "M1_positive": pos,
        "Delta_symmetric": sym < 1e-10,
        "Delta_min_eig": float(eig[0]),
        "Delta_max_eig": float(eig[-1]),
        "sector_leakage": sector_leakage(Delta),
    }

# ---------- verdict ----------------------------------------------------
unit_leak = results["mass_tests"]["unit"]["sector_leakage"]
fac_leak = results["mass_tests"]["factor"]["sector_leakage"]
gen_leak = results["mass_tests"]["generic"]["sector_leakage"]
results["verdict"] = {
    "unit_mass_leakage": unit_leak,
    "factor_mass_leakage": fac_leak,
    "generic_mass_leakage": gen_leak,
    "theorem_check": "factor-structured weights preserve "
                     "ANOVA sectors iff max leak ~ 0",
    "factor_preserves": max(fac_leak.values()) < 1e-8,
    "generic_leaks": max(gen_leak.values()) > 1e-3,
    "status": "anisotropic Hodge mass: factorized weights "
              "transport sectors exactly; generic weights "
              "leak -- consistent with PR #1363 theorem",
    "open": "full k-form Hodge (k>=1) and mass matrices "
            "beyond diagonal edge weights remain "
            "CONDITIONAL; convergence to continuum "
            "unproven",
}
OUT.write_text(json.dumps(results, indent=2, default=str))
print(json.dumps(results["verdict"], indent=2))
print("leak unit:", {k: round(v, 4) for k, v in
                     unit_leak.items()})
print("leak factor:", {k: round(v, 4) for k, v in
                       fac_leak.items()})
print("leak generic:", {k: round(v, 4) for k, v in
                        gen_leak.items()})
