"""T293: exact A5 x C2 invariance audit of the T291 DH kernels.

The two 5x5 blocks are rebuilt from the certified T279-bis coefficient
function.  For each sign, compute an exact rational basis of ker(B), then
test whether that kernel is stable under every element of A5 x C2 in the
six-Sylow-5 augmentation representation.  If stable, compute the restricted
representation matrices and verify the representation law exactly.
"""
from __future__ import annotations

import json
import sympy as sp

from audits.t279bis_dh5_cartan_restriction import (
    exact_h3_group, sylow5_representation,
)
from audits.t279bis_dh5_cartan_restriction import audit as t279bis_audit


def matrix_rank(matrix):
    return int(sp.Matrix(matrix).rank())


def serialize_matrix(matrix):
    return [[str(sp.Rational(matrix[i, j])) for j in range(matrix.cols)]
            for i in range(matrix.rows)]


def kernel_certificate(block, elements, rho5, sign):
    B = sp.Matrix(block)
    basis_vectors = B.nullspace()
    K = sp.Matrix.hstack(*basis_vectors) if basis_vectors else sp.zeros(5, 0)
    nullity = K.cols
    if matrix_rank(B) + nullity != 5:
        raise AssertionError(f"C2={sign}: rank-nullity failed")

    residual_ranks = []
    restricted = []
    stable = True
    for (p, bit), rho in zip(elements, rho5):
        R = sp.Matrix(rho)
        if sign == "-":
            R = (-1 if bit else 1) * R
        residual = B * R * K
        residual_rank = matrix_rank(residual)
        residual_ranks.append(residual_rank)
        if residual_rank:
            stable = False

    action_checks = 0
    if stable:
        gram = K.T * K
        if gram.det() == 0:
            raise AssertionError("Kernel basis unexpectedly dependent")
        for (p, bit), rho in zip(elements, rho5):
            R = sp.Matrix(rho)
            if sign == "-":
                R = (-1 if bit else 1) * R
            X = gram.inv() * K.T * R * K
            if K * X != R * K:
                raise AssertionError(f"C2={sign}: restricted action reconstruction failed")
            restricted.append(X)
        index = {element: i for i, element in enumerate(elements)}
        for i, (g, _rho_g) in enumerate(zip(elements, rho5)):
            for j, (h, _rho_h) in enumerate(zip(elements, rho5)):
                # H3 multiplication is represented by the same exact group
                # multiplication used by T279-bis.
                from audits.t279_h3_q6_plaquette_intertwiner import multiply
                k = index[multiply(g, h)]
                if restricted[i] * restricted[j] != restricted[k]:
                    raise AssertionError(f"C2={sign}: kernel action is not a representation")
                action_checks += 1

    return {
        "C2_sign": sign,
        "block_rank": matrix_rank(B),
        "kernel_dimension": nullity,
        "kernel_basis_columns": serialize_matrix(K),
        "kernel_basis_is_exact_rational": True,
        "stable_under_full_A5_x_C2": stable,
        "max_residual_rank_B_R_g_K": max(residual_ranks, default=0),
        "residual_rank_histogram": {
            str(r): residual_ranks.count(r) for r in sorted(set(residual_ranks))
        },
        "restricted_representation_matrices": (
            [serialize_matrix(M) for M in restricted] if stable else None
        ),
        "representation_law_checks": action_checks,
        "interpretation": (
            "The kernel is an invariant subrepresentation of this signed "
            "degree-five A5 x C2 module."
            if stable else
            "The kernel is not invariant under the full signed A5 x C2 action; "
            "its nullity is an operator degeneracy, not an A5 x C2 submodule."
        ),
        "status": "EXACT_KERNEL_AND_GROUP_STABILITY_AUDIT",
    }


def audit():
    elements, _index, _generators = exact_h3_group()
    sylow, _perms, rho5 = sylow5_representation(elements)
    if len(elements) != 120 or len(sylow) != 6:
        raise AssertionError("Unexpected H3/Sylow-5 representation dimensions")

    source = t279bis_audit()
    source_blocks = {
        row["C2_sign"]: row["DH_block_raw_integer_matrix"]
        for row in source["fourier_blocks"]
    }
    certificates = [
        kernel_certificate(source_blocks[sign], elements, rho5, sign)
        for sign in ("+", "-")
    ]
    expected = {"+": 2, "-": 3}
    for cert in certificates:
        if cert["kernel_dimension"] != expected[cert["C2_sign"]]:
            raise AssertionError("T291 kernel dimension changed")

    return {
        "task": "T293_DH5_KERNEL_A5_C2_INVARIANCE",
        "source": "T279-bis exact Fourier blocks; T291 exact rank/nullity",
        "representation": (
            "A5 acts by conjugation on its six Sylow-5 subgroups, "
            "then on the 5D augmentation module; the central C2 acts "
            "by +1 or -1 according to the block sign."
        ),
        "elements_checked_per_block": len(elements),
        "blocks": certificates,
        "epistemic_status": {
            "kernel_bases": "EXACT_CERTIFICATE over Q",
            "kernel_stability": "EXACT_CERTIFICATE over Q",
            "restricted_group_actions": (
                "EXACT_CERTIFICATE" if all(c["stable_under_full_A5_x_C2"]
                                           for c in certificates)
                else "NOT_APPLICABLE_FOR_NONINVARIANT_KERNELS"
            ),
            "geometric_or_Cartan_interpretation": "OPEN",
        },
        "status": "PASS_T293_DH5_KERNEL_A5_C2_INVARIANCE",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
