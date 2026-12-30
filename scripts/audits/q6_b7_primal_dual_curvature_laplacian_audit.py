#!/usr/bin/env python3
"""Audit curvature and weighted Hodge Laplacians under the B7 primal/dual star.

The dual metrics are induced by making the positive scalar Hodge maps S_k
isometries from the Euclidean primal stalk metrics. No flatness or
D1 @ D0 = 0 assumption is made.
"""
import json
import math
import subprocess
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
import q6_b7_primal_dual_hodge_star_audit as hodge
BGTD = ROOT / "scripts" / "audits" / "q6_b7_bgtd_connection_spectrum.py"
TOL = 1e-8

def block_scalar(values):
    out = np.zeros((2 * len(values), 2 * len(values)))
    for i, value in enumerate(values):
        out[2*i:2*i+2, 2*i:2*i+2] = float(value) * np.eye(2)
    return out

def relative_residual(a, b):
    return float(np.linalg.norm(a-b) / max(np.linalg.norm(a), np.linalg.norm(b), 1.0))

def main():
    raw = subprocess.check_output([sys.executable, str(BGTD)], text=True)
    alpha = json.loads(raw)["angles_radians"]
    geom = hodge.build_b7_geometry()
    D0p, D1p = hodge.build_twisted_operators(geom, np.asarray(alpha, dtype=float))
    D0d, dual_edges = hodge.build_dual_d0(alpha)
    s1, s2, _sv, _rel, _abs, _shape = hodge.solve_s1_s2(D0d, D1p, dual_edges)
    s0_dict, spreads, D1d = hodge.derive_s0_and_dual_d1(D0p, s1, geom)
    s0_values = [s0_dict[name] for name in geom["v_names"]]
    S0, S1, S2 = map(block_scalar, (s0_values, s1, s2))
    iS0, iS1, iS2 = (np.linalg.inv(x) for x in (S0, S1, S2))

    Fp = D1p @ D0p
    Fd = D1d @ D0d
    Fd_expected = S0 @ Fp.T @ iS2
    curvature_identity = relative_residual(Fd, Fd_expected)

    # These metrics make S2,S1,S0 isometries in reversed degree.
    Wd0, Wd1, Wd2 = iS2 @ iS2, iS1 @ iS1, iS0 @ iS0
    D0d_adj = np.linalg.inv(Wd0) @ D0d.T @ Wd1
    D1d_adj = np.linalg.inv(Wd1) @ D1d.T @ Wd2

    Lp0 = D0p.T @ D0p
    Lp1 = D0p @ D0p.T + D1p.T @ D1p
    Lp2 = D1p @ D1p.T
    Ld0 = D0d_adj @ D0d
    Ld1 = D0d @ D0d_adj + D1d_adj @ D1d
    Ld2 = D1d @ D1d_adj

    expected = (S2 @ Lp2 @ iS2, S1 @ Lp1 @ iS1, S0 @ Lp0 @ iS0)
    actual = (Ld0, Ld1, Ld2)
    labels = ("dual_degree_0_vs_primal_degree_2",
              "dual_degree_1_vs_primal_degree_1",
              "dual_degree_2_vs_primal_degree_0")
    laplacian_residuals = {k: relative_residual(a, b) for k, a, b in zip(labels, actual, expected)}

    spectral_residuals = {}
    for key, primal, dual in (("0_dual__2_primal", Lp2, Ld0),
                              ("1_dual__1_primal", Lp1, Ld1),
                              ("2_dual__0_primal", Lp0, Ld2)):
        ep = np.sort(np.linalg.eigvals(primal).real)
        ed = np.sort(np.linalg.eigvals(dual).real)
        spectral_residuals[key] = float(np.max(np.abs(ep-ed)))

    weighted_curvature_sq = float(np.trace(Fd.T @ Wd2 @ Fd @ np.linalg.inv(Wd0)))
    primal_curvature_sq = float(np.linalg.norm(Fp, "fro") ** 2)
    weighted_curvature_norm_difference = abs(
        math.sqrt(max(weighted_curvature_sq, 0.0)) -
        math.sqrt(max(primal_curvature_sq, 0.0))
    )
    result = {
        "audit": "B7_PRIMAL_DUAL_CURVATURE_AND_WEIGHTED_LAPLACIAN_AUDIT",
        "status": "CURVATURE_AND_LAPLACIAN_HODGE_INTERTWINING_VERIFIED",
        "dimensions": {
            "primal_curvature": list(Fp.shape), "dual_curvature": list(Fd.shape),
            "primal_laplacians": [list(x.shape) for x in (Lp0, Lp1, Lp2)],
            "dual_laplacians": [list(x.shape) for x in (Ld0, Ld1, Ld2)]},
        "curvature": {
            "primal_frobenius_norm": float(np.linalg.norm(Fp, "fro")),
            "dual_frobenius_norm": float(np.linalg.norm(Fd, "fro")),
            "primal_numerical_rank_tol_1e-8": int(np.linalg.matrix_rank(Fp, tol=1e-8)),
            "dual_numerical_rank_tol_1e-8": int(np.linalg.matrix_rank(Fd, tol=1e-8)),
            "dual_equals_S0_primal_transpose_S2_inverse_relative_residual": curvature_identity,
            "weighted_frobenius_norm_difference": weighted_curvature_norm_difference},
        "weighted_laplacians": {
            "definition": "L0=D0*D0; L1=D0D0*+D1*D1; L2=D1D1*",
            "dual_metric": "W_d,k = S_(2-k)^(-2), making S_(2-k) an isometry",
            "degree_reversing_similarity_residuals": laplacian_residuals,
            "maximum_sorted_spectrum_discrepancies": spectral_residuals},
        "vertex_weight_consistency_max_spread": float(max(spreads.values())),
        "interpretation": (
            "The dual curvature is the weighted transpose of primal curvature. "
            "The weighted dual Laplacians are similar to the primal Laplacians "
            "in reversed degrees (0<->2, 1<->1), so their spectra agree. "
            "These are positive normal operators even though D1 D0 need not "
            "vanish; this audit makes no cochain-complex or flatness claim.")
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    assert curvature_identity < TOL, curvature_identity
    assert weighted_curvature_norm_difference < TOL, weighted_curvature_norm_difference
    assert max(laplacian_residuals.values()) < TOL, laplacian_residuals
    assert max(spectral_residuals.values()) < TOL, spectral_residuals
    assert max(spreads.values()) < TOL, spreads

if __name__ == "__main__":
    main()
