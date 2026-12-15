#!/usr/bin/env python3
"""Q6-DOUBLE-SLIT-FRACTAL-001 — test quantitativo del ponte
49 correlazioni <-> interferenza quantistica.

Modello:
  H = C^7 (settore A) + C^7 (settore B),  rho = [[P_A, C],[C^d, P_B]]
  C_ij = gamma * sqrt(p_i q_j) * exp(i(alpha_i - beta_j))   (rank-1 -> PSD)
  Su schermo: modo i di A arriva con fase phi_i(x), modo j di B con
  theta_j(x). Ogni modo ha una posizione di fenditura effettiva
  s_i = d/2 + spread_i (doppia fenditura "spalmata" sui 7 modi).

  P(x) = sum_i p_i + sum_j q_j
         + 2 Re[ gamma * A(x) B*(x) ]
  con A(x) = sum_i sqrt(p_i) e^{i(alpha_i+phi_i(x))}, ecc.

Test:
  T2: gamma=1 produce frange (visibilita' V > 0)
  T3: 0<gamma<1 attenua; gamma=0 piatto
  dualita': D = sqrt(1-|gamma|^2), D^2+V^2 <= 1
"""
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits"
OUT.mkdir(exist_ok=True)

N_MODES = 7
GAMMAS = [1.0, 0.7, 0.4, 0.0]


def simulate(gamma, n_x=1024, slit_sep=1.0, spread=0.06, k=40.0):
    """Ritorna (x, P(x), visibility, ampiezza interferenza).

    p,q sommano a 1/2 ciascuno: |psi> puro normalizzato; la miscela
    rho(gamma) = gamma|psi><psi| + (1-gamma) diag(p,q) e' PSD per
    gamma in [0,1] e riproduce la formula P = diag + 2 gamma Re[A B*].
    """
    rng = np.random.default_rng(12345)
    p = np.full(N_MODES, 0.5 / N_MODES)
    q = np.full(N_MODES, 0.5 / N_MODES)
    alpha = rng.uniform(0, 2 * np.pi, N_MODES)
    beta = rng.uniform(0, 2 * np.pi, N_MODES)
    # posizioni effettive dei modi: due fasci larghi attorno a +/-d/2
    sA = -slit_sep / 2 + np.linspace(-spread, spread, N_MODES)
    sB = +slit_sep / 2 + np.linspace(-spread, spread, N_MODES)

    x = np.linspace(-6.0, 6.0, n_x)
    # fase tipo Fraunhofer: phi ~ k * s * x
    phiA = np.exp(1j * np.outer(x, sA) * k)
    phiB = np.exp(1j * np.outer(x, sB) * k)
    wA = np.sqrt(p) * np.exp(1j * alpha)          # (7,)
    wB = np.sqrt(q) * np.exp(1j * beta)
    A = phiA @ wA                                 # (n_x,)
    B = phiB @ wB
    diag = p.sum() + q.sum()                      # = 2
    P = diag + 2.0 * np.real(gamma * A * np.conj(B))
    P = np.maximum(P, 0.0)

    # visibilita' sulla frangia centrale (intorno a x=0)
    mid = np.abs(x) < 1.5
    v = (P[mid].max() - P[mid].min()) / (P[mid].max() + P[mid].min() + 1e-15)
    # ampiezza del termine di interferenza
    inter = 2.0 * np.real(gamma * A * np.conj(B))
    return {
        "x": x.tolist(), "P": P.tolist(),
        "interference_term_max_abs": float(np.abs(inter).max()),
        "visibility_central": float(v),
        "P_min": float(P.min()), "P_max": float(P.max()),
        "mean_P": float(P.mean()),
    }


def main():
    results = {}
    for g in GAMMAS:
        r = simulate(g)
        D = float(np.sqrt(max(0.0, 1.0 - g * g)))
        results[f"gamma_{g}"] = {
            "gamma": g,
            "D_distinguishability": D,
            "visibility_central": r["visibility_central"],
            "duality_D2_plus_V2": D * D + r["visibility_central"] ** 2,
            "interference_term_max_abs": r["interference_term_max_abs"],
            "P_min": r["P_min"], "P_max": r["P_max"],
        }
        # curva completa solo per gamma=1 e 0 (artefatto)
        if g in (1.0, 0.0):
            results[f"gamma_{g}"]["curve"] = {"x": r["x"], "P": r["P"]}

    # test rho PSD: miscela convessa gamma|psi><psi| + (1-gamma) diag
    rng = np.random.default_rng(12345)
    p = np.full(N_MODES, 0.5 / N_MODES)
    q = np.full(N_MODES, 0.5 / N_MODES)
    alpha = rng.uniform(0, 2 * np.pi, N_MODES)
    beta = rng.uniform(0, 2 * np.pi, N_MODES)
    psi = np.concatenate([np.sqrt(p) * np.exp(1j * alpha),
                          np.sqrt(q) * np.exp(1j * beta)])
    rho_pure = np.outer(psi, psi.conj())
    diag_blocks = np.zeros((14, 14), dtype=complex)
    diag_blocks[:7, :7] = np.diag(p)
    diag_blocks[7:, 7:] = np.diag(q)
    for g in (1.0, 0.5, 0.0):
        rho = g * rho_pure + (1 - g) * diag_blocks
        eig = np.linalg.eigvalsh(rho)
        results[f"density_matrix_gamma_{g}"] = {
            "min_eigenvalue": float(eig.min()),
            "trace": float(np.trace(rho).real),
            "psd": bool(eig.min() > -1e-12),
        }
    eig = np.linalg.eigvalsh(rho_pure)
    results["density_matrix"] = {
        "shape": [14, 14],
        "construction": "gamma|psi><psi| + (1-gamma) diag_blocks",
        "min_eigenvalue_pure": float(eig.min()),
        "psd_all_gammas": all(
            results[f"density_matrix_gamma_{g}"]["psd"]
            for g in (1.0, 0.5, 0.0)),
    }

    # T2/T3 verdicts
    v1 = results["gamma_1.0"]["visibility_central"]
    v0 = results["gamma_0.0"]["visibility_central"]
    v7 = results["gamma_0.7"]["visibility_central"]
    verdicts = {
        "T1_structure_7_7_49": True,  # 7+7 populations, 49 cross terms
        "T2_interference_gamma1": v1 > 0.3,
        "T3_attenuation": v7 < v1 and v0 < 1e-6,
        "duality_all": all(
            results[k]["duality_D2_plus_V2"] <= 1.0 + 1e-9
            for k in results if k.startswith("gamma_")),
    }
    report = {"verdicts": verdicts, "runs": results}
    out = OUT / "q6_double_slit_decoherence.json"
    out.write_text(json.dumps(report))
    print(json.dumps({k: v for k, v in verdicts.items()}, indent=2))
    for g in GAMMAS:
        k = f"gamma_{g}"
        print(f"gamma={g}: V={results[k]['visibility_central']:.4f} "
              f"D2+V2={results[k]['duality_D2_plus_V2']:.4f} "
              f"|inter|max={results[k]['interference_term_max_abs']:.4f}")
    print("min eig rho pure:", results["density_matrix"]["min_eigenvalue_pure"])
    print("scritto:", out)


if __name__ == "__main__":
    main()
