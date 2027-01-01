#!/usr/bin/env python3
"""GEOM-BB-30: integral exchange-equivariant B7 -> Q6 chain map.

The two exchanged B7 caps map to the two separate cubical 3-cell boundaries,
not to half of their anti-invariant difference.
"""
import sympy as sp
from pathlib import Path
import sys

# Support direct execution as `python scripts/audits/integral_b7_q6_chain_map.py`.
REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.audits.q6_b7_q6_equivariant_chain_map import (
    bipyramid_data, q6_data
)


def audit():
    b1, b2, d0, d1, gauges, js = bipyramid_data()
    a0, a1, a2 = gauges
    j0, j1, j2 = js
    cells, indices, qb, swaps = q6_data()
    q0, q1, q2 = cells
    qbd1, qbd2 = qb[1], qb[2]
    s0, s1, s2 = swaps

    # c_L = boundary of the left 3-cube (axes 0,1,2).
    c_left = sp.zeros(len(q2), 1)
    for row, coeff in __import__(
        "scripts.audits.q6_b7_q6_equivariant_chain_map",
        fromlist=["boundary_of_cell"]
    ).boundary_of_cell(0, (0, 1, 2), indices[2]).items():
        c_left[row] = coeff
    c_right = s2 * c_left
    z = c_left - c_right

    # Integral map: U_0 -> c_left, L_0 -> -c_right; all other
    # degree-two generators map to zero. F_0 collapses to origin; F_1=0.
    f0 = sp.zeros(64, 9)
    f0[0, :] = sp.ones(1, 9)
    f1 = sp.zeros(192, 21)
    f2 = sp.zeros(240, 14)
    f2[:, 0] = c_left
    f2[:, 7] = -c_right

    # Exact integer chain-map and exchange-equivariance identities.
    assert qbd1 * f1 == f0 * b1
    assert qbd2 * f2 == f1 * b2
    assert s0 * f0 == f0 * j0
    assert s1 * f1 == f1 * j1
    assert s2 * f2 == f2 * j2
    assert qbd2 * c_left == sp.zeros(192, 1)
    assert qbd2 * c_right == sp.zeros(192, 1)
    assert z == c_left - c_right
    assert qbd2 * z == sp.zeros(192, 1)
    assert s2 * z == -z
    assert sum(1 for x in z if x != 0) == 12

    # Fundamental B7 cycle maps to the primitive integral anti-invariant cycle.
    fundamental = sp.ones(14, 1)
    assert b2 * fundamental == sp.zeros(21, 1)
    assert f2 * fundamental == z

    # Weighted sheaf-chain version, using the exact diagonal gauge matrices.
    t0, t1, t2 = a0.inv(), a1.inv(), a2.inv()
    fw0, fw1, fw2 = f0 * t0, f1 * t1, f2 * t2
    assert qbd1 * fw1 == fw0 * d0.T
    assert qbd2 * fw2 == fw1 * d1.T
    assert s0 * fw0 == fw0 * j0
    assert s1 * fw1 == fw1 * j1
    assert s2 * fw2 == fw2 * j2
    weighted_fundamental = t2.inv() * fundamental
    assert fw2 * weighted_fundamental == z

    # Reduction mod 2 is legitimate for the integral cellular chain map.
    # Check integrality explicitly, then reduce the already-verified integer
    # chain-map/equivariance residuals. This avoids treating SymPy's ordinary
    # integer matrix multiplication as arithmetic in the quotient ring.
    integral_matrices = (
        f0, f1, f2, b1, b2, qbd1, qbd2, s0, s1, s2, j0, j1, j2
    )
    assert all(sp.denom(entry) == 1
               for matrix in integral_matrices for entry in matrix)

    def mod2_matrix(matrix):
        return matrix.applyfunc(lambda entry: int(entry) % 2)

    def mod2_residual_is_zero(residual):
        return mod2_matrix(residual) == sp.zeros(*residual.shape)

    assert mod2_residual_is_zero(qbd1 * f1 - f0 * b1)
    assert mod2_residual_is_zero(qbd2 * f2 - f1 * b2)
    assert mod2_residual_is_zero(s0 * f0 - f0 * j0)
    assert mod2_residual_is_zero(s1 * f1 - f1 * j1)
    assert mod2_residual_is_zero(s2 * f2 - f2 * j2)

    f2_mod2 = mod2_matrix(f2)
    fundamental_mod2 = mod2_matrix(fundamental)
    z_mod2 = mod2_matrix(z)
    image_mod2 = mod2_matrix(f2 * fundamental)
    assert image_mod2 == z_mod2
    assert any(int(x) % 2 for x in z)

    return {
        "audit": "GEOM_BB_30_INTEGRAL_B7_Q6_CHAIN_MAP",
        "status": "PASS",
        "integral_chain_map": {
            "F2_U0": "boundary(left cube axes 0,1,2)",
            "F2_L0": "-boundary(right cube axes 3,4,5)",
            "F2_other_faces": 0,
            "F0": "all B7 vertices -> Q6 origin",
            "F1": 0,
            "integer_chain_identities": 2,
            "integer_exchange_equivariance_identities": 3,
            "weighted_sheaf_chain_identities": 2,
            "weighted_exchange_equivariance_identities": 3,
            "fundamental_class_image": "z = boundary(cube_012)-boundary(cube_345)",
            "primitive_cycle_support": 12,
            "status": "EXACT_CERTIFICATE"
        },
        "mod2_reduction": {
            "well_defined": True,
            "chain_map_identities": 2,
            "exchange_equivariance_identities": 3,
            "fundamental_class_image_nonzero": True,
            "image": "c_left + c_right = z mod 2",
            "status": "EXACT_CERTIFICATE"
        },
        "correction_to_previous_no_go": (
            "The earlier factor-two obstruction applied only when both cap "
            "images were constrained to the anti-invariant line Q*z. "
            "Allowing exchanged cap images c_left and -c_right gives an "
            "integral equivariant lift whose sum is the primitive z."
        ),
        "epistemic": {
            "integral_equivariant_chain_map": "EXACT_CERTIFICATE",
            "induced_F2_chain_map": "EXACT_CERTIFICATE",
            "local_geometric_or_simplicial_realization": "OPEN",
            "Hodge_laplacian_intertwining": "OPEN",
            "Cartan_torsion_operator_intertwining": "OPEN"
        }
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
    print("GEOM-BB-30 integral B7-Q6 chain map: PASS")
