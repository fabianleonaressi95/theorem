#!/usr/bin/env python3
"""T386.15: reproducible low-energy Ritz audit for the global BGN Dirac.

The matrix is assembled by T386.14. ARPACK output is a numerical Ritz
window, not an exact spectrum or an exact kernel certificate.
"""
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import eigsh, ArpackNoConvergence

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "scripts/audits/q6_bgn_global_covariant_dirac.py"
spec = importlib.util.spec_from_file_location("t38614", SOURCE)
t38614 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t38614)


def ritz_window(A, label, k=8, tol=1e-8, maxiter=6000):
    """Smallest-magnitude eigenvalue Ritz window with residual diagnostics."""
    converged = True
    try:
        vals, vecs = eigsh(A, k=k, which="SM", tol=tol,
                           maxiter=maxiter, ncv=max(4*k+1, 40))
    except ArpackNoConvergence as exc:
        converged = False
        vals = exc.eigenvalues
        vecs = exc.eigenvectors
        if vals is None or vecs is None or len(vals) == 0:
            return {"label": label, "converged": False,
                    "ritz_values": [], "residuals": [],
                    "status": "NO_RITZ_PAIRS"}
    order = np.argsort(np.abs(vals))
    vals = np.asarray(vals)[order]
    vecs = np.asarray(vecs)[:, order]
    residuals = []
    for j, lam in enumerate(vals):
        v = vecs[:, j]
        residuals.append(float(np.linalg.norm(A @ v - lam*v)))
    scale = max(1.0, float(np.max(np.abs(vals))))
    max_res = max(residuals, default=0.0)
    return {
        "label": label,
        "converged": bool(converged),
        "ritz_values": [float(x) for x in vals],
        "residuals": residuals,
        "max_residual": max_res,
        "tolerance": tol,
        "maxiter": maxiter,
        "residual_check": bool(max_res <= max(1e-6, 100*tol*scale)),
        "interpretation": "Ritz window only; multiplicity/kernel not certified"
    }


def audit():
    D, G = t38614.audit(return_operators=True)
    assert D.shape == (31744, 31744)
    assert G.shape == D.shape
    results = [ritz_window(D, "mu=0")]
    for mu in (0.5, 1.0):
        Dmu = D + mu*G
        # The T386.14 anticommutator implies Dmu is self-adjoint and
        # Dmu^2 = D^2 + mu^2 G^2; compute the low-energy window directly.
        results.append(ritz_window(Dmu, f"mu={mu}"))
    all_residuals_ok = all(
        r.get("residual_check", False) for r in results
        if r.get("ritz_values")
    )
    return {
        "stage": "T386.15",
        "matrix_dimension": 31744,
        "operator": "D_mu = D_nabla + mu G_T",
        "mu_values": [0.0, 0.5, 1.0],
        "windows": results,
        "all_returned_ritz_residuals_acceptable": all_residuals_ok,
        "global_spectrum": "OPEN",
        "exact_kernel": "OPEN",
        "exchange_parity_spectrum": "OPEN; no global exchange lift audited",
        "status": "NUMERIC_RITZ_DIAGNOSTICS",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
