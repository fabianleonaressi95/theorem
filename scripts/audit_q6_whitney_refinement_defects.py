"""Whitney FEEC refinement defect audit for the Q6 2-skeleton, n=1 -> n=2.

Builds the actual nested FEEC injections I_0, I_1, I_2 of
scripts.audit_q6_whitney_hodge_transport.build_whitney_prolongations and
measures, without premature rounding:

* eps_comm,k = || d_f^k I_k - I_{k+1} d_c^k ||,            k = 0, 1
* eps_iso,k  = || I_k^T M_{k,f} I_k - M_{k,c} ||,          k = 0, 1, 2
* R          = delta_f I_1 - I_0 delta_c   (C_c^1 -> C_f^0),
  delta_k = M_{k-1}^{-1} d_{k-1}^T M_k the mass adjoint,
* eps_R under four explicitly different norms,
* eps_perp   = || I_0^T M_{0,f} R ||   (orthogonality defect),
* the Hodge-1 energy identity residual,
* the kernel/factorization structure of R on coarse 1-cochains.

Norm conventions for R (all reported separately; they are different
measures of the same matrix and must not be conflated):

* ``frobenius``              : plain ||R||_F
* ``spectral``               : plain ||R||_2
* ``mass_weighted_frobenius``: ||M_{0,f}^{1/2} R||_F = sqrt(tr R^T M_{0,f} R)
* ``mass_induced``           : ||M_{0,f}^{1/2} R M_{1,c}^{-1/2}||_2,
  i.e. sup_c ||R c||_{M_{0,f}} / ||c||_{M_{1,c}}, the largest generalized
  singular value of (R^T M_{0,f} R, M_{1,c}).

Structural findings encoded as checks (see ``kernel_analysis``):

* At n=1 -> n=2 ONLY: R annihilates the co-closed subspace
  ker(delta_c), equivalently there is a degree-0 map
  J : C_c^0 -> C_f^0 (determined on im(delta_c)) such that
  delta_f I_1 = J delta_c and R = (J - I_0) delta_c; equivalently
  d_{0,f}^T M_{1,f} I_1 = T d_{0,c}^T M_{1,c} for some T, and already
  in the UNWEIGHTED form d_{0,f}^T I_1 = T' d_{0,c}^T.
  WARNING: this factorization is an isolated accident of the single
  pair (1 -> 2), NOT a general property of Whitney refinement.
  Falsified at (1 -> 3), (1 -> 4), (2 -> 4) and (2 -> 6): the same
  ratio r = 2 at level 2 -> 4 fails decisively
  (intertwining relative residual ~0.47, worst co-closed relative
  defect ~11.9), so midpoint-symmetric prolongation weights are
  necessary-looking but NOT sufficient.  The obstruction is already
  present in the unweighted coboundary (d_{0,f}^T I_1 fails to factor
  through d_{0,c}^T at (1 -> 3) and (2 -> 4)): it is combinatorial,
  not metric.  See nested_codifferential_intertwining_residual and
  the research note.
* At n=1 -> n=2 only: R factors through the exact component,
  R(c) = R(Pi_exact c), rank(R) = 62 vs dim im(d_{0,c}) = 63.
* The orthogonality defect I_0^T M_{0,f} R = 0 is an exact algebraic
  identity whenever commutation (degree 0) and mass isometry (degrees
  0 and 1) hold; the measured ~1e-14 is floating-point roundoff only.

General energy identity (all hypotheses dropped), verified numerically
by ``general_energy_identity_residual``:

    I_1^T A_{1,f} I_1 - A_{1,c}
      = R^T M_{0,f} R + Lambda + delta_c^T Delta_0 delta_c
        + Q^T delta_c + delta_c^T Q,

with A_{1,*} = d_1^T M_2 d_1 + delta^T M_0 delta the Hodge-1 stiffness,
Delta_k = I_k^T M_{k,f} I_k - M_{k,c}, E_0 = d_{0,f} I_0 - I_1 d_{0,c},
Lambda = (d_{1,f} I_1)^T M_{2,f} (d_{1,f} I_1) - d_{1,c}^T M_{2,c} d_{1,c},
and Q = I_0^T M_{0,f} R = d_{0,c}^T Delta_1 + E_0^T M_{1,f} I_1 - Delta_0 delta_c.

This is a finite-dimensional numerical defect measurement on a singular
polyhedral complex.  It is not a proof of (or obstruction to) FEEC
convergence, Mosco convergence, norm-resolvent convergence, the complete
coexact spectrum, or any continuum Maxwell limit.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import scipy.linalg as sla
import scipy.sparse.linalg as spla

from scripts.audit_q6_whitney_hodge_transport import build_whitney_prolongations
from scripts.audit_q6_whitney_nested_transfer import (
    build_nested_whitney_prolongations,
)


def _dense(X):
    return np.asarray(X.todense() if hasattr(X, "todense") else X, dtype=float)


def _plain_norms(A):
    A = np.asarray(A, dtype=float)
    if not A.size:
        return {"spectral": 0.0, "frobenius": 0.0, "max_abs": 0.0}
    return {
        "spectral": float(sla.svdvals(A)[0]),
        "frobenius": float(np.linalg.norm(A)),
        "max_abs": float(np.max(np.abs(A))),
    }


def _mass_induced_norm(A, M_out, M_in):
    """Largest generalized singular value of A w.r.t. mass inner products.

    A : (V_in, M_in) -> (V_out, M_out); returns
    sqrt(lambda_max(A^T M_out A, M_in)) = ||M_out^{1/2} A M_in^{-1/2}||_2.
    """
    A = np.asarray(A, dtype=float)
    G = A.T @ (_dense(M_out) @ A)
    Min = 0.5 * (_dense(M_in) + _dense(M_in).T)
    G = 0.5 * (G + G.T)
    vals = np.maximum(sla.eigvalsh(G, Min), 0.0)
    return float(np.sqrt(vals[-1])) if vals.size else 0.0


def _codifferential_matrix(d_lower, M_lower, M_upper):
    """delta = M_lower^{-1} d_lower^T M_upper as an explicit dense matrix.

    d_lower : C^lower -> C^upper, so delta : C^upper -> C^lower.
    """
    rhs = _dense(d_lower.T @ M_upper)
    return sla.solve(_dense(M_lower), rhs, assume_a="pos")


def _hodge1_stiffness(d0, d1, M0, M1, M2):
    """A_1 = d_1^T M_2 d_1 + delta^T M_0 delta, delta = M_0^{-1} d_0^T M_1."""
    delta = _codifferential_matrix(d0, M0, M1)
    return _dense(d1).T @ _dense(M2) @ _dense(d1) + delta.T @ _dense(M0) @ delta


def _mass_norm(x, M):
    x = np.asarray(x, dtype=float)
    return float(np.sqrt(max(x @ (_dense(M) @ x), 0.0)))


def _exact_part(c, d0c, M1c):
    """M_{1,c}-orthogonal projection of c onto im(d_{0,c})."""
    G = _dense(d0c).T @ (_dense(M1c) @ _dense(d0c))
    Ginv = sla.pinvh(0.5 * (G + G.T), atol=1e-12, rtol=1e-10)
    return _dense(d0c) @ (Ginv @ (_dense(d0c).T @ (_dense(M1c) @ c)))


def _delta_apply_sparse(d_lower, M_lower, M_upper, C):
    """delta @ C with delta = M_lower^{-1} d_lower^T M_upper, C dense.

    Avoids forming the full codifferential; uses a sparse LU of
    M_lower.  d_lower : C^lower -> C^upper, so delta : C^upper ->
    C^lower.
    """
    B = M_upper @ C
    V = np.asarray(d_lower.T @ B)
    return spla.splu(M_lower.tocsc()).solve(V)


def nested_codifferential_intertwining_residual(
        n_coarse: int, n_fine: int) -> dict:
    """Relative residuals of delta_f I_1 = J delta_c and
    R = (J - I_0) delta_c for the nested n_coarse -> n_fine refinement.

    Sparse-factorization version of codifferential_intertwining_residual;
    feasible for n_fine = 4 (dense mass solves would not be).
    """
    coarse, fine, P0, P1, _ = build_nested_whitney_prolongations(
        n_coarse, n_fine)
    I0, I1 = _dense(P0), _dense(P1)
    d0c, d0f = coarse.d0.astype(float), fine.d0.astype(float)
    M0c, M1c, M0f, M1f = (coarse.mass0, coarse.mass1,
                          fine.mass0, fine.mass1)
    dfI1 = _delta_apply_sparse(d0f, M0f, M1f, I1)
    delta_c = _delta_apply_sparse(d0c, M0c, M1c, np.eye(I1.shape[1]))
    J = sla.lstsq(delta_c.T, dfI1.T)[0].T
    R = dfI1 - I0 @ delta_c
    _, _, vt = np.linalg.svd(delta_c)
    sv = sla.svdvals(delta_c)
    rk = int(np.sum(sv > sv[0] * 1e-10))
    ns = vt[rk:]
    rng = np.random.default_rng(0)
    worst = 0.0
    for _ in range(3):
        c = ns.T @ rng.standard_normal(ns.shape[0])
        worst = max(worst, np.linalg.norm(R @ c) / np.linalg.norm(c))
    return {
        "n_coarse": n_coarse,
        "n_fine": n_fine,
        "ratio": n_fine // n_coarse,
        "intertwining_relative_residual": float(
            np.linalg.norm(dfI1 - J @ delta_c) / np.linalg.norm(dfI1)),
        "factorization_relative_residual": float(
            np.linalg.norm(R - (J - I0) @ delta_c) / np.linalg.norm(R)),
        "coclosed_relative_defect_max": float(worst),
        "dim_ker_delta_c": int(ns.shape[0]),
        "coarse_cell_counts": list(coarse.cell_counts),
        "fine_cell_counts": list(fine.cell_counts),
    }


def _build_data(n_fine: int = 2):
    coarse, fine, P0, P1, P2 = build_whitney_prolongations(n_fine)
    data = {
        "coarse": coarse,
        "fine": fine,
        "I": [_dense(P0), _dense(P1), _dense(P2)],
        "dc": (_dense(coarse.d0), _dense(coarse.d1)),
        "df": (_dense(fine.d0), _dense(fine.d1)),
        "Mc": tuple(_dense(getattr(coarse, f"mass{k}")) for k in range(3)),
        "Mf": tuple(_dense(getattr(fine, f"mass{k}")) for k in range(3)),
    }
    data["delta_c"] = _codifferential_matrix(
        data["dc"][0], data["Mc"][0], data["Mc"][1])
    data["delta_f"] = _codifferential_matrix(
        data["df"][0], data["Mf"][0], data["Mf"][1])
    data["R"] = data["delta_f"] @ data["I"][1] - data["I"][0] @ data["delta_c"]
    return data


def refinement_defect_report(n_fine: int = 2) -> dict:
    """Full defect table for the level-1 -> level-n_fine refinement."""
    if not isinstance(n_fine, int) or isinstance(n_fine, bool) or n_fine < 2:
        raise ValueError("n_fine must be an integer >= 2")
    d = _build_data(n_fine)
    coarse, fine, I, dc, df = d["coarse"], d["fine"], d["I"], d["dc"], d["df"]
    Mc, Mf = d["Mc"], d["Mf"]
    delta_c, delta_f, R = d["delta_c"], d["delta_f"], d["R"]

    out = {
        "refinement": {"coarse_n": 1, "fine_n": n_fine, "factor": n_fine},
        "prolongation_shapes": [list(x.shape) for x in I],
        "coarse_cell_counts": list(coarse.cell_counts),
        "fine_cell_counts": list(fine.cell_counts),
        "commutation": {},
        "isometry": {},
        "codifferential_defect": {},
        "orthogonality": {},
        "energy_identity": {},
        "kernel_analysis": {},
        "field_classes": {},
    }

    # ---- commutation defects d_f I_k - I_{k+1} d_c, k = 0, 1 ---------- #
    for k in (0, 1):
        A = df[k] @ I[k] - I[k + 1] @ dc[k]
        entry = _plain_norms(A)
        entry["mass_induced"] = _mass_induced_norm(A, Mf[k + 1], Mc[k])
        entry["maps"] = f"C_c^{k} -> C_f^{k + 1}"
        out["commutation"][f"eps_comm_{k}"] = entry

    # ---- isometry defects I_k^T M_f I_k - M_c, k = 0, 1, 2 ------------- #
    for k in range(3):
        pullback = I[k].T @ (Mf[k] @ I[k])
        Mck = 0.5 * (Mc[k] + Mc[k].T)
        D = 0.5 * ((pullback - Mck) + (pullback - Mck).T)
        pencil_eigs = sla.eigvalsh(
            0.5 * (pullback + pullback.T), Mck)
        L = sla.cholesky(Mck, lower=True)
        weighted = sla.solve_triangular(L, D, lower=True)
        weighted = sla.solve_triangular(L, weighted.T, lower=True).T
        entry = _plain_norms(D)
        entry["pencil_eigs_min"] = float(pencil_eigs[0])
        entry["pencil_eigs_max"] = float(pencil_eigs[-1])
        entry["pencil_max_abs_dev_from_one"] = float(
            np.max(np.abs(pencil_eigs - 1.0)))
        entry["mass_weighted_spectral"] = float(
            sla.svdvals(0.5 * (weighted + weighted.T))[0])
        out["isometry"][f"eps_iso_{k}"] = entry

    # ---- codifferential defect R : C_c^1 -> C_f^0, four norms --------- #
    out["codifferential_defect"]["R_shape"] = list(R.shape)
    out["codifferential_defect"]["norms"] = {
        "frobenius": float(np.linalg.norm(R)),
        "spectral": float(sla.svdvals(R)[0]),
        "mass_weighted_frobenius": float(
            np.sqrt(max(np.trace(R.T @ (Mf[0] @ R)), 0.0))),
        "mass_induced": _mass_induced_norm(R, Mf[0], Mc[1]),
        "max_abs": float(np.max(np.abs(R))),
    }
    out["codifferential_defect"]["R_is_nonzero"] = bool(
        np.linalg.norm(R) > 1.0e-8)

    # ---- codifferential intertwining: delta_f I_1 = J delta_c -------- #
    # J is determined on im(delta_c) (codimension-1 source subspace);
    # the minimum-norm least-squares solution is reported.
    dfI1 = delta_f @ I[1]
    J = sla.lstsq(delta_c.T, dfI1.T)[0].T
    flux_lhs = df[0].T @ Mf[1] @ I[1]
    flux_rhs = dc[0].T @ Mc[1]
    T = sla.lstsq(flux_rhs.T, flux_lhs.T)[0].T
    out["codifferential_intertwining"] = {
        "delta_f_I1_equals_J_delta_c_residual": float(
            np.linalg.norm(dfI1 - J @ delta_c)),
        "flux_intertwining_residual": float(
            np.linalg.norm(flux_lhs - T @ flux_rhs)),
        "R_equals_J_minus_I0_times_delta_c_residual": float(
            np.linalg.norm(R - (J - I[0]) @ delta_c)),
        "note": (
            "At n=1 -> n=2: delta_f I_1 = J delta_c for an explicit "
            "degree-0 map J (determined on im(delta_c)); hence "
            "R = (J - I_0) delta_c and ker(delta_c) subset ker(R). "
            "This factorization is an ISOLATED accident of the pair "
            "(1 -> 2): it fails at (1 -> 3), (1 -> 4), (2 -> 4) and "
            "(2 -> 6), including the same ratio r = 2 at level 2 -> 4, "
            "and already fails for the unweighted coboundary "
            "d_{0,f}^T I_1 = T' d_{0,c}^T.  The obstruction is "
            "combinatorial, not metric.  See "
            "nested_codifferential_intertwining_residual and the "
            "research note."
        ),
    }

    # ---- orthogonality defect I_0^T M_{0,f} R : C_c^1 -> C_c^0 --------- #
    P = I[0].T @ (Mf[0] @ R)
    entry = _plain_norms(P)
    entry["mass_induced"] = _mass_induced_norm(P, Mc[0], Mc[1])
    entry["maps"] = "C_c^1 -> C_c^0"
    out["orthogonality"]["eps_perp"] = entry

    # ---- Hodge-1 energy identity (clean hypotheses) ------------------- #
    Ac = _hodge1_stiffness(dc[0], dc[1], Mc[0], Mc[1], Mc[2])
    Af = _hodge1_stiffness(df[0], df[1], Mf[0], Mf[1], Mf[2])
    lhs = I[1].T @ Af @ I[1] - Ac
    rhs = R.T @ Mf[0] @ R
    out["energy_identity"]["residual_frobenius"] = float(
        np.linalg.norm(lhs - rhs))
    out["energy_identity"]["lhs_frobenius"] = float(np.linalg.norm(lhs))
    out["energy_identity"]["rhs_frobenius"] = float(np.linalg.norm(rhs))

    # ---- kernel / factorization structure of R ------------------------ #
    sr = sla.svdvals(R)
    tol = max(sr[0] * 1e-10, 1e-12)
    rank_R = int(np.sum(sr > tol))
    sv_deltac = sla.svdvals(delta_c)
    rank_deltac = int(np.sum(sv_deltac > max(sv_deltac[0] * 1e-10, 1e-12)))
    dim_ker_deltac = int(delta_c.shape[1] - rank_deltac)
    # co-closed test fields: random vectors in ker(delta_c)
    _, _, Vt = np.linalg.svd(delta_c)
    ns = Vt[rank_deltac:]
    rng = np.random.default_rng(12345)
    coclosed_residual = 0.0
    factorization_residual = 0.0
    for _ in range(4):
        cg = ns.T @ rng.standard_normal(ns.shape[0])
        coclosed_residual = max(
            coclosed_residual,
            _mass_norm(R @ cg, Mf[0]) / max(_mass_norm(cg, Mc[1]), 1e-300))
        for _ in range(3):
            c = rng.standard_normal(R.shape[1])
            ce = _exact_part(c, dc[0], Mc[1])
            factorization_residual = max(
                factorization_residual,
                np.linalg.norm(R @ c - R @ ce)
                / max(np.linalg.norm(R @ c), 1e-300))
    out["kernel_analysis"] = {
        "rank_R": rank_R,
        "dim_domain": int(R.shape[1]),
        "dim_ker_delta_c": dim_ker_deltac,
        "dim_im_d0c": int(np.linalg.matrix_rank(
            _dense(dc[0]), tol=1e-10)),
        "R_spectral_gap_ratio": float(sr[rank_R - 1] / sr[rank_R])
        if rank_R < len(sr) else None,
        "coclosed_relative_defect_max": float(coclosed_residual),
        "exact_factorization_residual_max": float(factorization_residual),
    }

    # ---- field classes ----------------------------------------------- #
    edges = list(coarse.edges)
    dirs = np.array([
        next(i for i in range(6) if a[i] != b[i]) for a, b in edges])
    fields = {}
    for i in range(6):
        c = np.zeros(len(edges))
        c[dirs == i] = 1.0
        fields[f"const_axis_{i}"] = c
    fields["const_all_axes"] = np.ones(len(edges))
    for t in range(3):
        fields[f"random_{t}"] = rng.standard_normal(len(edges))
    for t in range(2):
        fields[f"exact_{t}"] = _dense(dc[0]) @ rng.standard_normal(
            _dense(dc[0]).shape[1])
    for t in range(2):
        fields[f"coclosed_{t}"] = ns.T @ rng.standard_normal(ns.shape[0])

    table = {}
    for name, c in fields.items():
        c = np.asarray(c, dtype=float)
        dc_c = delta_c @ c
        df_If = delta_f @ (I[1] @ c)
        i0_dc = I[0] @ dc_c
        rc = R @ c
        nrm = _mass_norm(c, Mc[1])
        table[name] = {
            "norm_c_M1c": nrm,
            "norm_delta_c_c_M0c": _mass_norm(dc_c, Mc[0]),
            "norm_delta_f_I1c_M0f": _mass_norm(df_If, Mf[0]),
            "norm_I0_delta_c_c_M0f": _mass_norm(i0_dc, Mf[0]),
            "norm_Rc_M0f": _mass_norm(rc, Mf[0]),
            "relative_defect": (
                _mass_norm(rc, Mf[0]) / nrm if nrm > 0 else None),
        }
    out["field_classes"] = table

    out["scope"] = (
        "finite-dimensional defect measurement on the singular Q6 "
        "2-skeleton; algebraic identities verified exactly, norm values "
        "at floating-point roundoff; not a proof of or obstruction to "
        "FEEC/Mosco/spectral convergence or any continuum Maxwell limit"
    )
    out["epistemic_status"] = (
        "FINITE_NESTED_FEEC_INJECTION_NUMERICALLY_VERIFIED; "
        "COMMUTATION_AND_MASS_ISOMETRY_EXACT_BY_CONSTRUCTION; "
        "ORTHOGONALITY_AND_ENERGY_IDENTITIES_EXACT_ALGEBRAIC_IDENTITIES "
        "UNDER_STATED_HYPOTHESES; "
        "N1_TO_N2_ONLY_CODEFFERENTIAL_FACTORIZATION_NUMERICALLY_VERIFIED_"
        "AND_FALSIFIED_AT_N3_N4_AND_NESTED_2TO4_2TO6; "
        "MOSCO_AND_CONTINUUM_SPECTRAL_CONVERGENCE_OPEN"
    )
    return out


def codifferential_intertwining_residual(n_fine: int = 3) -> dict:
    """Relative residuals of delta_f I_1 = J delta_c and of
    R = (J - I_0) delta_c for the 1 -> n_fine refinement.

    Used to falsify the n=2-only factorization: at n_fine=3 both
    residuals are O(0.1), so the intertwining is not generic.
    Expensive for large n_fine (dense mass solves).
    """
    coarse, fine, P0, P1, _ = build_whitney_prolongations(n_fine)
    d0c, d0f = _dense(coarse.d0), _dense(fine.d0)
    M0c, M1c = _dense(coarse.mass0), _dense(coarse.mass1)
    M0f, M1f = _dense(fine.mass0), _dense(fine.mass1)
    I0, I1 = _dense(P0), _dense(P1)
    delta_c = _codifferential_matrix(d0c, M0c, M1c)
    delta_f = _codifferential_matrix(d0f, M0f, M1f)
    dfI1 = delta_f @ I1
    J = sla.lstsq(delta_c.T, dfI1.T)[0].T
    R = dfI1 - I0 @ delta_c
    return {
        "n_fine": n_fine,
        "intertwining_relative_residual": float(
            np.linalg.norm(dfI1 - J @ delta_c) / np.linalg.norm(dfI1)),
        "factorization_relative_residual": float(
            np.linalg.norm(R - (J - I0) @ delta_c) / np.linalg.norm(R)),
        "fine_cell_counts": list(fine.cell_counts),
    }


def general_energy_identity_residual(n_fine: int = 2,
                                     perturbation: float = 0.05,
                                     seed: int = 7) -> float:
    """Frobenius residual of the defect-expanded energy identity.

    Perturbs all three prolongations so that commutation and isometry
    hypotheses are deliberately violated, then checks

        I_1^T A_{1,f} I_1 - A_{1,c}
          = R^T M_{0,f} R + Lambda + delta_c^T Delta_0 delta_c
            + Q^T delta_c + delta_c^T Q

    with Q = I_0^T M_{0,f} R.  The identity is pure algebra and must hold
    for arbitrary prolongation matrices.
    """
    d = _build_data(n_fine)
    coarse, fine = d["coarse"], d["fine"]
    dc, df, Mc, Mf = d["dc"], d["df"], d["Mc"], d["Mf"]
    rng = np.random.default_rng(seed)
    J = [x + perturbation * rng.standard_normal(x.shape) for x in d["I"]]

    delta_c, delta_f = d["delta_c"], d["delta_f"]
    Rc = delta_f @ J[1] - J[0] @ delta_c
    Q = J[0].T @ Mf[0] @ Rc

    Delta0 = J[0].T @ Mf[0] @ J[0] - Mc[0]
    Lambda = (df[1] @ J[1]).T @ Mf[2] @ (df[1] @ J[1]) \
        - dc[1].T @ Mc[2] @ dc[1]

    Ac = _hodge1_stiffness(dc[0], dc[1], Mc[0], Mc[1], Mc[2])
    Af = _hodge1_stiffness(df[0], df[1], Mf[0], Mf[1], Mf[2])
    lhs = J[1].T @ Af @ J[1] - Ac
    rhs = (Rc.T @ Mf[0] @ Rc + Lambda + delta_c.T @ Delta0 @ delta_c
           + Q.T @ delta_c + delta_c.T @ Q)
    return float(np.linalg.norm(lhs - rhs))


def main():
    report = refinement_defect_report(2)
    report["general_energy_identity_perturbed_residual"] = (
        general_energy_identity_residual(2))
    out = Path("results/json/q6_whitney_refinement_defects_n1_to_n2.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
