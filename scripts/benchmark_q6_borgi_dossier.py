#!/usr/bin/env python3
"""Reproducible benchmark for the Q6 Scientific Dossier (Alessio Borgi).

Compares:
1. Q6 ordinary scalar graph Laplacian (L0)
2. Q6 higher-order cellular Hodge Laplacians (Delta_1, Delta_2 on Q6^(2) and Q6^(3))
3. Q6 vector-valued cellular sheaf (flat equivariant & generic curved O(2))
4. 6-regular circulant baseline C_64(1, 5, 17)
5. Controlled degree-preserving rewired null model of Q6

Evaluates:
- Spectral stability (lambda_2, lambda_max, 4-cycle count)
- Diffusion, mixing & oversmoothing on homophilic vs heterophilic signals
- Perturbation sensitivity
- Symmetry preservation (B6 / S6 equivariance)
- Gauge covariance & spectral invariance
- Computational cost (local matrix-free vs dense vs Chebyshev K=1,2,3)
- Vertex vs higher-order propagation

Outputs:
- audits/Q6_BORGI_BENCHMARK.json
- audits/figures/fig1_spectral_diffusion.png
- audits/figures/fig2_chebyshev_error_cost.png
- audits/figures/fig3_perturbation_higher_order.png
"""
from __future__ import annotations

import json
import platform
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import scipy
from scipy.linalg import expm

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from src.q6_cubical_complex import (
    b6_cell_actions,
    cubical_coboundaries_exact,
    hodge_decompose,
    hodge_laplacians,
)
from src.q6_sheaf_mpnn_prototype import (
    certified_orthogonal_spectral_bound,
    chebyshev_filter_local,
    chebyshev_heat_coefficients,
)
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges
from src.q6_vector_sheaf import Q6VectorSheaf


SEED = 20261223
OUT_JSON = REPO / "audits" / "Q6_BORGI_BENCHMARK.json"
FIG_DIR = REPO / "audits" / "figures"


def _circulant_6reg_laplacian(n: int = 64, steps=(1, 5, 17)) -> tuple[np.ndarray, nx.Graph]:
    G = nx.Graph()
    G.add_nodes_from(range(n))
    for u in range(n):
        for s in steps:
            G.add_edge(u, (u + s) % n)
    L = nx.laplacian_matrix(G).toarray().astype(float)
    return L, G


def _rewired_q6_laplacian(rng: np.random.Generator, n_swaps: int = 500) -> tuple[np.ndarray, nx.Graph]:
    G = nx.Graph()
    G.add_nodes_from(range(64))
    for u, v, _ in q6_edges():
        G.add_edge(u, v)
    nx.double_edge_swap(G, nswap=n_swaps, max_tries=n_swaps * 20, seed=int(rng.integers(0, 10**6)))
    L = nx.laplacian_matrix(G).toarray().astype(float)
    return L, G


def _count_4cycles(G: nx.Graph) -> int:
    # Exact count of 4-cycles via A^2 off-diagonal entries: sum_{u<v} C(A^2_{uv}, 2) / 2
    A = nx.adjacency_matrix(G).toarray()
    A2 = A @ A
    total = 0
    n = A.shape[0]
    for u in range(n):
        for v in range(u + 1, n):
            c = int(A2[u, v])
            if c >= 2:
                total += c * (c - 1) // 2
    return total // 2


