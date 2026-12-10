#!/usr/bin/env python3
"""H4 audit: exact finite model plus the repository's original 188D arrays.

The audit reads the committed RGS/PSU arrays and the archived orthogonal
basis-transport certificate. It never substitutes proxy matrices. It keeps
three statements separate:
  (1) the exact 3-mode constitutive ansatz;
  (2) the numerical 64->188 geometric intertwiner and transported operator;
  (3) the still-open continuum, non-equivariant PSU operator.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.audit_m3_harmonic_psu_antitwin_effective_action import run_audit


def matrix(values):
    return sp.Matrix([[sp.sympify(x) for x in row] for row in values])


def compute_original_data_certificate():
    source_path = ROOT / "data" / "RGS_PSU_all_matrices.npz"
    basis_path = ROOT / "data" / "rgs_188d" / "RGS_PSU_basis_resolution.npz"
    x_csv_path = ROOT / "data" / "rgs_188d" / "X_Oh_reconstructed.csv"
    k_path = ROOT / "artifacts" / "K0.npy"
    pg_path = ROOT / "artifacts" / "P_G.npy"
    for path in (source_path, basis_path, x_csv_path, k_path, pg_path):
        if not path.is_file():
            raise FileNotFoundError(f"required repository source is missing: {path.relative_to(ROOT)}")

    with np.load(source_path, allow_pickle=False) as z:
        required = {
            "X_Oh_reconstructed", "Q_tangent", "Q6_adjacency",
            "K0", "P_G", "A_geometry_orthonormal", "U_polar",
            "T_transport", "R_geo_tangent", "Pi_AT",
        }
        missing = sorted(required - set(z.files))
        if missing:
            raise ValueError(f"{source_path.name} lacks original arrays: {missing}")
        X = np.asarray(z["X_Oh_reconstructed"], dtype=float)
        Q = np.asarray(z["Q_tangent"], dtype=float)
        adjacency = np.asarray(z["Q6_adjacency"], dtype=int)
        K0 = np.asarray(z["K0"], dtype=float)
        PG = np.asarray(z["P_G"], dtype=float)
        A = np.asarray(z["A_geometry_orthonormal"], dtype=float)
        U = np.asarray(z["U_polar"], dtype=float)
        T = np.asarray(z["T_transport"], dtype=float)
        R = np.asarray(z["R_geo_tangent"], dtype=float)
        Pi = np.asarray(z["Pi_AT"], dtype=float)

    with np.load(basis_path, allow_pickle=False) as b:
        required_basis = {"W", "K_geo", "R_prime"}
        missing = sorted(required_basis - set(b.files))
        if missing:
            raise ValueError(f"{basis_path.name} lacks basis-resolution arrays: {missing}")
        W = np.asarray(b["W"], dtype=float)
        Kgeo = np.asarray(b["K_geo"], dtype=float)
        Rprime = np.asarray(b["R_prime"], dtype=float)

    # Cross-check the separate repository copies against the canonical NPZ.
    Kcopy = np.load(k_path, allow_pickle=False)
    PGcopy = np.load(pg_path, allow_pickle=False)
    Xcsv = np.genfromtxt(x_csv_path, delimiter=",", comments="#")
    if Xcsv.ndim == 1:
        Xcsv = Xcsv.reshape(1, -1)
    Xcsv = Xcsv[np.isfinite(Xcsv).all(axis=1)]
    if X.shape != (64, 3) or Q.shape != (192, 188) or adjacency.shape != (64, 64):
        raise AssertionError(f"unexpected geometry/tangent shapes: X={X.shape}, Q={Q.shape}, adjacency={adjacency.shape}")
    if K0.shape != (188, 188) or PG.shape != (188, 188) or W.shape != (188, 188):
        raise AssertionError("K0, P_G and W must be 188x188")
    if A.shape != (188, 64) or U.shape != (188, 64) or Pi.shape != (64, 64):
        raise AssertionError("geometric/Anti-Twin maps have unexpected shapes")
    if not np.array_equal(Kcopy, K0):
        raise AssertionError("artifacts/K0.npy is not byte-value identical to K0 in the canonical NPZ")
    if not np.array_equal(PGcopy, PG):
        raise AssertionError("artifacts/P_G.npy is not byte-value identical to P_G in the canonical NPZ")
    if Xcsv.shape != X.shape or np.max(np.abs(Xcsv - X)) > 1e-12:
        raise AssertionError("the committed X_Oh_reconstructed.csv does not match the canonical NPZ coordinates")

    I188, I64 = np.eye(188), np.eye(64)
    norm = lambda M: float(np.linalg.norm(M, ord="fro"))
    rel = lambda M, N: norm(M - N) / max(norm(N), 1e-30)

    # Reproduce the archived basis transport: W maps the stored K0/P_G
    # coordinates to a basis in which the geometric tangent action is tested.
    Kgeo_rebuilt = W.T @ K0 @ W
    PGgeo = W.T @ PG @ W
    AAt = A @ A.T
    Unew_basis = PGgeo @ A
    u, singular, vh = np.linalg.svd(Unew_basis, full_matrices=False)
    if singular.min() <= 1e-12:
        raise AssertionError("transported geometric polar map is rank deficient")
    Unew = u @ vh

    residuals = {
        "X_csv_vs_npz_max_abs": float(np.max(np.abs(Xcsv - X))),
        "K0_npy_vs_npz_max_abs": float(np.max(np.abs(Kcopy - K0))),
        "P_G_npy_vs_npz_max_abs": float(np.max(np.abs(PGcopy - PG))),
        "Q_tangent_orthogonality_fro": norm(Q.T @ Q - I188),
        "A_orthogonality_fro": norm(A.T @ A - I64),
        "W_orthogonality_fro": norm(W.T @ W - I188),
        "K_geo_archive_vs_WtK0W_fro": norm(Kgeo - Kgeo_rebuilt),
        "P_G_transport_vs_AAt_fro": norm(PGgeo - AAt),
        "R_geo_transport_vs_Rprime_fro": norm(W @ R @ W.T - Rprime),
        "geometric_intertwiner_R_A_minus_A_Pi_fro": norm(R @ A - A @ Pi),
        "transported_polar_intertwiner_R_Unew_minus_Unew_Pi_fro": norm(R @ Unew - Unew @ Pi),
        "transported_K_geo_commutator_fro": norm(R @ Kgeo - Kgeo @ R),
        "transported_P_G_commutator_fro": norm(R @ PGgeo - PGgeo @ R),
        "transported_kernel_Kgeo_A_fro": norm(Kgeo @ A),
        "raw_stored_coordinate_R_K0_commutator_fro": norm(R @ K0 - K0 @ R),
        "K_geo_spectrum_max_abs_difference": float(np.max(np.abs(
            np.linalg.eigvalsh((Kgeo + Kgeo.T) / 2)
            - np.linalg.eigvalsh((K0 + K0.T) / 2)
        ))),
    }

    if residuals["Q_tangent_orthogonality_fro"] > 1e-8:
        raise AssertionError("Q_tangent is not orthonormal")
    if residuals["A_orthogonality_fro"] > 1e-8:
        raise AssertionError("A_geometry_orthonormal is not orthonormal")
    for key in (
        "W_orthogonality_fro", "K_geo_archive_vs_WtK0W_fro",
        "P_G_transport_vs_AAt_fro", "R_geo_transport_vs_Rprime_fro",
        "geometric_intertwiner_R_A_minus_A_Pi_fro",
        "transported_polar_intertwiner_R_Unew_minus_Unew_Pi_fro",
        "transported_K_geo_commutator_fro", "transported_P_G_commutator_fro",
        "transported_kernel_Kgeo_A_fro", "K_geo_spectrum_max_abs_difference",
    ):
        if residuals[key] > 1e-8:
            raise AssertionError(f"original-data basis-transport check failed: {key}={residuals[key]}")

    # The transported involution is an orthogonal grading. Its off-diagonal
    # block for K_geo is exactly zero up to the archived numerical tolerance.
    Pplus = (I188 + R) / 2
    Pminus = (I188 - R) / 2
    parity_block = Pplus.T @ Kgeo @ Pminus
    residuals["K_geo_AntiTwin_parity_changing_block_fro"] = norm(parity_block)
    if residuals["K_geo_AntiTwin_parity_changing_block_fro"] > 1e-8:
        raise AssertionError("transported K_geo has a nonzero Anti-Twin parity-changing block")

    return {
        "status": "EXACT_NUMERICAL_CERTIFICATE_WITH_ORIGINAL_REPOSITORY_ARRAYS",
        "sources": {
            "canonical_arrays": "data/RGS_PSU_all_matrices.npz",
            "basis_transport": "data/rgs_188d/RGS_PSU_basis_resolution.npz",
            "coordinate_copy": "data/rgs_188d/X_Oh_reconstructed.csv",
            "K0_copy": "artifacts/K0.npy",
            "P_G_copy": "artifacts/P_G.npy",
            "basis_transport_generator": "scripts/rgs_psu_resolve_basis.py",
        },
        "shapes": {
            "X_Oh_reconstructed": list(X.shape),
            "Q_tangent": list(Q.shape),
            "K0": list(K0.shape),
            "P_G": list(PG.shape),
            "A_geometry_orthonormal": list(A.shape),
            "Pi_AT": list(Pi.shape),
            "W": list(W.shape),
            "K_geo": list(Kgeo.shape),
        },
        "array_identity_checks": {
            "X_csv_matches_canonical_npz": True,
            "K0_npy_matches_canonical_npz_exactly": True,
            "P_G_npy_matches_canonical_npz_exactly": True,
        },
        "basis_transport": {
            "status": "CONSTRUCTED_ORTHOGONAL_BASIS_TRANSPORT; not an independently recovered historical basis map",
            "definition": "K_geo=W.T*K0*W; P_G_geo=W.T*P_G*W",
            "spectrum_preserved": True,
            "geometric_kernel_alignment": "P_G_geo=A*A.T",
            "commutator": "[R_geo,K_geo]=0 within numerical tolerance",
            "warning": "W is the explicit basis-resolution construction in scripts/rgs_psu_resolve_basis.py. It resolves the coordinate mismatch by transport; it does not prove that the untransported archived K0 was originally expressed in Q_tangent coordinates.",
        },
        "geometric_intertwiner": {
            "map": "A_geometry_orthonormal: R^64 -> R^188",
            "identity": "R_geo*A=A*Pi_AT",
            "status": "NUMERICALLY_VERIFIED_ON_COMMITTED_ORIGINAL_ARRAYS",
        },
        "transported_operator": {
            "operator": "K_geo=W.T*K0*W",
            "kernel": "K_geo*A=0",
            "AntiTwin_commutator": "[R_geo,K_geo]=0 within numerical tolerance",
            "parity_changing_block": "P_even.T*K_geo*P_odd=0 within numerical tolerance",
            "interpretation": "basis-transported finite operator; not a continuum PSU field operator",
        },
        "raw_coordinate_diagnostic": {
            "commutator": "[R_geo,K0] in the untransported stored arrays",
            "value_frobenius": residuals["raw_stored_coordinate_R_K0_commutator_fro"],
            "status": "CONDITIONAL_ONLY: no independent historical basis identifier for raw K0",
        },
        "residuals": residuals,
        "continuum_psu_operator": {
            "status": "OPEN",
            "metric": None,
            "underlying_space_or_bundle": None,
            "operator_formula": None,
            "domain_codomain": None,
            "grading": None,
            "boundary_conditions": None,
            "regularity_and_self_adjoint_extension": None,
            "G_representation_on_domain_codomain": None,
            "normalized_states_and_coupling_element": None,
            "reason": "The finite 188D arrays and their explicit basis-transport certificate do not define a continuum PSU metric operator or its domain.",
        },
        "throat_coupling": {
            "status": "OPEN",
            "reason": "The 64-to-188 geometric intertwiner is not a chain/cohomology map into the relative throat group H^2(K,K_- union K_0).",
        },
    }



def compute_radial_spin_transport():
    """Evaluate the repository's Kerr-like radial Levi-Civita spin transport."""
    from audits.psu_kerrlike_spin_connection import full_line_integrals, radial_coefficients

    r0, oblateness, J, chi = 1.7, 0.6, 0.23, 0.5
    I03, I12 = full_line_integrals(chi, r0, oblateness, J, n=20000)

    # A Dirac representation for signature (-,+,+,+):
    # gamma^0=i sigma_1 tensor I; gamma^j=sigma_2 tensor sigma_j.
    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    I2, I4 = np.eye(2, dtype=complex), np.eye(4, dtype=complex)
    gamma = (
        1j * np.kron(s1, I2),
        np.kron(s2, s1),
        np.kron(s2, s2),
        np.kron(s2, s3),
    )
    eta = (-1, 1, 1, 1)
    clifford_error = 0.0
    for a in range(4):
        for b in range(4):
            target = 2 * eta[a] * I4 if a == b else np.zeros((4, 4), dtype=complex)
            clifford_error = max(clifford_error, float(np.linalg.norm(
                gamma[a] @ gamma[b] + gamma[b] @ gamma[a] - target, ord="fro"
            )))
    gamma03 = 0.5 * (gamma[0] @ gamma[3] - gamma[3] @ gamma[0])
    gamma12 = 0.5 * (gamma[1] @ gamma[2] - gamma[2] @ gamma[1])
    commutator_generators = float(np.linalg.norm(
        gamma03 @ gamma12 - gamma12 @ gamma03, ord="fro"
    ))
    if clifford_error > 1e-12 or commutator_generators > 1e-12:
        raise AssertionError("Dirac Clifford representation or commuting radial generators failed")
    if np.linalg.norm(gamma03 @ gamma03 - I4) > 1e-12:
        raise AssertionError("gamma03 must square to +I in this signature")
    if np.linalg.norm(gamma12 @ gamma12 + I4) > 1e-12:
        raise AssertionError("gamma12 must square to -I in this signature")

    # Since the two generators commute, the path-ordered exponential reduces
    # to the closed product of a boost exponential and a rotation exponential.
    W03 = np.cosh(I03 / 2.0) * I4 - np.sinh(I03 / 2.0) * gamma03
    W12 = np.cos(I12 / 2.0) * I4 - np.sin(I12 / 2.0) * gamma12
    Wspin = W03 @ W12
    inverse = np.linalg.inv(Wspin)
    detW = np.linalg.det(Wspin)
    throat03, throat12 = radial_coefficients(0.0, chi, r0, oblateness, J)

    # The doubled-sheet Hermitian hopping block is well-defined even when the
    # Lorentz spin transporter is not unitary in a positive-definite norm.
    Z = np.block([[I4, np.zeros((4, 4))],
                  [np.zeros((4, 4)), -I4]])
    B = np.block([[np.zeros((4, 4)), Wspin.conj().T],
                  [Wspin, np.zeros((4, 4))]])
    hermiticity_error = float(np.linalg.norm(B.conj().T - B, ord="fro"))
    grading_error = float(np.linalg.norm(B @ Z + Z @ B, ord="fro"))
    unitarity_defect = float(np.linalg.norm(Wspin.conj().T @ Wspin - I4, ord="fro"))
    square_defect = float(np.linalg.norm(B @ B - np.eye(8), ord="fro"))

    encode = lambda M: [[f"{x.real:.15g}{x.imag:+.15g}j" for x in row] for row in M]
    if abs(detW - 1.0) > 1e-10:
        raise AssertionError(f"spin transporter determinant is not one: {detW}")
    if np.linalg.norm(Wspin @ inverse - I4, ord="fro") > 1e-12:
        raise AssertionError("spin transporter inverse check failed")
    if hermiticity_error > 1e-12 or grading_error > 1e-12:
        raise AssertionError("interface block Hermiticity or sheet-grading identity failed")
    return {
        "status": "NUMERICALLY_VERIFIED_FOR_DECLARED_KERRLIKE_METRIC_AND_RADIAL_PATH",
        "source": "research/PSU_KERRLIKE_RADIAL_SPIN_CONNECTION_2026-12-07.md",
        "implementation": "audits/psu_kerrlike_spin_connection.py",
        "operator": "nabla_ell^spin = partial_ell + (1/4)*(omega_03,ell*gamma^03 + omega_12,ell*gamma^12)",
        "parameters": {"r0": r0, "oblateness_a": oblateness, "J_ADM": J, "chi": chi},
        "radial_integrals": {"I03": I03, "I12": I12},
        "throat_connection_coefficients": {"omega_03,ell": throat03, "omega_12,ell": throat12},
        "Clifford_and_path_checks": {
            "signature": "(-,+,+,+)",
            "Clifford_relation_max_fro": clifford_error,
            "commutator_gamma03_gamma12_fro": commutator_generators,
            "gamma03_squared_plus_identity_fro": float(np.linalg.norm(gamma03 @ gamma03 - I4)),
            "gamma12_squared_minus_identity_fro": float(np.linalg.norm(gamma12 @ gamma12 + I4)),
        },
        "spin_transporter": {
            "formula": "exp[-(I03*gamma03 + I12*gamma12)/2]",
            "matrix_4x4": encode(Wspin),
            "determinant": {"real": float(detW.real), "imag": float(detW.imag)},
            "inverse_residual_fro": float(np.linalg.norm(Wspin @ inverse - I4, ord="fro")),
            "positive_definite_unitarity_defect_fro": unitarity_defect,
            "classification": "Spin(1,3) Dirac-representation transporter; not a unitary matrix in the standard positive-definite inner product",
        },
        "two_sheet_interface_block": {
            "definition": "B=[[0,Wspin^dagger],[Wspin,0]]",
            "hermiticity_residual_fro": hermiticity_error,
            "anticommutator_with_sheet_grading_residual_fro": grading_error,
            "B_squared_minus_identity_fro": square_defect,
            "interpretation": "Hermitian hopping block; B^2=I is not asserted because Wspin is not unitary",
            "scalar_coupling_matrix_element": "OPEN: lambda, endpoint states and their normalization are not specified",
        },
        "scope": "This is the torsion-free Levi-Civita radial spin connection of the declared Kerr-like metric, not an independently varied PSU connection or a full 4D Dirac operator.",
    }

