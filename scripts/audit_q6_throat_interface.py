#!/usr/bin/env python3
"""Throat/interface audit: antipodal charge conjugation
m_{sigma c} = -m_c suggests a two-sector structure separated by
an equatorial interface.  Test whether flux, DT charge and
near-zero Dirac modes concentrate at the interface.

Geometry: vertex v (int 0..63) has latitude lat(v) = wt(v)-3 in
{-3..3}; the equator lat=0 is the 20-vertex shell wt=3, invariant
as a SET under the antipode sigma(v)=v^63 (wt -> 6-wt).

Observables per config:
  T1  plaquette flux |theta_bar| and signed flux by latitude
      shell lat in {-2..2}  (equator = lat 0);
  T2  DT charge m_c by cell latitude f = popcount(v) in {0..3}
      (antipode maps f -> 3-f, m -> -m);
  T3  near-zero Dirac eigenvectors: spatial weight per vertex
      weight-shell wt(v); equator enhancement vs uniform;
  T4  rho^{+-} decomposition check (trivial but recorded).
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
from scripts.audit_q6_dirac_monopoles import (
    dt_charges, plaquette_fluxes, fold, cube_cells)
from scripts.audit_q6_dirac_index import Setup, rand_config

PI = np.pi


def popcount(x):
    return bin(x).count("1")


def plaquette_lat(key):
    """(i,j,v) -> latitude of plaquette center = popcount(v)-2."""
    i, j, v = key
    return popcount(v) - 2


def cell_lat(cell):
    """(i,j,k,v) -> f = popcount(v) in {0..3}."""
    return popcount(cell[3])


def vertex_shell_weights(psi):
    """psi: 512-vector = C^64 (v) x C^8 (spinor).  Return weight
    per Hamming-weight shell w=0..6."""
    M = psi.reshape(64, 8)
    w = np.zeros(64)
    for v in range(64):
        w[v] = float(np.sum(np.abs(M[v]) ** 2))
    shells = np.zeros(7)
    for v in range(64):
        shells[popcount(v)] += w[v]
    return shells


def run():
    S = Setup()
    rng = np.random.default_rng(11)
    mask = S.edge_mask()
    configs = {
        "cold": rng.uniform(-0.2, 0.2, (6, 64)) * mask,
        "hot": rand_config(rng, S),
        "hot_sym": rand_config(rng, S, sym=True),
    }
    out = {}
    for name, ph in configs.items():
        rec = {}
        # ---- T1 plaquette flux by latitude
        F = plaquette_fluxes(ph)
        theta = {k: fold(x) for k, x in F.items()}
        abs_by_lat = {l: [] for l in range(-2, 3)}
        sgn_by_lat = {l: 0.0 for l in range(-2, 3)}
        for k, tv_ in theta.items():
            l = plaquette_lat(k)
            abs_by_lat[l].append(abs(tv_))
            sgn_by_lat[l] += tv_
        rec["t1_flux_by_lat"] = {
            str(l): {"n": len(abs_by_lat[l]),
                     "mean_abs": float(np.mean(abs_by_lat[l])),
                     "max_abs": float(np.max(abs_by_lat[l])),
                     "signed_sum": float(sgn_by_lat[l])}
            for l in range(-2, 3)}
        # ---- T2 DT charge by cell latitude
        m, _, _ = dt_charges(ph)
        ch_by_f = {f: [] for f in range(4)}
        for cell, q in m.items():
            ch_by_f[cell_lat(cell)].append(q)
        rec["t2_charge_by_f"] = {
            str(f): {"n": len(ch_by_f[f]),
                     "n_nonzero": int(sum(1 for q in ch_by_f[f] if q != 0)),
                     "sum_abs": float(sum(abs(q) for q in ch_by_f[f])),
                     "net": float(sum(ch_by_f[f]))}
            for f in range(4)}
        # ---- T3 Dirac near-zero modes spatial profile
        D, _ = gauged_graph_dirac(ph)
        H = 1j * D
        H = (H + H.conj().T) / 2
        ev, V = np.linalg.eigh(H)
        order = np.argsort(np.abs(ev))[:16]
        profs = []
        for i in order:
            shells = vertex_shell_weights(V[:, i])
            # equator enhancement: weight on wt=3 vs uniform 20/64
            unif = np.array([1, 6, 15, 20, 15, 6, 1]) / 64.0
            eq_enh = float(shells[3] / unif[3]) if unif[3] else 0.0
            profs.append({
                "eig": float(abs(ev[i])),
                "shell_weights": [float(x) for x in shells],
                "equator_enhancement": eq_enh,
            })
        rec["t3_dirac_profiles"] = profs
        out[name] = rec
    return out


def main():
    result = run()
    out = Path("audits/Q6_THROAT_INTERFACE.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n")
    # console digest
    for cfg, rec in result.items():
        print(f"== {cfg} ==")
        print(" T1 mean|flux| by lat:",
              {l: round(v["mean_abs"], 3)
               for l, v in rec["t1_flux_by_lat"].items()})
        print(" T2 charge by f:",
              {f: (v["n_nonzero"], round(v["sum_abs"], 1))
               for f, v in rec["t2_charge_by_f"].items()})
        eq = [p["equator_enhancement"] for p in rec["t3_dirac_profiles"]]
        print(" T3 equator enh:", [round(x, 2) for x in eq])


if __name__ == "__main__":
    main()