def main() -> None:
    rng = np.random.default_rng(SEED)
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Build models
    laps_scalar = hodge_laplacians(include_3_cells=True)
    L0_q6 = laps_scalar[0].astype(float)
    L1_q6 = laps_scalar[1].astype(float)
    L2_q6_skel2 = hodge_laplacians(include_3_cells=False)[2].astype(float)
    L2_q6_skel3 = laps_scalar[2].astype(float)

    G_q6 = nx.Graph()
    G_q6.add_nodes_from(range(64))
    for u, v, _ in q6_edges():
        G_q6.add_edge(u, v)

    L_circ, G_circ = _circulant_6reg_laplacian()
    L_rew, G_rew = _rewired_q6_laplacian(rng)

    sheaf_const = Q6VectorSheaf.constant(rank=2)
    sheaf_flat_rot = Q6VectorSheaf.from_edge_transports(
        Q6BinocularSheaf.coordinate_rotations([0.25, -0.4, 0.15, -0.3, 0.5, -0.1]).transports,
        rank=2,
    )
    curved_transports = {
        (u, v): np.linalg.qr(rng.normal(size=(2, 2)))[0]
        for u, v, _ in q6_edges()
    }
    sheaf_curved = Q6VectorSheaf.from_edge_transports(curved_transports, rank=2)

    L0_const = sheaf_const.assemble_laplacians()[0]
    L0_flat_rot = sheaf_flat_rot.assemble_laplacians()[0]
    L0_curved = sheaf_curved.assemble_laplacians()[0]
    L1_curved = sheaf_curved.assemble_laplacians()[1]

    # 2. Spectral summary
    def spec_stats(L: np.ndarray) -> dict[str, float]:
        ev = np.linalg.eigvalsh(L)
        nonzero = ev[ev > 1e-9]
        l_min_pos = float(nonzero[0]) if len(nonzero) else 0.0
        l_max = float(ev[-1])
        return {
            "dim": int(L.shape[0]),
            "n_zero_modes": int(np.sum(ev <= 1e-9)),
            "lambda_min_nonzero": l_min_pos,
            "lambda_max": l_max,
            "condition_number": float(l_max / l_min_pos) if l_min_pos > 0 else float("inf"),
        }

    spectral = {
        "Q6_scalar_L0": {**spec_stats(L0_q6), "four_cycles": _count_4cycles(G_q6)},
        "Q6_scalar_Delta1": spec_stats(L1_q6),
        "Q6_scalar_Delta2_2skel": spec_stats(L2_q6_skel2),
        "Q6_scalar_Delta2_3skel": spec_stats(L2_q6_skel3),
        "Q6_sheaf_flat_rot_L0": spec_stats(L0_flat_rot),
        "Q6_sheaf_curved_L0": spec_stats(L0_curved),
        "Q6_sheaf_curved_Delta1": spec_stats(L1_curved),
        "Circulant_6reg_L0": {**spec_stats(L_circ), "four_cycles": _count_4cycles(G_circ)},
        "Rewired_null_L0": {**spec_stats(L_rew), "four_cycles": _count_4cycles(G_rew)},
    }

    # 3. Diffusion & initial-condition dependence
    # Parity (heterophilic) signal on Q6: (-1)^popcount(v) -> eigenvalue 12 on Q6!
    x_hetero = np.array([1.0 if bin(v).count("1") % 2 == 0 else -1.0 for v in range(64)])
    x_hetero /= np.linalg.norm(x_hetero)
    # Homophilic (low-freq) signal: coordinate x_0 - 0.5
    x_homo = np.array([1.0 if (v & 1) else -1.0 for v in range(64)])
    x_homo /= np.linalg.norm(x_homo)
    x_rand = rng.normal(size=64)
    x_rand /= np.linalg.norm(x_rand)

    # Vector signals (64, 2)
    xv_hetero = np.column_stack([x_hetero, -x_hetero]) / np.sqrt(2.0)
    xv_rand = rng.normal(size=(64, 2))
    xv_rand /= np.linalg.norm(xv_rand)

    ts = np.linspace(0.0, 1.5, 16)
    diffusion = {}
    for name, L, x0 in [
        ("Q6_scalar_homo", L0_q6, x_homo),
        ("Q6_scalar_hetero", L0_q6, x_hetero),
        ("Circulant_hetero", L_circ, x_hetero),
        ("Rewired_hetero", L_rew, x_hetero),
        ("Q6_sheaf_flat_rot_hetero", L0_flat_rot, xv_hetero.reshape(-1)),
        ("Q6_sheaf_curved_hetero", L0_curved, xv_hetero.reshape(-1)),
    ]:
        norms = []
        dirichlet = []
        for t in ts:
            xt = expm(-t * L) @ x0
            nrm = float(np.linalg.norm(xt))
            norms.append(nrm)
            dirichlet.append(float((xt @ (L @ xt)) / (nrm**2 + 1e-15)))
        diffusion[name] = {
            "t": ts.tolist(),
            "norm_retention": norms,
            "dirichlet_energy": dirichlet,
        }

    # Higher-order harmonic 2-form retention
    x2_rand = rng.normal(size=240)
    harm2 = hodge_decompose(2, x2_rand, include_3_cells=False)["harmonic"]
    harm2 /= np.linalg.norm(harm2)
    ret_2skel = [float(np.linalg.norm(expm(-t * L2_q6_skel2) @ harm2)) for t in ts]
    ret_3skel = [float(np.linalg.norm(expm(-t * L2_q6_skel3) @ harm2)) for t in ts]
    diffusion["Q6_harmonic_2form_2skel"] = {"t": ts.tolist(), "norm_retention": ret_2skel}
    diffusion["Q6_harmonic_2form_3skel"] = {"t": ts.tolist(), "norm_retention": ret_3skel}

    # 4. Perturbation sensitivity
    epsilons = [1e-3, 1e-2, 1e-1]
    perturb = {}
    t_eval = 0.25
    for name, L, x0 in [
        ("Q6_scalar", L0_q6, x_rand),
        ("Circulant_6reg", L_circ, x_rand),
        ("Rewired_null", L_rew, x_rand),
        ("Q6_sheaf_curved", L0_curved, xv_rand.reshape(-1)),
    ]:
        ev_base = np.linalg.eigvalsh(L)
        y_base = expm(-t_eval * L) @ x0
        spec_shifts = []
        out_shifts = []
        for eps in epsilons:
            P = rng.normal(size=L.shape)
            P = 0.5 * (P + P.T)
            P /= np.linalg.norm(P, ord="fro")
            L_p = L + eps * np.linalg.norm(L, ord="fro") * P
            ev_p = np.linalg.eigvalsh(L_p)
            y_p = expm(-t_eval * L_p) @ x0
            spec_shifts.append(float(np.linalg.norm(ev_p - ev_base) / np.linalg.norm(ev_base)))
            out_shifts.append(float(np.linalg.norm(y_p - y_base) / np.linalg.norm(y_base)))
        perturb[name] = {
            "epsilons": epsilons,
            "relative_spectral_shift": spec_shifts,
            "relative_output_shift": out_shifts,
        }

    # 5. Symmetry preservation (B6) & Gauge covariance
    p0, _, _, _ = b6_cell_actions((2, 0, 1, 5, 3, 4), (1, 0, 1, 0, 0, 1))
    R0 = np.kron(p0.astype(float), np.eye(2))
    sym_errors = {
        "Q6_scalar_B6": float(np.linalg.norm(L0_q6 @ p0 - p0 @ L0_q6, "fro") / np.linalg.norm(L0_q6, "fro")),
        "Q6_const_sheaf_B6": float(np.linalg.norm(L0_const @ R0 - R0 @ L0_const, "fro") / np.linalg.norm(L0_const, "fro")),
        "Q6_curved_sheaf_B6": float(np.linalg.norm(L0_curved @ R0 - R0 @ L0_curved, "fro") / np.linalg.norm(L0_curved, "fro")),
        "Circulant_6reg_B6": float(np.linalg.norm(L_circ @ p0 - p0 @ L_circ, "fro") / np.linalg.norm(L_circ, "fro")),
        "Rewired_null_B6": float(np.linalg.norm(L_rew @ p0 - p0 @ L_rew, "fro") / np.linalg.norm(L_rew, "fro")),
    }

    gv = [np.linalg.qr(rng.normal(size=(2, 2)))[0] for _ in range(64)]
    ge = [np.linalg.qr(rng.normal(size=(2, 2)))[0] for _ in range(192)]
    gf = [np.linalg.qr(rng.normal(size=(2, 2)))[0] for _ in range(240)]
    sheaf_gauged = sheaf_curved.apply_gauge(gv, ge, gf)
    L0_gauged = sheaf_gauged.assemble_laplacians()[0]
    gauge_spec_err = float(np.max(np.abs(np.linalg.eigvalsh(L0_gauged) - np.linalg.eigvalsh(L0_curved))))

    # 6. Computational cost & Chebyshev approximation error
    lmax_0 = certified_orthogonal_spectral_bound(0)
    x_exact_heat = (expm(-0.25 * L0_curved) @ xv_rand.reshape(-1)).reshape(64, 2)
    cheb_bench = []
    for K in (1, 2, 3, 5, 8):
        theta = chebyshev_heat_coefficients(0.25, K, lmax_0)
        t0 = time.perf_counter()
        for _ in range(50):
            y_c = chebyshev_filter_local(sheaf_curved, 0, xv_rand, theta, lambda_max=lmax_0)
        dt_ms = (time.perf_counter() - t0) * 1000.0 / 50.0
        rel_err = float(np.linalg.norm(y_c - x_exact_heat) / np.linalg.norm(x_exact_heat))
        cheb_bench.append({"K": K, "rel_error_vs_expm": rel_err, "time_ms": dt_ms})

    t0 = time.perf_counter()
    for _ in range(50):
        _ = expm(-0.25 * L0_curved) @ xv_rand.reshape(-1)
    expm_ms = (time.perf_counter() - t0) * 1000.0 / 50.0

    # 7. Save JSON
    report = {
        "benchmark": "Q6_BORGI_DOSSIER_SYNTHETIC",
        "epistemic_status": "NUMERIC (synthetic benchmark, fixed seed, no external dataset)",
        "seed": SEED,
        "environment": {
            "python": platform.python_version(),
            "numpy": np.__version__,
            "scipy": scipy.__version__,
            "networkx": nx.__version__,
        },
        "spectral": spectral,
        "diffusion": diffusion,
        "perturbation_sensitivity": perturb,
        "symmetry_equivariance_errors": sym_errors,
        "gauge_spectral_invariance_max_error": gauge_spec_err,
        "chebyshev_benchmark": {
            "t": 0.25,
            "lambda_max": lmax_0,
            "expm_time_ms": expm_ms,
            "orders": cheb_bench,
        },
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(report, indent=2) + "\n")

    # 8. Generate 3 crisp figures for the Italian PDF dossier
    plt.rcParams.update({"font.size": 10, "figure.dpi": 200})

    # Fig 1: Diffusion on heterophilic signal + higher-order harmonic 2-forms
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))
    for label, key, style in [
        ("Q6 Scalare (omofilico)", "Q6_scalar_homo", "-o"),
        ("Q6 Scalare (eterofilico)", "Q6_scalar_hetero", "--s"),
        ("Q6 Sheaf Curvo O(2) (eterofilico)", "Q6_sheaf_curved_hetero", "-^"),
        ("Null Rewired (eterofilico)", "Rewired_hetero", ":d"),
    ]:
        ax1.plot(ts, diffusion[key]["norm_retention"], style, markersize=4, label=label)
    ax1.set_title("Diffusione del segnale: scalare vs cellular sheaf")
    ax1.set_xlabel("Tempo di diffusione t")
    ax1.set_ylabel("Norma residua ||x(t)|| / ||x(0)||")
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=8)

    ax2.plot(ts, ret_2skel, "-o", markersize=4, label="2-scheletro Q6^(2) (b2 = 111)")
    ax2.plot(ts, ret_3skel, "--s", markersize=4, label="3-scheletro Q6^(3) (b2 = 0)")
    ax2.set_title("2-forme armoniche sotto diffusione di Hodge Delta_2")
    ax2.set_xlabel("Tempo di diffusione t")
    ax2.set_ylabel("Norma residua ||h(t)|| / ||h(0)||")
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_spectral_diffusion.png", bbox_inches="tight")
    plt.close(fig)

    # Fig 2: Chebyshev error & runtime
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))
    ks = [c["K"] for c in cheb_bench]
    errs = [c["rel_error_vs_expm"] for c in cheb_bench]
    times = [c["time_ms"] for c in cheb_bench]
    ax1.semilogy(ks, errs, "-o", color="#1f77b4", linewidth=2)
    ax1.set_title("Errore di approssimazione Chebyshev vs expm(-t L)")
    ax1.set_xlabel("Grado polinomiale K")
    ax1.set_ylabel("Errore relativo L2 (scala log)")
    ax1.grid(True, which="both", alpha=0.3)

    ax2.bar([f"Cheb K={k}" for k in ks] + ["expm (denso)"], times + [expm_ms],
            color=["#2ca02c"] * len(ks) + ["#d62728"])
    ax2.set_title("Costo computazionale locale vs expm denso")
    ax2.set_ylabel("Tempo medio per chiamata (ms)")
    ax2.tick_params(axis="x", rotation=25)
    ax2.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_chebyshev_error_cost.png", bbox_inches="tight")
    plt.close(fig)

    # Fig 3: Perturbation sensitivity & 4-cycle count comparison
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))
    for label, key in [
        ("Q6 Scalare", "Q6_scalar"),
        ("Q6 Sheaf Curvo O(2)", "Q6_sheaf_curved"),
        ("Circulante 6-regolare", "Circulant_6reg"),
        ("Null Rewired", "Rewired_null"),
    ]:
        ax1.loglog(epsilons, perturb[key]["relative_output_shift"], "-o", label=label)
    ax1.set_title("Sensibilità dell'operatore di diffusione alle perturbazioni")
    ax1.set_xlabel("Ampiezza perturbazione epsilon")
    ax1.set_ylabel("Shift relativo dell'output")
    ax1.grid(True, which="both", alpha=0.3)
    ax1.legend(fontsize=8)

    models_4c = ["Q6 (cubico)", "Circulante 6-reg", "Null Rewired"]
    counts_4c = [
        spectral["Q6_scalar_L0"]["four_cycles"],
        spectral["Circulant_6reg_L0"]["four_cycles"],
        spectral["Rewired_null_L0"]["four_cycles"],
    ]
    ax2.bar(models_4c, counts_4c, color=["#1f77b4", "#ff7f0e", "#7f7f7f"])
    ax2.set_title("Numero di 4-cicli (quadrati) a parità di grado (N=64, deg=6)")
    ax2.set_ylabel("Conteggio 4-cicli")
    for i, v in enumerate(counts_4c):
        ax2.text(i, v + 5, str(v), ha="center", fontweight="bold")
    ax2.grid(True, axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_perturbation_higher_order.png", bbox_inches="tight")
    plt.close(fig)

    print(f"Wrote {OUT_JSON} and 3 figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
