"""T294: exact stabilizers of the two T291 DH kernels.

For each exact rational kernel, identify every element of A5 x C2 that
preserves it. Verify that the preserving set is a subgroup, and certify its
order, identity, inverse closure, and multiplication closure exactly.
"""
from __future__ import annotations

import json
import sympy as sp

from audits.t279bis_dh5_cartan_restriction import (
    exact_h3_group, sylow5_representation,
)
from audits.t279bis_dh5_cartan_restriction import audit as t279bis_audit
from audits.t279_h3_q6_plaquette_intertwiner import multiply, inverse_group


def rank(matrix):
    return int(sp.Matrix(matrix).rank())


def stabilizer_certificate(block, elements, rho5, sign):
    B = sp.Matrix(block)
    basis = B.nullspace()
    K = sp.Matrix.hstack(*basis)
    if B.rank() + K.cols != 5:
        raise AssertionError("Rank-nullity mismatch")

    preserving = []
    residual_histogram = {}
    for g, rho in zip(elements, rho5):
        R = sp.Matrix(rho)
        if sign == "-" and g[1]:
            R = -R
        r = rank(B * R * K)
        residual_histogram[str(r)] = residual_histogram.get(str(r), 0) + 1
        if r == 0:
            preserving.append(g)

    group_set = set(elements)
    stabilizer_set = set(preserving)
    # The A5 action is on six Sylow-5 subgroups, hence permutations have degree 6.
    identity = (tuple(range(5)), 0)
    if identity not in group_set or identity not in stabilizer_set:
        raise AssertionError("Identity is missing from the kernel stabilizer")

    closure_checks = 0
    for g in preserving:
        inv = inverse_group(g)
        if inv not in stabilizer_set:
            raise AssertionError("Kernel stabilizer is not inverse-closed")
        for h in preserving:
            product = multiply(g, h)
            if product not in stabilizer_set:
                raise AssertionError("Kernel stabilizer is not multiplication-closed")
            closure_checks += 1

    if len(preserving) != 2:
        raise AssertionError(
            f"Expected the observed order-two stabilizer, got {len(preserving)}"
        )
    nonidentity = [g for g in preserving if g != identity]
    if len(nonidentity) != 1 or multiply(nonidentity[0], nonidentity[0]) != identity:
        raise AssertionError("The nonidentity stabilizer element is not an involution")

    return {
        "C2_sign": sign,
        "kernel_dimension": K.cols,
        "stabilizer_order": len(preserving),
        "stabilizer_elements": [
            {"ambient_permutation_on_five_coordinates": list(p), "C2_bit": int(bit)}
            for p, bit in preserving
        ],
        "nonidentity_generator": {
            "ambient_permutation_on_five_coordinates": list(nonidentity[0][0]),
            {"A5_permutation_on_six_Sylow5_subgroups": list(p), "C2_bit": int(bit)}
            for p, bit in preserving
        ],
        "nonidentity_generator": {
            "A5_permutation_on_six_Sylow5_subgroups": list(nonidentity[0][0]),
            "C2_bit": int(nonidentity[0][1]),
        },
        "is_cyclic_order_two": True,
        "identity_present": True,
        "inverse_closure_verified": True,
        "multiplication_closure_checks": closure_checks,
        "residual_rank_histogram": residual_histogram,
        "kernel_basis_columns": [
            [str(K[i, j]) for j in range(K.cols)] for i in range(K.rows)
        ],
        "status": "EXACT_KERNEL_STABILIZER_CERTIFICATE",
    }


def audit():
    elements, _index, _generators = exact_h3_group()
    _sylow, _perms, rho5 = sylow5_representation(elements)
    source = t279bis_audit()
    matrices = {
        row["C2_sign"]: row["DH_block_raw_integer_matrix"]
        for row in source["fourier_blocks"]
    }
    blocks = [
        stabilizer_certificate(matrices[s], elements, rho5, s)
        for s in ("+", "-")
    ]
    if blocks[0]["stabilizer_elements"] != blocks[1]["stabilizer_elements"]:
        raise AssertionError("The two kernels have different stabilizer elements")
    return {
        "task": "T294_DH5_KERNEL_STABILIZERS",
        "ambient_group_order": len(elements),
        "blocks": blocks,
        "interpretation": (
            "Each operator kernel is preserved by exactly an order-two subgroup "
            "of the specified signed A5 x C2 action. It is not invariant under "
            "the full group and is not thereby an A5 x C2 subrepresentation."
        ),
        "epistemic_status": {
            "stabilizer_elements": "EXACT_CERTIFICATE",
            "subgroup_structure": "EXACT_CERTIFICATE: C2",
            "geometric_interpretation": "OPEN",
            "D5_IV_identification": "OPEN",
        },
        "status": "PASS_T294_DH5_KERNEL_STABILIZERS",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
