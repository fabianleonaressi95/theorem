#!/usr/bin/env python3
"""T194: conservative thin-film dynamics on the Q6 carrier.

Discrete analogue of the lubrication equation of Duruk-Boujo-Sellier
(Fluids 6(9):318, 2021): a scalar film thickness h_v(t) > 0 on the
64 Q6 vertices, transported by edge fluxes that conserve mass exactly.

Scheme (graph Cahn-Hilliard / thin-film form):
    dh_i/dt = sum_j K_ij (mu_j - mu_i)          (i,j edge-adjacent)
    mu_v   = V_v + eps * h_v
Flux J_{i->j} = K_ij (mu_i - mu_j) is antisymmetric, hence
    d/dt sum_v h_v = 0   exactly (to machine precision).

Geometric inputs per vertex v (aggregated from the T190 Cartan data):
    kappa_v : mean incident face holonomy angle   (curvature charge)
    tau_v   : mean incident |T|                   (torsion charge)
    t2_v    : mean incident |T|^2
    r_v     : |X_v|                               (metric radius)
    shell_v : rep index 0..7, sign_v : 0..7

Tests:
  A. Linear-response steady state: connected graph => mu = const =>
     h* = (c - V)/eps, c fixed by total mass.  Exact closed form.
     For each potential V in {kappa,-kappa,tau,-tau,t2,r,-r} report
     the steady profile's per-shell means and its correlation with
     every observable: does the film evacuate the high-curvature caps
     (paper's high->low curvature migration) or accumulate there?
  B. Positivity: h* may go negative for large |V|/eps -- flagged.
  C. Metric mobility: K_ij = w_ij with w_ij = 1/|X_i-X_j| vs uniform;
     steady state of the *metric* problem differs because K-weighted
     Laplacian null space is still constants -> same h* for linear mu.
     Report that the mobility choice does NOT change the linear
     steady state (only the dynamics), verified numerically.
  D. Nonlinear lubrication: dh/dt = div( h_face^3 grad mu ),
     mu = V + eps*h, explicit Euler, small dt; verify mass conserved
     and positivity preserved; report final profile vs linear h*.

Outputs audits/Q6_THIN_FILM.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_q6_discrete_cartan as DC


def vertex_observables(X, data):
    """Aggregate the 240 face observables onto the 64 vertices."""
    squares = data["squares"]
    hang = data["curvature_angles"]
    tnorm = np.linalg.norm(data["torsions"], axis=1)
    t2 = tnorm ** 2
    n_inc = np.zeros(64)
    kappa = np.zeros(64)
    tau = np.zeros(64)
    tt2 = np.zeros(64)
    for sq, ha, tn, t_ in zip(squares, hang, tnorm, t2):
        for v in sq:
            n_inc[v] += 1
            kappa[v] += ha
            tau[v] += tn
            tt2[v] += t_
    kappa /= n_inc
    tau /= n_inc
    tt2 /= n_inc
    r = np.linalg.norm(X, axis=1)
    shell = np.repeat(np.arange(8), 8)
    sign = np.tile(np.arange(8), 8)
    return {"kappa": kappa, "tau": tau, "t2": tt2, "r": r,
            "shell": shell, "sign": sign, "n_inc": n_inc}


def adjacency(edges):
    """Symmetric adjacency + edge list for the 64-vertex Q6 graph."""
    adj = [[] for _ in range(64)]
    pairs = []
    for g, h, _ax in edges:
        g, h = int(g), int(h)
        adj[g].append(h)
        adj[h].append(g)
        pairs.append((g, h))
    return adj, pairs


def laplacian_apply(adj, w, x):
    """(L_w x)_i = sum_j w_ij (x_j - x_i)."""
    out = np.zeros_like(x)
    for i, nbrs in enumerate(adj):
        s = 0.0
        for j in nbrs:
            s += w[(min(i, j), max(i, j))] * (x[j] - x[i])
        out[i] = s
    return out


def steady_linear(V, mass, eps=1.0):
    """h* = (c - V)/eps with sum h* = mass  =>  c = (mass*eps + sum V)/64."""
    c = (mass * eps + V.sum()) / 64.0
    return (c - V) / eps


def corr(a, b):
    a = a - a.mean()
    b = b - b.mean()
    d = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a @ b / d) if d > 0 else 0.0


def per_shell_mean(h):
    return [float(h[8 * k:8 * k + 8].mean()) for k in range(8)]


def run():
    X, edges = DC.reconstruct_seed()
    E = DC.spatial_coframes(X)
    data = DC.build_discrete_cartan(X, edges, E)
    obs = vertex_observables(X, data)
    adj, pairs = adjacency(edges)

    # edge weights: uniform vs metric 1/|dX|
    w_uni = {(min(g, h), max(g, h)): 1.0 for g, h in pairs}
    w_met = {(min(g, h), max(g, h)):
             1.0 / max(np.linalg.norm(X[g] - X[h]), 1e-12)
             for g, h in pairs}

    potentials = {
        "kappa": obs["kappa"], "-kappa": -obs["kappa"],
        "tau": obs["tau"], "-tau": -obs["tau"],
        "t2": obs["t2"], "-t2": -obs["t2"],
        "r": obs["r"], "-r": -obs["r"],
    }
    mass = 64.0  # mean thickness 1
    eps = 1.0

    linear = {}
    for name, V in potentials.items():
        h = steady_linear(V, mass, eps)
        linear[name] = {
            "h_star": h,
            "per_shell_mean": per_shell_mean(h),
            "min": float(h.min()), "max": float(h.max()),
            "positive": bool(h.min() > 0),
            "corr_with": {
                k: corr(h, obs[k]) for k in
                ("kappa", "tau", "t2", "r")},
        }

    # ---------- C: mobility does not change the linear steady state ----
    # dh/dt = L_w mu, mu = V + eps h.  Steady state L_w mu = 0 on a
    # connected graph <=> mu constant <=> same h* for ANY positive w.
    # Verify numerically by integrating both to stationarity.
    def integrate(w, V, h0, T=200.0, dt=0.02):
        h = h0.copy()
        n = int(T / dt)
        for _ in range(n):
            mu = V + eps * h
            h = h + dt * laplacian_apply(adj, w, mu)
        return h

    rng = np.random.default_rng(7)
    h0 = 1.0 + 0.01 * rng.standard_normal(64)
    V0 = obs["kappa"]
    h_uni = integrate(w_uni, V0, h0)
    h_met = integrate(w_met, V0, h0)
    mobility_check = {
        "uniform_vs_metric_steady_rel_diff":
            float(np.linalg.norm(h_uni - h_met)
                  / np.linalg.norm(h_uni)),
        "mass_drift_uniform":
            float(abs(h_uni.sum() - h0.sum())),
        "mass_drift_metric":
            float(abs(h_met.sum() - h0.sum())),
        "h_uni_vs_closed_form_rel_diff":
            float(np.linalg.norm(h_uni - steady_linear(V0, h0.sum(), eps))
                  / np.linalg.norm(h_uni)),
    }

    # ---------- D: nonlinear lubrication h^3 mobility ------------------
    # J_{ij} = -h_face^3 (mu_j - mu_i)/|e|  => conservative by
    # antisymmetry; h_face = arithmetic mean of endpoint h.
    def integrate_h3(wlen, V, h0, T=400.0, dt=0.002):
        h = h0.copy()
        n = int(T / dt)
        min_h = h.min()
        for _ in range(n):
            mu = V + eps * h
            flux = np.zeros(64)
            for g, hnb in pairs:
                hf = 0.5 * (h[g] + h[hnb])
                mob = max(hf, 0.0) ** 3
                # flux g->hnb = -mob * wlen * (mu[hnb]-mu[g])
                f = -mob * wlen[(min(g, hnb), max(g, hnb))] * \
                    (mu[hnb] - mu[g])
                flux[g] -= f
                flux[hnb] += f
            h_new = h + dt * flux
            if h_new.min() < 0:
                # clip and report: positivity not guaranteed by Euler
                min_h = min(min_h, float(h_new.min()))
                h_new = np.maximum(h_new, 1e-9)
            h = h_new
        return h, min_h

    wlen = {(min(g, h), max(g, h)):
            1.0 / max(np.linalg.norm(X[g] - X[h]), 1e-12)
            for g, h in pairs}
    h_h3, min_seen = integrate_h3(wlen, obs["kappa"], h0)
    h_lin = steady_linear(obs["kappa"], h0.sum(), eps)
    nonlinear = {
        "final_min_h": float(h_h3.min()),
        "worst_min_during_run": min_seen,
        "mass_drift": float(abs(h_h3.sum() - h0.sum())),
        "corr_with_kappa": corr(h_h3, obs["kappa"]),
        "corr_with_linear_hstar": corr(h_h3, h_lin),
        "per_shell_mean": per_shell_mean(h_h3),
    }

    out = {
        "model": "dh/dt = L_K (V + eps h) on Q6 graph; "
                 "J_ij = K_ij(mu_j-mu_i) antisymmetric => mass conserved",
        "vertex_observables_summary": {
            k: {"mean": float(obs[k].mean()),
                "std": float(obs[k].std()),
                "min": float(obs[k].min()),
                "max": float(obs[k].max())}
            for k in ("kappa", "tau", "t2", "r")},
        "linear_steady_states": {
            name: {k: v for k, v in d.items() if k != "h_star"}
            for name, d in linear.items()},
        "mobility_invariance": mobility_check,
        "nonlinear_h3": nonlinear,
    }
    # store h* vectors separately (large) only for reference cases
    out["hstar_kappa"] = linear["kappa"]["h_star"].tolist()
    out["hstar_r"] = linear["r"]["h_star"].tolist()

    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_THIN_FILM.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps(out, indent=2)[:9000])


if __name__ == "__main__":
    run()
