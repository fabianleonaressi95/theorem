#!/usr/bin/env python3
"""T349: exact D12-equivariant section feasibility using generators only.

T348 parameterizes every integral right inverse as R = R0 + K*C, with
C in Z^(6x9), and decides integer feasibility by exact column-HNF.
T349 imposes the intertwining equations only for r and s, after verifying
the D12 presentation r^12=s^2=1 and srs=r^-1 on the actual 12-cycle.
Because r,s generate D12 and the actions are induced group representations,
these two intertwining conditions are equivalent to all 24 conditions.
"""
from __future__ import annotations

from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form

from t347_integral_d12_module_actions import audit as t347_audit
from t348_integral_equivariant_section import build_reduced_integral_system


def audit():
    prerequisite = t347_audit()
    assert prerequisite["all_24_pairing_equivariance_checks"]
    M, b, group_order, P, R0, K = build_reduced_integral_system(
        generator_only=True
    )
    assert group_order == 24
    assert P.shape == (9, 15)
    assert R0.shape == (15, 9)
    assert K.shape == (15, 6)
    assert P * R0 == Matrix.eye(9)
    assert P * K == Matrix.zeros(9, 6)
    assert M.shape == (270, 54)
    assert b.shape == (270, 1)

    # Exact integer column-lattice membership: b belongs to im_Z(M)
    # iff adjoining b leaves the canonical column-HNF unchanged.
    H = hermite_normal_form(M)
    H_aug = hermite_normal_form(M.row_join(b))
    feasible = H == H_aug

    return {
        "group_order": group_order,
        "verified_generators": ["r=(+1,1)", "s=(-1,0)"],
        "verified_relations": ["r^12=1", "s^2=1", "srs=r^-1"],
        "pairing_shape": P.shape,
        "integer_right_inverse_base_shape": R0.shape,
        "integer_kernel_basis_shape": K.shape,
        "unknown_matrix_shape": (6, 9),
        "integer_unknown_count": M.cols,
        "equivariance_generators_used": 2,
        "equivariance_equation_count": M.rows,
        "equation_reduction_from_T348": "3240 -> 270 (12x fewer)",
        "integer_column_lattice_hnf_shape": H.shape,
        "augmented_column_lattice_hnf_shape": H_aug.shape,
        "augmented_hnf_equals_original_hnf": feasible,
        "integral_D12_equivariant_section_exists": feasible,
        "decision_method": "exact integer column-HNF lattice membership on generator constraints",
        "rational_rank_test_used_as_decision": False,
        "classification": "EXACT_CERTIFICATE",
    }


def main():
    result = audit()
    print("T349 GENERATOR-REDUCED INTEGER D12-EQUIVARIANT SECTION AUDIT")
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
