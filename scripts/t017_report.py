#!/usr/bin/env python3
"""Genera reports/t017_q6_dirac.json con tutti i numeri citati nella documentazione."""
import json, sys, numpy as np
from pathlib import Path
root = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(root / "src"))
from theorem_engine.q6_dirac import operators as op, gamma5
from theorem_engine.q6_dirac import analysis as an

R = {"definition": "Q6_n = (Z/2^(n+1))^6, torus periodico; n=0 e' (Z/2)^6 con archi raddoppiati (ipercubo Q6 come grafo semplice)",
     "status_legend": ["PROVED", "VERIFIED_NUMERICALLY", "CANDIDATE", "HYPOTHESIS", "OPEN"]}
R["q6_level0_kernel_dims"] = {k: an.kernel_dim(op.build(k, 6, 2)) for k in ["naive", "wilson", "overlap", "staggered", "slac"]}
R["naive_kernel_dim_real_space"] = {f"d{d}_N{N}": an.kernel_dim(op.build("naive", d, N)) for d, N in [(2, 2), (2, 4), (2, 6), (2, 8), (4, 2), (4, 4)]}
R["naive_symbol_zero_points_d6"] = {N: an.symbol_zero_count(6, N) for N in (2, 4, 8, 16)}
R["corner_charges_sum"] = {d: sum(an.corner_charges(d)) for d in (2, 4, 6)}
R["kernel_dims_d4_N4"] = {k: an.kernel_dim(op.build(k, 4, 4)) for k in ["naive", "wilson", "overlap", "staggered"]}
R["kernel_dims_d2_N4_slac_even"] = an.kernel_dim(op.build("slac", 2, 4)); R["kernel_dims_d2_N5_slac_odd"] = an.kernel_dim(op.build("slac", 2, 5))
G = gamma5(4); res = []; circ = []
for th in op.momenta(4, 6)[::13]:
    D = op.symbol("overlap", 4, th); res.append(np.linalg.norm(G @ D + D @ G - D @ G @ D))
    ev = np.linalg.eigvals(D); circ.append(np.abs(np.abs(ev - 1) - 1).max())
R["overlap_GW_residual_max"] = float(max(res)); R["overlap_circle_deviation_max"] = float(max(circ))
R["domain_wall_p0_smallest_sv"] = {Ls: [float(x) for x in np.linalg.svd(op.dw_block(6, [0] * 6, Ls, 0.5), compute_uv=False)[::-1][[0, 7, 8]]] for Ls in (4, 8, 12, 16)}
R["domain_wall_corner_min_sv_Ls16"] = float(np.linalg.svd(op.dw_block(6, [np.pi, 0, 0, 0, 0, 0], 16, 0.5), compute_uv=False).min())
norms, slope = an.kernel_decay_overlap_2d(64); R["overlap_d2_kernel_log_slope"] = slope
K = an.slac_kernel_1d(256); xs = np.arange(4, 40); R["slac_x_times_absK_range"] = [float((xs * np.abs(K[xs])).min()), float((xs * np.abs(K[xs])).max())]
k = [1, 1, 0, 0, 0, 0]
R["physical_branch_error"] = {kind: [an.physical_branch_error(kind, k, n, **({} )) for n in range(2, 7)] for kind in ["naive", "wilson", "overlap", "slac"]}
R["nn_hypothesis_matrix"] = {
 "naive":     {"finite_range": True,  "exact_chiral_Gamma": True,  "single_species": False, "continuous_symbol": True,  "evades_NN": False, "note": "64 doublers in d=6, bilancio chirale 0"},
 "wilson":    {"finite_range": True,  "exact_chiral_Gamma": False, "single_species": True,  "continuous_symbol": True,  "evades_NN": "n/a (ipotesi chirale violata)", "note": "unico zero, massa 2r|eta|/a ai doublers"},
 "staggered": {"finite_range": True,  "exact_chiral_Gamma": "solo U(1)_epsilon", "single_species": False, "continuous_symbol": True, "evades_NN": "n/a", "note": "2^(d/2)=8 gusti in d=6"},
 "overlap":   {"finite_range": False, "exact_chiral_Gamma": "no: relazione GW", "single_species": True, "continuous_symbol": True, "evades_NN": "n/a (chiralita' modificata, non ultralocale)", "note": "localita' esponenziale verificata solo in d=2 libero"},
 "domain_wall": {"finite_range": True, "exact_chiral_Gamma": "approssimata, e^{-cLs}", "single_species": True, "continuous_symbol": True, "evades_NN": "n/a (5a dimensione, Ls finito)", "note": "modi chirali ai bordi: 8 sv ~ e^{-c Ls} a p=0"},
 "slac":      {"finite_range": False, "exact_chiral_Gamma": True,  "single_species": "solo N dispari; N pari: 2^d zeri (Nyquist)", "continuous_symbol": False, "evades_NN": "n/a (ipotesi di continuita'/localita' violata)", "note": "kernel ~1/x"}}
(root / "reports").mkdir(exist_ok=True)
(root / "reports/t017_q6_dirac.json").write_text(json.dumps(R, indent=2, default=float), encoding="utf-8")
print("ok")