def compute_certificate():
    source = run_audit()
    M = matrix(source["harmonic_sector"]["gram_matrix_M"])
    Q = matrix(source["anisotropy"]["Q"])
    rhoT = matrix(source["anti_twin"]["rho_T"])
    rhoR = matrix(source["D4"]["rho_R"])
    rhoS = matrix(source["D4"]["rho_S"])
    n = M.rows
    I = sp.eye(n)
    eps, eta = sp.symbols("epsilon eta", real=True)
    Pminus = (I - rhoT) / 2
    Pplus = (I + rhoT) / 2
    K_eff = M + eps * Q + eta * M * Pminus
    D = sp.simplify(M.inv() * K_eff)

    commutators = {
        "D4_R": sp.simplify(D * rhoR - rhoR * D),
        "D4_S": sp.simplify(D * rhoS - rhoS * D),
        "AntiTwin": sp.simplify(D * rhoT - rhoT * D),
    }
    if any(value != sp.zeros(n) for value in commutators.values()):
        raise AssertionError("finite effective operator fails an asserted symmetry")
    if sp.simplify(D.T * M - M * D) != sp.zeros(n):
        raise AssertionError("effective operator is not M-self-adjoint")
    if Pminus**2 != Pminus or Pplus**2 != Pplus or Pplus * Pminus != sp.zeros(n):
        raise AssertionError("invalid Anti-Twin parity projectors")
    cross_block = sp.simplify(Pplus.T * M * D * Pminus)
    if cross_block != sp.zeros(n):
        raise AssertionError("parity-changing coupling block is not zero")

    lam = sp.symbols("lambda")
    normalized_characteristic = sp.factor((K_eff - lam * M).det() / M.det())
    expected = sp.factor(
        (1 + eta - lam)
        * (1 + eps / 8 - lam)
        * (1 + eps / 4 + eta - lam)
    )
    if sp.factor(normalized_characteristic - expected) != 0:
        raise AssertionError("generalized characteristic polynomial mismatch")

    stringify = lambda X: [[str(x) for x in row] for row in X.tolist()]
    radial_spin_transport = compute_radial_spin_transport()
    return {
        "status": "EXACT_CERTIFICATE_WITHIN_FINITE_CONSTITUTIVE_MODEL",
        "model": {
            "carrier": "H=ker(B1) intersect ker(B2.T), dimension 3",
            "metric": "M=H_basis.T*H_basis, exact positive-definite Gram matrix",
            "quadratic_form_operator": "K_eff=M+epsilon*Q+eta*M*P_odd",
            "induced_endomorphism": "D=M^{-1}K_eff",
            "domain_codomain": "same finite-dimensional rational harmonic cochain space, extended polynomially in epsilon,eta",
            "boundary_conditions": "not applicable: finite-dimensional closed algebraic carrier; no continuum boundary-value problem is defined",
            "self_adjointness": "D^T M=M D, exact",
            "parameter_dependence": "real formal parameters epsilon, eta; no fitted or physical values assigned",
            "origin": "explicit D4 x Anti-Twin invariant constitutive ansatz in audits/audit_m3_harmonic_psu_antitwin_effective_action.py",
        },
        "commutator": {
            "convention": "[D,rho]=D rho-rho D",
            "D4_R": stringify(commutators["D4_R"]),
            "D4_S": stringify(commutators["D4_S"]),
            "AntiTwin": stringify(commutators["AntiTwin"]),
            "all_exactly_zero": True,
            "interpretation": "The finite three-mode source operator is equivariant by construction.",
        },
        "coupling": {
            "states": "Anti-Twin even and odd harmonic subspaces im(Pplus), im(Pminus)",
            "inner_product": "<u,v>_M=u.T*M*v",
            "normalization": "orthogonal projectors are M-self-adjoint; no individual normalized eigenvectors selected",
            "parity_changing_block": "P_even.T*M*D*P_odd",
            "matrix": stringify(cross_block),
            "exact_value": 0,
            "scope": "finite three-mode constitutive model only; not a V6-to-throat or microscopic PSU coupling coefficient",
        },
        "spectrum": {
            "generalized_characteristic": str(normalized_characteristic),
            "squared_frequency_factors": ["1+eta", "1+epsilon/8", "1+epsilon/4+eta"],
            "status": "EXACT_MODEL_IDENTITY; epsilon and eta are not empirically or physically calibrated",
        },
        "original_data": compute_original_data_certificate(),
        "radial_spin_transport": radial_spin_transport,
        "continuum_psu_operator": {
            "status": "OPEN",
            "metric": None,
            "underlying_space_or_bundle": None,
            "operator_formula": None,
            "domain_codomain": None,
            "grading": None,
            "boundary_conditions": None,
            "regularity_and_self_adjoint_extension": None,
            "G_representation_on_domain_codomain": None,
            "normalized_states_and_coupling_element": None,
            "available_geometric_seed": "A two-ended Kerr-like metric, orthonormal coframe, torsion-free Levi-Civita connection and radial spin transporter are specified in the repository.",
            "reason": "The available seed is not yet a matter-derived independent two-sheet PSU connection or a complete 4D Dirac boundary-value operator with fixed spin-bundle matching, domain, gauge link and normalized endpoint states.",
        },
        "relationship_to_adiprasito_9_2": {
            "required_hypothesis": False,
            "conclusion": "H4 is an auxiliary PSU programme, not a hypothesis of Theorem 9.2; no result here advances the PL metro, homology-injection, Artinian reduction, or Lefschetz obligations.",
        },
        "status_table": {
            "finite_three_mode_constitutive_operator": "EXACT_CERTIFICATE",
            "D4_and_AntiTwin_commutators_for_that_operator": "EXACT_CERTIFICATE_ZERO",
            "original_repository_64_to_188_geometric_intertwiner": "NUMERICALLY_VERIFIED",
            "transported_188D_operator_commutator": "NUMERICALLY_VERIFIED_WITHIN_CONSTRUCTED_BASIS_TRANSPORT",
            "raw_K0_commutator_in_unidentified_basis": "CONDITIONAL",
            "radial_spin_transport": "NUMERICALLY_VERIFIED_FOR_DECLARED_KERRLIKE_METRIC_AND_RADIAL_PATH",
        "continuum_non_equivariant_PSU_operator": "OPEN",
            "V6_to_relative_throat_coupling": "OPEN",
            "physical_validation": "NOT_CLAIMED",
            "contribution_to_Adiprasito_9_2": "NONE",
        },
    }


