#!/usr/bin/env python3
"""Reproducible end-to-end demo of Q6 cellular sheaves & Sheaf-MPNN for Alessio Borgi.

Demonstrates in ~1 second:
1. Exact Q6 combinatorics & Hodge Betti numbers: Q6^(2) (1, 0, 111) vs Q6^(3) (1, 0, 0, 49).
2. Local vs global consistency of vector-valued cellular sheaf Laplacians (deg 0, 1, 2).
3. O(2) gauge covariance and spectral invariance.
4. Curved square-holonomy defect (D1 D0 != 0) vs flat sheaf (D1 D0 = 0).
5. PolyNSD-style Chebyshev filter (K=1, 2, 3) vs exact heat kernel expm(-t Delta_0).
6. B6 equivariance on constant/flat sheaves vs broken symmetry on generic curved sheaves.

Run:
    python3 scripts/demo_q6_borgi.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from scipy.linalg import expm

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from src.q6_cubical_complex import (
    b6_cell_actions,
    exact_ranks_and_betti,
    hodge_decompose,
    q6_cell_counts,
)
from src.q6_sheaf_mpnn_prototype import (
    certified_orthogonal_spectral_bound,
    chebyshev_filter_local,
    chebyshev_heat_coefficients,
)
from src.q6_sheaf_vision import q6_edges
from src.q6_vector_sheaf import Q6VectorSheaf


def main() -> None:
    rng = np.random.default_rng(20261223)

    print("=== 1. Q6 COMBINATORIA E OMOLOGIA ESATTA (Q) ===")
    counts = q6_cell_counts()
    betti = exact_ranks_and_betti()
    print(f"Celle Q6^(3): {counts}")
    print(f"Ranghi su Q:  {betti['ranks_over_Q']}")
    print(f"Betti Q6^(2): {betti['betti_Q6_2_skeleton']}")
    print(f"Betti Q6^(3): {betti['betti_Q6_3_skeleton']}")

    print("\n=== 2. CELLULAR SHEAF VETTORIALE (r=2): PIATTO VS CURVO ===")
    transports_curved = {
        (u, v): np.linalg.qr(rng.normal(size=(2, 2)))[0]
        for u, v, _ in q6_edges()
    }
    sheaf_flat = Q6VectorSheaf.constant(rank=2)
    sheaf_curved = Q6VectorSheaf.from_edge_transports(transports_curved, rank=2)

    D0_f, D1_f, _ = sheaf_flat.assemble_coboundaries()
    D0_c, D1_c, _ = sheaf_curved.assemble_coboundaries()
    print(f"Flat   ||D1 D0||_F = {np.linalg.norm(D1_f @ D0_f, 'fro'):.2e}")
    print(f"Curved ||D1 D0||_F = {np.linalg.norm(D1_c @ D0_c, 'fro'):.6f} (difetto di olonomia)")

    print("\n=== 3. CONSISTENZA LOCALE-GLOBALE E GAUGE COVARIANCE ===")
    x0 = rng.normal(size=(64, 2))
    L0_c = sheaf_curved.assemble_laplacians()[0]
    y_loc = sheaf_curved.apply_laplacian_local(0, x0)
    y_glb = (L0_c @ x0.reshape(-1)).reshape(64, 2)
    print(f"Errore locale vs globale (Delta_0): {np.linalg.norm(y_loc - y_glb):.2e}")

    gv = [np.linalg.qr(rng.normal(size=(2, 2)))[0] for _ in range(64)]
    ge = [np.linalg.qr(rng.normal(size=(2, 2)))[0] for _ in range(192)]
    gf = [np.linalg.qr(rng.normal(size=(2, 2)))[0] for _ in range(240)]
    sheaf_g = sheaf_curved.apply_gauge(gv, ge, gf)
    L0_g = sheaf_g.assemble_laplacians()[0]
    spec_err = np.max(np.abs(np.linalg.eigvalsh(L0_g) - np.linalg.eigvalsh(L0_c)))
    print(f"Invarianza spettrale sotto gauge O(2): {spec_err:.2e}")

    print("\n=== 4. FILTRO DI CHEBYSHEV (PolyNSD) SU Q6 (t=0.25, lambda_max=12) ===")
    lmax = certified_orthogonal_spectral_bound(0)
    exact_heat = (expm(-0.25 * L0_c) @ x0.reshape(-1)).reshape(64, 2)
    for K in (1, 2, 3, 5):
        theta = chebyshev_heat_coefficients(0.25, K, lmax)
        approx = chebyshev_filter_local(sheaf_curved, 0, x0, theta, lambda_max=lmax)
        rel_err = np.linalg.norm(approx - exact_heat) / np.linalg.norm(exact_heat)
        print(f"  K={K}: errore relativo L2 = {rel_err:.6e}")

    print("\n=== 5. EQUIVARIANZA B6 E MODI ARMONICI HIGHER-ORDER ===")
    p0, _, _, _ = b6_cell_actions((1, 0, 3, 2, 5, 4), (1, 0, 1, 0, 0, 1))
    R0 = np.kron(p0.astype(float), np.eye(2))
    L0_f = sheaf_flat.assemble_laplacians()[0]
    print(f"B6 equivariance (flat):   ||L0 R0 - R0 L0||_F = {np.linalg.norm(L0_f @ R0 - R0 @ L0_f, 'fro'):.2e}")
    print(f"B6 equivariance (curved): ||L0 R0 - R0 L0||_F = {np.linalg.norm(L0_c @ R0 - R0 @ L0_c, 'fro'):.4f}")

    x2 = rng.normal(size=240)
    h2 = hodge_decompose(2, x2, include_3_cells=False)["harmonic"]
    print(f"Norma 2-forma armonica estratta su Q6^(2): {np.linalg.norm(h2):.4f}")


if __name__ == "__main__":
    main()
