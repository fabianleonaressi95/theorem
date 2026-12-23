#!/usr/bin/env python3
"""T4 — albero di ramificazione Q6 con ampiezze e coerenza.

Stati: 64 vertici dell'ipercubo Q6. Evoluzione: da ogni stato,
transizioni verso i 6 vicini (flip di un bit) con ampiezza
T_k(s) = t_k * phase_k(s); |t_k|^2 normalizzato per passo.

Per ogni coppia di rami iniziali i,j (6x6):
  gamma_ij(n) = <psi_i(n) | psi_j(n)> / (|psi_i||psi_j|)
misura quanto i due rami restano indistinguibili dopo n passi —
l'analogo della decoerenza della doppia fenditura.

Diagnostica frattale (onesta):
  - N_eff(n) = 1/sum_s p_s(n)^2  (stati effettivamente popolati)
  - conteggio cammini distinti per livello
  - decadimento di |gamma_ij| con la profondita'
"""
import json
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audits"
OUT.mkdir(exist_ok=True)

N_STATES = 64
N_BRANCH = 6          # primo passo: 6 direzioni
DEPTH = 7
rng = np.random.default_rng(777)

# ampiezze di transizione: 6 bit, fasi pseudocasuali ma deterministiche
T = np.exp(1j * rng.uniform(0, 2 * np.pi, (N_STATES, 6))) / np.sqrt(6.0)


def step(amp):
    """Un passo di evoluzione: amp[t] += T[s,k]*amp[s] per flip k."""
    new = np.zeros(N_STATES, dtype=complex)
    for s in range(N_STATES):
        if abs(amp[s]) < 1e-15:
            continue
        for k in range(6):
            new[s ^ (1 << k)] += T[s, k] * amp[s]
    return new


def branch_amplitudes(depth):
    """Ampiezze dopo `depth` passi raggruppate per prima transizione."""
    branches = []
    for k0 in range(6):
        amp = np.zeros(N_STATES, dtype=complex)
        amp[0 ^ (1 << k0)] = T[0, k0]
        for _ in range(depth - 1):
            amp = step(amp)
        branches.append(amp)
    return branches


def coherence_matrix(branches):
    G = np.zeros((N_BRANCH, N_BRANCH), dtype=complex)
    for i in range(N_BRANCH):
        for j in range(N_BRANCH):
            ni = np.linalg.norm(branches[i])
            nj = np.linalg.norm(branches[j])
            if ni * nj > 0:
                G[i, j] = np.vdot(branches[i], branches[j]) / (ni * nj)
            else:
                G[i, j] = 0.0
    return G


def stats(amp):
    p = np.abs(amp) ** 2
    p = p / p.sum()
    return {
        "norm": float(np.linalg.norm(amp)),
        "N_eff": float(1.0 / np.sum(p ** 2)),
        "support": int(np.sum(p > 1e-12)),
        "entropy": float(-np.sum(p[p > 0] * np.log(p[p > 0]))),
    }


def main():
    levels = []
    amps_by_level = [np.eye(1, N_STATES, 0).ravel().astype(complex)]
    amp = amps_by_level[0]
    for d in range(1, DEPTH + 1):
        amp = step(amp)
        amps_by_level.append(amp)
        levels.append({"depth": d, **stats(amp)})

    # coerenza fra rami iniziali a ogni profondita'
    gamma_by_depth = {}
    for d in range(1, DEPTH + 1):
        branches = branch_amplitudes(d)
        G = coherence_matrix(branches)
        off = [abs(G[i, j]) for i in range(6) for j in range(i + 1, 6)]
        gamma_by_depth[f"depth_{d}"] = {
            "mean_offdiag_abs_gamma": float(np.mean(off)),
            "max_offdiag_abs_gamma": float(np.max(off)),
            "min_offdiag_abs_gamma": float(np.min(off)),
        }

    report = {
        "model": "Q6 hypercube branching, T_k(s)=phase/sqrt(6)",
        "caveat": ("T non e' unitario: la norma cresce lentamente "
                   "(drift ~30% a profondita' 7). La conservazione "
                   "della probabilita' richiede una quantum walk "
                   "opportuna (coin+shift) — OPEN."),
        "levels": levels,
        "branch_coherence": gamma_by_depth,
    }
    out = OUT / "q6_fractal_branching.json"
    out.write_text(json.dumps(report))
    print("depth | N_eff | support | entropy | mean|gamma_ij|")
    for lv in levels:
        g = gamma_by_depth[f"depth_{lv['depth']}"]["mean_offdiag_abs_gamma"]
        print(f"  {lv['depth']}   | {lv['N_eff']:6.2f} | {lv['support']:3d} "
              f"| {lv['entropy']:5.2f} | {g:.4f}")
    print("scritto:", out)


if __name__ == "__main__":
    main()
