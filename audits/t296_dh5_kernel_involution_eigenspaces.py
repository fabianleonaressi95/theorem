"""T296: exact eigenspace classification of the common T294 kernel stabilizer."""
from __future__ import annotations
import json
import sympy as sp

from audits.t279bis_dh5_cartan_restriction import (
    exact_h3_group, sylow5_representation, audit as t279bis_audit,
)
from audits.t294_dh5_kernel_stabilizer import audit as t294_audit


def same_column_space(A, B):
    A, B = sp.Matrix(A), sp.Matrix(B)
    return A.cols == B.cols and A.rank() == B.rank() == A.row_join(B).rank()


def audit():
    cert = t294_audit()
    elements, _index, _generators = exact_h3_group()
    _sylow, _perms, rho5 = sylow5_representation(elements)
    induced_perm_by_element = {
        g: tuple(p) for g, p in zip(elements, _perms)
    }
    source = t279bis_audit()
    blocks = {row["C2_sign"]: sp.Matrix(row["DH_block_raw_integer_matrix"])
              for row in source["fourier_blocks"]}

    common = cert["blocks"][0]["nonidentity_generator"]
    c2_bit = int(common["C2_bit"])
    if "ambient_permutation_on_five_coordinates" in common:
        # The group enumeration uses the ambient five-coordinate permutation.
        target = (
            tuple(common["ambient_permutation_on_five_coordinates"]),
            c2_bit,
        )
    else:
        # Recover the ambient group element from its faithful induced action
        # on the six Sylow-5 subgroups.
        six_perm = tuple(common["A5_permutation_on_six_Sylow5_subgroups"])
        candidates = [
            g for g in elements
            if g[1] == c2_bit and induced_perm_by_element[g] == six_perm
        ]
        if len(candidates) != 1:
            raise AssertionError(
                "T294 six-point generator does not identify a unique ambient element"
            )
        target = candidates[0]
    if target not in elements:
        raise AssertionError("T294 stabilizer generator not found in ambient group")
    idx = elements.index(target)
    base_R = sp.Matrix(rho5[idx])
    if base_R * base_R != sp.eye(5):
        raise AssertionError("The A5 component is not an involution")

    results = []
    for sign in ("+", "-"):
        B = blocks[sign]
        K = sp.Matrix.hstack(*B.nullspace())
        R = base_R if sign == "+" or target[1] == 0 else -base_R
        if R * R != sp.eye(5):
            raise AssertionError("Signed stabilizer action is not involutive")
        if B * R * K != sp.zeros(5, K.cols):
            raise AssertionError("The T294 kernel is not stable under its stabilizer")

        eigenspaces = {
            "+1": (R - sp.eye(5)).nullspace(),
            "-1": (R + sp.eye(5)).nullspace(),
        }
        eigenspaces = {label: sp.Matrix.hstack(*basis) if basis else sp.zeros(5, 0)
                       for label, basis in eigenspaces.items()}
        comparisons = {}
        for label, E in eigenspaces.items():
            comparisons[label] = {
                "eigenspace_dimension": E.cols,
                "kernel_equals_eigenspace": same_column_space(K, E),
                "sum_rank": K.row_join(E).rank(),
            }
        results.append({
            "C2_sign": sign,
            "kernel_dimension": K.cols,
            "signed_involution_trace": int(sp.trace(R)),
            "signed_involution_eigenspace_dimensions": {
                label: E.cols for label, E in eigenspaces.items()
            },
            "kernel_eigenspace_comparisons": comparisons,
            "kernel_basis": [[str(K[i,j]) for j in range(K.cols)] for i in range(5)],
            "signed_involution_matrix": [[str(R[i,j]) for j in range(5)] for i in range(5)],
        })

    if results[0]["signed_involution_eigenspace_dimensions"] != results[1]["signed_involution_eigenspace_dimensions"]:
        # The C2 sign may interchange the +1 and -1 eigenspaces.
        pass
    return {
        "task": "T296_DH5_KERNEL_INVOLUTION_EIGENSPACES",
        "ambient_group_order": len(elements),
        "common_stabilizer_generator": {
            "A5_coordinate_permutation": list(target[0]),
            "ambient_permutation_on_five_coordinates": list(target[0]),
            "A5_permutation_on_six_Sylow5_subgroups": list(induced_perm_by_element[target]),
            "C2_bit": target[1],
        },
        "blocks": results,
        "interpretation": (
            "Exact comparison of the two T291 kernels with the +/-1 eigenspaces "
            "of the common T294 stabilizer involution. Equality is reported "
            "sector by sector; no D5-IV spectral identification is inferred."
        ),
        "status": "PASS_T296_EXACT_INVOLUTION_EIGENSPACE_AUDIT",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
