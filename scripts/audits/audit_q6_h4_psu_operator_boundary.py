#!/usr/bin/env python3
"""H4 audit: exact finite model versus missing continuum PSU operator.

Reuses the repository's exact M3 harmonic constitutive model. It does NOT
invent a continuum metric/operator. It computes the induced endomorphism
D=M^{-1}K_eff and its exact commutators with D4 and Anti-Twin, together
with the parity-off-diagonal coupling block.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.audit_m3_harmonic_psu_antitwin_effective_action import run_audit


def matrix(values):
    return sp.Matrix([[sp.sympify(x) for x in row] for row in values])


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
    # The source defines K_eff as a quadratic-form operator relative to M.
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

    # Exact parity-changing matrix block in the M inner product.
    cross_block = sp.simplify(Pplus.T * M * D * Pminus)
    if cross_block != sp.zeros(n):
        raise AssertionError("parity-changing coupling block is not zero")

    # The generalized spectrum is inherited from the exact source model.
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
        "representation": {
            "D4_R": stringify(rhoR),
            "D4_S": stringify(rhoS),
            "AntiTwin": stringify(rhoT),
            "AntiTwin_projector_even": stringify(Pplus),
            "AntiTwin_projector_odd": stringify(Pminus),
        },
        "commutator": {
            "convention": "[D,rho]=D rho-rho D",
            "D4_R": stringify(commutators["D4_R"]),
            "D4_S": stringify(commutators["D4_S"]),
            "AntiTwin": stringify(commutators["AntiTwin"]),
            "all_exactly_zero": True,
            "interpretation": "This existing finite operator is equivariant, not the requested non-equivariant continuum PSU operator.",
        },
        "coupling": {
            "states": "Anti-Twin even and odd harmonic subspaces im(Pplus), im(Pminus)",
            "inner_product": "<u,v>_M=u.T*M*v",
            "normalization": "orthogonal projectors are M-self-adjoint; no individual normalized eigenvectors selected",
            "parity_changing_block": "P_even.T*M*D*P_odd",
            "matrix": stringify(cross_block),
            "exact_value": 0,
            "scope": "for this invariant three-mode constitutive model only; it is not a V6-to-throat or microscopic PSU coupling coefficient",
        },
        "spectrum": {
            "generalized_characteristic": str(normalized_characteristic),
            "squared_frequency_factors": [
                "1+eta",
                "1+epsilon/8",
                "1+epsilon/4+eta",
            ],
            "status": "EXACT_MODEL_IDENTITY; epsilon and eta are not empirically or physically calibrated",
        },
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
            "commutator": None,
            "normalized_states_and_coupling_element": None,
            "reason": "The repository sources provide separate metric/coframe and finite constitutive models, but no single declared continuum PSU metric operator with a compatible G-action and normalized states.",
        },
        "geometric_intertwiner_candidate": {
            "source": "archive/recovered_188d/RGS_PSU_construct_geometric_intertwiner.py",
            "source_blob": "d6bc83fa5a44236c027d667feec3b0eab7244cdb",
            "required_inputs": ["X_Oh_reconstructed.npy (64x3 original geometry)", "K0.npy (188x188)", "P_G.npy (188x188)"],
            "proxy_policy": "bridge_arrays.npz is explicitly marked proxy and cannot certify original geometry",
            "direct_commutator_warning": "The script itself says [K0,R_geo] is meaningful only if K0 and Q use the same 188D tangent coordinates.",
            "result": "NOT_RECOMPUTED: required original arrays are not supplied by this repository source audit",
        },
        "relationship_to_adiprasito_9_2": {
            "required_hypothesis": False,
            "conclusion": "H4 is an auxiliary PSU programme, not a hypothesis of Theorem 9.2; no result here advances the PL metro, homology-injection, Artinian reduction, or Lefschetz obligations.",
        },
        "minimum_missing_inputs": [
            "one explicitly chosen PSU spacetime/manifold and nondegenerate metric or tetrad field",
            "a declared vector bundle/cochain/spinor bundle and operator formula on it",
            "a dense domain, grading, boundary conditions and self-adjointness/Fredholm hypotheses where applicable",
            "the actual group action on the same domain and codomain",
            "a specified non-invariant metric/operator if non-equivariance is intended",
            "normalized states or subspaces and a specified inner product for any nonzero coupling claim",
            "a chain/cohomology comparison map if the claim is a V6-to-throat coupling",
        ],
        "status_table": {
            "finite_three_mode_constitutive_operator": "EXACT_CERTIFICATE",
            "D4_and_AntiTwin_commutators_for_that_operator": "EXACT_CERTIFICATE_ZERO",
            "parity_changing_matrix_element_for_that_operator": "EXACT_CERTIFICATE_ZERO",
            "geometric_64_to_188_intertwiner_on_original_arrays": "OPEN",
            "continuum_non_equivariant_PSU_operator": "OPEN",
            "V6_to_relative_throat_coupling": "OPEN",
            "physical_validation": "NOT_CLAIMED",
            "contribution_to_Adiprasito_9_2": "NONE",
        },
    }


def main():
    result = compute_certificate()
    output = ROOT / "audits" / "Q6_H4_PSU_OPERATOR_BOUNDARY.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
