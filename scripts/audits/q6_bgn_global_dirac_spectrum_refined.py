#!/usr/bin/env python3
"""T386.16: refined low-energy Ritz convergence audit.

This is a numerical follow-up to T386.15. It increases the Krylov subspace,
uses a deterministic starting vector, and records partial convergence
explicitly. It does not certify the exact kernel or full spectrum.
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


def refined_window(A, label, k=8, tol=1e-9, maxiter=20000, seed=38616):
    n = A.shape[0]
    ncv = min(n - 1, max(12 * k + 1, 120))
    rng = np.random.default_rng(seed)
    v0 = rng.standard_normal(n)
    v0 /= np.linalg.norm(v0)
    converged = True
    try:
        vals, vecs = eigsh(
            A, k=k, which="SM", tol=tol, maxiter=maxiter,
            ncv=ncv, v0=v0
        )
    except ArpackNoConvergence as exc:
        converged = False
        vals, vecs = exc.eigenvalues, exc.eigenvectors
        if vals is None or vecs is None or len(vals) == 0:
            return {
                "label": label, "converged": False, "ritz_values": [],
                "residuals": [], "status": "NO_RITZ_PAIRS",
                "ncv": ncv, "maxiter": maxiter
            }
    order = np.argsort(np.abs(vals))
    vals = np.asarray(vals)[order]
    vecs = np.asarray(vecs)[:, order]
    residuals = [
        float(np.linalg.norm(A @ vecs[:, j] - vals[j] * vecs[:, j]))
        for j in range(len(vals))
    ]
    max_res = max(residuals, default=0.0)
    return {
        "label": label,
        "converged": bool(converged and len(vals) == k),
        "returned_pairs": int(len(vals)),
        "requested_pairs": int(k),
        "ritz_values": [float(x) for x in vals],
        "residuals": residuals,
        "max_residual": max_res,
        "tolerance": tol,
        "maxiter": maxiter,
        "ncv": ncv,
        "residual_check": bool(max_res <= 1e-6),
        "interpretation": "Ritz approximations only; no exact multiplicity or kernel certificate"
    }


def audit():
    D, G = t38614.audit(return_operators=True)
    assert D.shape == (31744, 31744)
    assert G.shape == D.shape
    results = [refined_window(D, "mu=0", seed=386160)]
    for mu, seed in ((0.5, 386165), (1.0, 386161)):
        results.append(refined_window(D + mu * G, f"mu={mu}", seed=seed))
    return {
        "stage": "T386.16",
        "matrix_dimension": 31744,
        "operator": "D_mu = D_nabla + mu G_T",
        "method": "ARPACK eigsh(which=SM), enlarged Krylov subspace, deterministic starts",
        "mu_values": [0.0, 0.5, 1.0],
        "windows": results,
        "all_windows_fully_converged": all(r.get("converged", False) for r in results),
        "all_returned_ritz_residuals_acceptable": all(
            r.get("residual_check", False) for r in results
        ),
        "global_spectrum": "OPEN",
        "exact_kernel": "OPEN",
        "exchange_parity_spectrum": "OPEN; no global exchange lift audited",
        "status": "REFINED_NUMERIC_RITZ_DIAGNOSTICS"
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
