#!/usr/bin/env python3
"""T195: positivity barrier + sign-resolved film structure on Q6.

Two upgrades over T194:

A. Logarithmic barrier.  Chemical potential
       mu_v = V_v + eps*h_v - mu_b/h_v
   derives from  F = sum_v [V_v h_v + (eps/2) h_v^2 - mu_b log h_v].
   Steady state on a connected graph: mu = Lambda (const), giving the
   closed form
       h*_v = [(Lambda - V_v) + sqrt((V_v - Lambda)^2 + 4 eps mu_b)]
              / (2 eps)   > 0   ALWAYS.
   Lambda fixed by total mass via bisection.  Along the dynamics
   dh/dt = L_K mu the free energy dissipates:
       dF/dt = mu^T L_K mu <= 0   (L_K negative semidefinite).
   Verified numerically.  Tested with generic mixed potentials so the
   positivity mechanism is shown not to be tuned to kappa.

B. Sign-resolved torsion.  T194 vertex observables are constant
   within each shell (sign symmetry), so the steady film had no
   angular structure.  Here each face torsion vector T_f (defined in
   the face base frame) is transported to every corner vertex frame
   via the accumulated link product P_corner, then projected on the
   radial direction Xhat_v:
       tau_radial[v] = mean_{f ni v} (P_{v<-base} T_f) . Xhat_v .
   This scalar is odd under global inversion s -> -s and can resolve
   the 8 sign sectors inside each shell.  We report its within-shell
   variance; if nonzero, h* built from it has intra-shell structure.

Outputs audits/Q6_FILM_BARRIER_SIGN.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_q6_discrete_cartan as DC
from scripts.audit_q6_thin_film import (vertex_observables,
                                        adjacency, laplacian_apply,
                                        steady_linear, corr,
                                        per_shell_mean)

I3 = np.eye(3)


def oriented_links(data):
    """Return a function oriented_edge(a,b) -> (U, theta) like DC."""
    links = data["links"]
    ce = data["coframe_edges"]
    eidx = data["edge_index"]

    def oe(a, b):
        if a < b:
            i = eidx[(a, b)]
            return links[i], ce[i]
        i = eidx[(b, a)]
        return links[i].T, -links[i] @ ce[i]
    return oe


def corner_frames_and_torsion(data):
    """Per square: base-frame torsion T_f and P_corner[v] for each of
    the 4 corners (P maps base-frame vectors into the corner frame)."""
    oe = oriented_links(data)
    out = []  # (square, T_f, {vertex: P})
    for sq in data["squares"]:
        P = I3.copy()
        T = np.zeros(3)
        cornerP = {}
        for k, (a, b) in enumerate(zip(sq, sq[1:] + sq[:1])):
            cornerP[int(a)] = P.copy()
            U, th = oe(int(a), int(b))
            T += P.T @ th
            P = U @ P
        # last corner v3 gets P after 3 edges; the 4th corner's frame is
        # reached after the closing edge, but we only need vertices that
        # appear; sq vertices each appear as 'a' exactly once.
        out.append((sq, T, cornerP))
    return out


def axis_of(Hm):
    w, V = np.linalg.eig(Hm)
    i = int(np.argmin(np.abs(w - 1.0)))
    a = np.real(V[:, i])
    n = np.linalg.norm(a)
    return a / n if n > 1e-9 else np.zeros(3)


def chirality_observables(data):
    """chi_f = T_f . axis(H_f): pseudoscalar (polar . axial).  Odd
    under parity/reflection, so it CAN resolve the 8 sign sectors.
    chi_v = mean over the 15 incident faces."""
    chi_v = np.zeros(64)
    cnt = np.zeros(64)
    chi_f = []
    for sq, Tf, Hf, ha in zip(data["squares"], data["torsions"],
                              data["holonomies"],
                              data["curvature_angles"]):
        ax = np.zeros(3) if ha < 1e-8 else axis_of(Hf)
        chi = float(Tf @ ax)
        chi_f.append(chi)
        for v in sq:
            chi_v[v] += chi
            cnt[v] += 1
    return chi_v / cnt, np.asarray(chi_f)


def sign_resolved_observables(X, data):
    """tau_radial[v]: torsion projected on radial dir, per vertex."""
    squares = data["squares"]
    acc = np.zeros(64)
    cnt = np.zeros(64)
    for sq, T, cornerP in corner_frames_and_torsion(data):
        for v, P in cornerP.items():
            xhat = X[v] / np.linalg.norm(X[v])
            t_v = P @ T          # T_f expressed in v's frame
            acc[v] += float(t_v @ xhat)
            cnt[v] += 1
    acc /= cnt
    return acc


def barrier_steady(V, mass, eps, mu_b):
    """Solve Lambda s.t. sum_v h*(Lambda) = mass by bisection."""
    def h_of(Lam):
        d = V - Lam
        return ( -d + np.sqrt(d * d + 4.0 * eps * mu_b)) / (2.0 * eps)
    lo, hi = V.min() - 10.0, V.max() + 10.0
    # h increases with Lambda; bracket
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if h_of(mid).sum() < mass:
            lo = mid
        else:
            hi = mid
    Lam = 0.5 * (lo + hi)
    return h_of(Lam), Lam


def free_energy(h, V, eps, mu_b):
    return float(np.sum(V * h + 0.5 * eps * h * h
                        - mu_b * np.log(h)))


def run():
    X, edges = DC.reconstruct_seed()
    E = DC.spatial_coframes(X)
    data = DC.build_discrete_cartan(X, edges, E)
    obs = vertex_observables(X, data)
    adj, pairs = adjacency(edges)
    w_uni = {(min(g, h), max(g, h)): 1.0 for g, h in pairs}

    # ---------- B: sign-resolved observables ---------------------------
    tau_rad = sign_resolved_observables(X, data)
    chi_v, chi_f = chirality_observables(data)
    shell = obs["shell"]
    within = []
    for k in range(8):
        vals = tau_rad[8 * k:8 * k + 8]
        cvals = chi_v[8 * k:8 * k + 8]
        within.append({"shell": k,
                       "tau_radial_std": float(vals.std()),
                       "chi_mean": float(cvals.mean()),
                       "chi_std": float(cvals.std()),
                       "chi_min": float(cvals.min()),
                       "chi_max": float(cvals.max())})
    # correlation of tau_rad with position sign structure: split each
    # shell by sign parity (even vs odd number of minus signs)
    parity_split = {}
    for k in range(8):
        idx = np.arange(8 * k, 8 * k + 8)
        # sign index s in 0..7 encodes (sx,sy,sz) with sx slowest;
        # parity = popcount(s) mod 2 is a crude chiral split
        par = np.array([bin(int(s)).count("1") % 2 for s in
                        np.tile(np.arange(8), 1)][:8])
        # vertices in shell k are contiguous: their sign indices are
        # obs['sign'][8k:8k+8] = 0..7 in order
        sg = obs["sign"][8 * k:8 * k + 8].astype(int)
        par = np.array([bin(int(s)).count("1") % 2 for s in sg])
        even = tau_rad[idx][par == 0]
        odd = tau_rad[idx][par == 1]
        parity_split[k] = {
            "chi_even_mean": (float(chi_v[idx][par == 0].mean())
                              if (par == 0).any() else None),
            "chi_odd_mean": (float(chi_v[idx][par == 1].mean())
                             if (par == 1).any() else None),
            "chi_even_odd_diff": (
                float(chi_v[idx][par == 0].mean()
                      - chi_v[idx][par == 1].mean())
                if (par == 0).any() and (par == 1).any() else None)}

    # ---------- A: barrier steady states --------------------------------
    mass = 64.0
    eps, mu_b = 1.0, 0.05
    potentials = {
        "kappa": obs["kappa"], "tau": obs["tau"],
        "r": obs["r"], "tau_radial": tau_rad, "chi": chi_v,
        "mixed": 0.5 * obs["kappa"] + 0.3 * obs["tau"]
                 - 0.2 * obs["r"],
        "kappa_plus_chi": obs["kappa"] + 0.5 * chi_v,
    }
    barrier = {}
    for name, V in potentials.items():
        h, Lam = barrier_steady(V, mass, eps, mu_b)
        barrier[name] = {
            "Lambda": float(Lam),
            "min_h": float(h.min()), "max_h": float(h.max()),
            "mass": float(h.sum()),
            "positive": bool(h.min() > 0),
            "per_shell_mean": per_shell_mean(h),
            "within_shell_std_max": float(
                max(np.std(h[8 * k:8 * k + 8]) for k in range(8))),
            "corr_with_kappa": corr(h, obs["kappa"]),
            "corr_with_tau_radial": corr(h, tau_rad),
            "corr_with_chi": corr(h, chi_v),
        }

    # ---------- energy dissipation check --------------------------------
    # integrate dh/dt = L_K mu for V=kappa, monitor F
    V = obs["kappa"]
    rng = np.random.default_rng(11)
    h = 1.0 + 0.05 * rng.standard_normal(64)
    h = np.maximum(h, 0.2)
    h *= mass / h.sum()
    dt = 0.01
    F_hist = []
    for step in range(4000):
        mu = V + eps * h - mu_b / h
        h = h + dt * laplacian_apply(adj, w_uni, mu)
        if h.min() <= 0:
            break
        if step % 200 == 0:
            F_hist.append(free_energy(h, V, eps, mu_b))
    F_hist.append(free_energy(h, V, eps, mu_b))
    dissip = {
        "steps": step + 1,
        "stopped_early_positive": bool(h.min() <= 0),
        "F_first": F_hist[0], "F_last": F_hist[-1],
        "F_monotone_decreasing": bool(
            all(F_hist[i + 1] <= F_hist[i] + 1e-9
                for i in range(len(F_hist) - 1))),
        "final_min_h": float(h.min()),
        "final_mass_drift": float(abs(h.sum() - mass)),
    }

    out = {
        "barrier": {"eps": eps, "mu_b": mu_b,
                    "model": "mu = V + eps h - mu_b/h; "
                             "h* = ((Lam-V)+sqrt((V-Lam)^2+4 eps mu_b))/2eps"},
        "sign_resolved": {
            "tau_radial_per_shell": within,
            "chi_face_stats": {"mean": float(chi_f.mean()),
                               "std": float(chi_f.std()),
                               "min": float(chi_f.min()),
                               "max": float(chi_f.max())},
            "parity_split": {str(k): v for k, v in
                             parity_split.items()},
            "tau_radial_summary": {
                "mean": float(tau_rad.mean()),
                "std": float(tau_rad.std()),
                "min": float(tau_rad.min()),
                "max": float(tau_rad.max())},
        },
        "barrier_steady_states": barrier,
        "energy_dissipation": dissip,
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_FILM_BARRIER_SIGN.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:9500])


if __name__ == "__main__":
    run()