def reproducibility_summary(result):
    original = result["original_data"]
    r = original["residuals"]
    return {
        "status": result["status"],
        "finite_three_mode_model": "EXACT_CERTIFICATE; D4 and Anti-Twin commutators vanish exactly",
        "original_repository_arrays": {
            "canonical_source": original["sources"]["canonical_arrays"],
            "basis_transport_source": original["sources"]["basis_transport"],
            "X_shape": original["shapes"]["X_Oh_reconstructed"],
            "K0_shape": original["shapes"]["K0"],
            "P_G_shape": original["shapes"]["P_G"],
            "K0_and_P_G_standalone_copies": "EXACT_ARRAY_MATCH",
            "coordinate_csv": "MATCHES_CANONICAL_NPZ",
        },
        "geometric_64_to_188_intertwiner": {
            "status": "NUMERICALLY_VERIFIED",
            "identity": "R_geo*A_geometry_orthonormal=A_geometry_orthonormal*Pi_AT",
            "residual": "WITHIN_1E-8",
        },
        "basis_transport": {
            "status": "CONSTRUCTED_ORTHOGONAL_TRANSPORT; not an independently recovered historical basis map",
            "W_orthogonality": "WITHIN_1E-8",
            "K_geo_equals_WtK0W": "WITHIN_1E-8",
            "transported_P_G_equals_AAt": "WITHIN_1E-8",
            "K_geo_spectrum_matches_K0": "WITHIN_1E-8",
            "R_geo_commutes_with_K_geo": "WITHIN_1E-8",
            "parity_changing_block": "ZERO_WITHIN_1E-8",
        },
        "raw_R_geo_K0_commutator": {
            "status": "CONDITIONAL_ONLY",
            "reason": "The untransported K0 coordinate basis has no independent historical basis identifier.",
        },
        "radial_spin_transport": {
            "status": result["radial_spin_transport"]["status"],
            "source": result["radial_spin_transport"]["source"],
            "operator": result["radial_spin_transport"]["operator"],
            "interface_block": result["radial_spin_transport"]["two_sheet_interface_block"]["interpretation"],
        },
        "continuum_non_equivariant_PSU_operator": "OPEN",
        "V6_to_relative_throat_coupling": "OPEN",
        "Adiprasito_9_2_hypothesis": False,
        "physical_validation": "NOT_CLAIMED",
    }


def main():
    result = compute_certificate()
    output = ROOT / "audits" / "Q6_H4_PSU_OPERATOR_BOUNDARY.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(reproducibility_summary(result), indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
