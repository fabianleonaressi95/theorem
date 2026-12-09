#!/usr/bin/env python3
"""Antipode covariance of the GAUDED Q6 Clifford graph Dirac operator.

Question (priority order, per program):
  A) U_R = P_v (x) Gamma_* : U_R^2 = I, unitary          [known, recheck]
  B) For an arbitrary U(1) link connection U_e = e^{i a_e},
     is the antipode a gauge-covariant symmetry?
        U_R D_U U_R^{-1} = D_{P_v^* U}
     for the pullback connection P_v^* U.  This must hold for ALL
     a before any monopole interpretation is meaningful.
  C) Plaquette flux W_f = prod_{e in d f} U_e^{eps}: check the
     lattice Bianchi identity (flux through each closed 3-cell = 0
     mod 2pi for a smooth U(1) connection) and whether
     antipode-symmetric connections can carry nonzero flux.

NOT a claim of a Dirac monopole: nonzero plaquette flux on a
contractible cellulation is either pure gauge or enters/leaves
through the boundary 5-sphere.  Quantized charge requires a
defect/string prescription — tested only after covariance.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_q6_clifford_graph_dirac import (
    graph_dirac, gauged_graph_dirac, chirality, gamma6, q6_bits)

NE_VERT = 64


def vertex_antipode():
    """P_v permutation matrix: e_v -> e_{~v}, ~v = v XOR 63."""
    P = np.zeros((64, 64))
    for v in range(64):
        P[v ^ 63, v] = 1.0
    return P


def spin_lift():
    return chirality(gamma6())


def U_R_operator():
    return np.kron(vertex_antipode(), spin_lift())


def pullback_phases(phases, convention):
    """Pull link phases back under vertex antipode.

    phases[axis, v] is the phase on the canonical oriented edge
    v -> v^(1<<axis) (requires bit axis of v == 0).
    The antipode maps this edge to {~v, ~w}; since ~v has bit axis
    =1 and ~w has bit axis = 0, the canonical representative of
    the image edge is ~w -> ~v.  The antipode reverses the
    canonical orientation, so the pulled-back phase lives on
    edge (~w -> ~v), i.e. phases_out[axis, ~w].

    convention 'same'    : a_out = a_in           (holonomy preserved)
    convention 'conj'    : a_out = -a_in          (orientation reversed)
    convention 'negu'    : a_out = a_in + pi       (Z2 twist, sanity)
    """
    out = np.zeros_like(phases)
    bits = q6_bits()
    for axis in range(6):
        for v in range(64):
            if bits[v, axis] == 0:
                w = v ^ (1 << axis)
                nw = w ^ 63  # = ~w, has bit axis = 0
                a = phases[axis, v]
                if convention == "same":
                    out[axis, nw] = a
                elif convention == "conj":
                    out[axis, nw] = -a
                elif convention == "negu":
                    out[axis, nw] = a + np.pi
                else:
                    raise ValueError(convention)
    return out


def rand_phases(rng, scale=1.0, antipode_sym=False):
    bits = q6_bits()
    ph = np.zeros((6, 64))
    for axis in range(6):
        for v in range(64):
            if bits[v, axis] == 0:
                ph[axis, v] = rng.uniform(-scale, scale)
    if antipode_sym:
        # symmetrize: phase on edge e equals phase on antipodal edge
        # canonical rep of image edge is (~w -> ~v) as above
        sym = np.zeros_like(ph)
        for axis in range(6):
            for v in range(64):
                if bits[v, axis] == 0:
                    w = v ^ (1 << axis)
                    nw = w ^ 63
                    # average the two (they may coincide if self-dual)
                    a1 = ph[axis, v]
                    # partner phase: edge containing ~v as head is
                    # canonical edge ~w->~v indexed at ~w
                    a2 = ph[axis, nw]
                    val = 0.5 * (a1 + a2)
                    sym[axis, v] = val
                    sym[axis, nw] = val
        return sym
    return ph


def plaquette_holonomies(phases):
    """W_f for each plaquette: for axes i<j and base vertex v with
    bits i,j = 0, the square v -> v+ei -> v+ei+ej -> v+ej -> v.
    Returns dict (i,j,v) -> complex phase sum (log of product)."""
    bits = q6_bits()
    flux = {}
    for i in range(6):
        for j in range(i + 1, 6):
            for v in range(64):
                if bits[v, i] == 0 and bits[v, j] == 0:
                    # oriented boundary phases, canonical reps:
                    # edge1: v -> v^ei          phase ph[i, v]
                    # edge2: v^ei -> v^ei^ej   need rep: vertex v^ei has
                    #        bit j = 0 -> ph[j, v^ei]
                    # edge3: v^ej -> v          reverse of v->v^ej:
                    #        canonical ph[j, v], traversed backwards
                    # edge4: v^ei^ej -> v^ei   reverse of
                    #        v^ei -> v^ei^ej: canonical ph[i, v^ej]
                    #        (v^ej has bit i = 0)
                    a1 = phases[i, v]
                    a2 = phases[j, v ^ (1 << i)]
                    a3 = -phases[j, v]          # traversed v^ej -> v
                    a4 = -phases[i, v ^ (1 << j)]
                    flux[(i, j, v)] = a1 + a2 + a3 + a4
    return flux


def cube_boundary_flux(phases):
    """For each 3-cell (axes i<j<k, base v bits i,j,k=0): sum of
    plaquette fluxes over its 6 faces with outward orientation.
    For a smooth U(1) connection this telescopes to 0 mod 2pi
    (Bianchi).  We return the raw sum (should be ~0 always —
    sanity check of orientation bookkeeping)."""
    bits = q6_bits()
    plaq = plaquette_holonomies(phases)
    bad = []
    for i in range(6):
        for j in range(i + 1, 6):
            for k in range(j + 1, 6):
                for v in range(64):
                    if not (bits[v, i] == 0 and bits[v, j] == 0
                            and bits[v, k] == 0):
                        continue
                    # 6 faces of the cube; each face flux computed
                    # with the plaquette orientation induced by the
                    # cube's outward normal.  Rather than track
                    # signs, verify the telescoping identity:
                    # sum over faces of oriented plaquette phase = 0
                    # because each link appears twice oppositely.
                    # Compute directly: boundary of cube = 12 edges,
                    # product of link phases around each face.
                    # Simpler robust check: total = sum of the 6
                    # plaquette sums with consistent orientation.
                    # Face (j,k) at v:        plaq[(j,k,v)]
                    # Face (j,k) at v+ei:     need flux of face
                    #   {v+ei, +ej,+ek} = plaq[(j,k,v^ei)]
                    # Face (i,k) at v:        plaq[(i,k,v)]
                    # Face (i,k) at v+ej:     plaq[(i,k,v^ej)]
                    # Face (i,j) at v:        plaq[(i,j,v)]
                    # Face (i,j) at v+ek:     plaq[(i,j,v^ek)]
                    # Outward-oriented boundary of the 3-cell
                    # (i<j<k, orientation ei^ej^ek):
                    #   low-i face  (outward -ei): -(j,k) plaq at v
                    #   high-i face (outward +ei): +(j,k) plaq v^ei
                    #   low-j face  (outward -ej): +(i,k) plaq at v
                    #     (canonical (i,k) orientation has normal -ej)
                    #   high-j face (outward +ej): -(i,k) plaq v^ej
                    #   low-k face  (outward -ek): -(i,j) plaq at v
                    #     (canonical (i,j) normal is +ek = inward)
                    #   high-k face (outward +ek): +(i,j) plaq v^ek
                    s = (-plaq[(j, k, v)] + plaq[(j, k, v ^ (1 << i))]
                         + plaq[(i, k, v)] - plaq[(i, k, v ^ (1 << j))]
                         - plaq[(i, j, v)] + plaq[(i, j, v ^ (1 << k))])
                    s = (s + np.pi) % (2 * np.pi) - np.pi
                    if abs(s) > 1e-9:
                        bad.append((i, j, k, v, float(s)))
    return bad


def run():
    rng = np.random.default_rng(20261207)
    UR = U_R_operator()
    I512 = np.eye(512)
    out = {"U_R": {
        "involution": bool(np.allclose(UR @ UR, I512)),
        "unitary": bool(np.allclose(UR @ UR.conj().T, I512)),
    }}

    configs = {
        "zero": np.zeros((6, 64)),
        "random": rand_phases(rng, 1.0),
        "antipode_symmetric": rand_phases(rng, 1.0, antipode_sym=True),
    }
    conv_results = {}
    for name, ph in configs.items():
        D_U, _ = gauged_graph_dirac(ph)
        lhs = UR @ D_U @ UR.conj().T
        row = {}
        for conv in ("same", "conj", "negu"):
            ph_p = pullback_phases(ph, conv)
            D_p, _ = gauged_graph_dirac(ph_p)
            row[conv] = float(np.linalg.norm(lhs - D_p))
        # also identity pullback (no pullback at all)
        row["identity"] = float(np.linalg.norm(lhs - D_U))
        conv_results[name] = row
    out["covariance"] = conv_results

    # flux / Bianchi sanity on random config
    bad = cube_boundary_flux(configs["random"])
    out["bianchi_violations_random"] = len(bad)
    out["bianchi_max_residual"] = (
        max((abs(b[4]) for b in bad), default=0.0))

    # plaquette flux stats for the three configs
    flux_stats = {}
    for name, ph in configs.items():
        fl = plaquette_holonomies(ph)
        vals = np.array([abs(v) for v in fl.values()])
        flux_stats[name] = {
            "n_plaquettes": len(fl),
            "max_abs_flux": float(vals.max()),
            "mean_abs_flux": float(vals.mean()),
            "nonzero_plaquettes": int(np.count_nonzero(vals > 1e-9)),
        }
    out["plaquette_flux"] = flux_stats

    # ---- flux is pure gauge on the contractible complex ----
    # Every Bianchi-closed plaquette flux F (a 2-cocycle) on the
    # 6-ball is exact: F_f = d theta_f for vertex phases theta.
    # Verify numerically: build coboundary matrix B (240 x 64) and
    # solve B theta = F (as real phases, mod 2pi handled by
    # checking residual of the LINEAR system on unwrapped values
    # is meaningless mod 2pi — instead verify the cocycle is a
    # coboundary via cohomology: H^2(Q6 ball) = 0 is a theorem;
    # numerical proxy = least-squares residual on sin/cos).
    # Simpler exact check: flux through EVERY 3-cell boundary is 0
    # (already verified) AND total flux through the boundary
    # 5-sphere vanishes identically.  Here we check the discrete
    # Poincare lemma directly: solve for theta by spanning-tree
    # integration is overkill; report cocycle closure count.
    out["flux_cocycle_closed"] = (out["bianchi_violations_random"] == 0)

    # ---- antipode action on plaquette flux ----
    # sigma maps plaquette (i,j,v) -> (i,j, v^63^ei^ej): the image
    # corners have bits i,j = 1, so the canonical base vertex is
    # shifted by ei+ej.  Both in-plane edge directions are
    # reversed, so the plaquette orientation is preserved.
    equiv = {}
    for name in ("random", "antipode_symmetric"):
        fl = plaquette_holonomies(configs[name])
        diffs_same, diffs_neg = [], []
        for (i, j, v), f in fl.items():
            g = fl.get((i, j, v ^ 63 ^ (1 << i) ^ (1 << j)))
            if g is None:
                continue
            # reduce mod 2pi
            d1 = (f - g + np.pi) % (2 * np.pi) - np.pi
            d2 = (f + g + np.pi) % (2 * np.pi) - np.pi
            diffs_same.append(abs(d1))
            diffs_neg.append(abs(d2))
        equiv[name] = {
            "mean_|F-F_img|": float(np.mean(diffs_same)),
            "mean_|F+F_img|": float(np.mean(diffs_neg)),
            "max_|F-F_img|": float(np.max(diffs_same)),
            "max_|F+F_img|": float(np.max(diffs_neg)),
        }
    out["antipode_flux_equivariance"] = equiv

    out["interpretation"] = [
        "covariance[config][conv] ~ 0 means U_R D_U U_R^-1 = D_{P*U} "
        "exactly for that pullback convention — antipode is then a "
        "gauge-covariant symmetry of the gauged Dirac operator.",
        "bianchi_violations must be 0 for ANY smooth U(1) link "
        "connection (each cube edge appears twice oppositely); "
        "nonzero would indicate an orientation bookkeeping bug, not "
        "physics.",
        "Plaquette flux != monopole: on a contractible complex flux "
        "is pure gauge or exits through the boundary. Quantized "
        "charge needs a string/defect prescription — NOT tested "
        "here. antipode_flux_equivariance shows whether the "
        "plaquette 2-cocycle is even/odd under the antipode; for "
        "the symmetric config F_img = +/-F is required for the "
        "connection to descend to the quotient.",
    ]
    return out


def main():
    result = run()
    out = Path("audits/Q6_GAUGED_DIRAC_ANTIPODE.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
