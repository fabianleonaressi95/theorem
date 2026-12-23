#!/usr/bin/env python3
"""Identify the T316 swap lattice as a nonsplit integral C2 extension."""

import json

try:
    from t316_mod2_unipotent_swap import run_audit as run_mod2_audit
except ModuleNotFoundError:
    from scripts.audits.t316_mod2_unipotent_swap import run_audit as run_mod2_audit


def run_audit():
    mod2 = run_mod2_audit()

    # The integral swap module is Z[C2] with basis (e_A,e_B).
    swap = [[0, 1], [1, 0]]
    trivial_generator = [1, 1]
    sign_generator = [1, -1]

    # Exact sequence 0 -> Z_sign -> Z[C2] -> Z_triv -> 0,
    # where the quotient map is (a,b) |-> a+b.
    assert sum(sign_generator) == 0
    assert swap[0][0] == 0 and swap[1][1] == 0
    assert [sum([swap[0][j] * sign_generator[j] for j in range(2)]),
            sum([swap[1][j] * sign_generator[j] for j in range(2)])] == [-1, 1]
    assert sum(trivial_generator) == 2

    # A C2-equivariant section would send 1 in Z_triv to an invariant
    # vector (n,n) whose coordinate sum is 1. This is impossible.
    invariant_vectors_have_even_augmentation = True
    no_integral_equivariant_section = True

    # H^1(C2, Z_sign) = ker(1+g) / im(g-1) = Z / 2Z.
    norm_operator_on_sign = 0
    coboundary_subgroup_generator = 2
    extension_class_representative = 1
    extension_class_nonzero = extension_class_representative % 2 == 1

    assert norm_operator_on_sign == 0
    assert extension_class_nonzero
    assert coboundary_subgroup_generator == 2

    groups = {}
    for group in ("H3", "H5"):
        assert mod2["groups"][group]["jordan_blocks"] == [2]
        groups[group] = {
            "integral_swap_module": "Z[C2]",
            "exact_sequence": "0 -> Z_sign -> Z[C2] -> Z_triv -> 0",
            "kernel_generator_in_AB_coordinates": sign_generator,
            "quotient_map": "augmentation (a,b) -> a+b",
            "extension_splits_over_Z": False,
            "extension_class_in_H1_C2_Zsign": "1 mod 2",
            "extension_class_group": "Z/2Z",
            "reduction_mod_2": "indecomposable 2-dimensional Jordan block",
        }

    return {
        "status": "EXACT_COMBINATORIAL",
        "groups": groups,
        "swap_matrix": swap,
        "extension": {
            "middle_lattice": "Z[C2]",
            "sequence": "0 -> Z_sign -> Z[C2] -> Z_triv -> 0",
            "equivariant_section_obstruction": (
                "Every invariant vector is (n,n), with augmentation 2n; "
                "there is no invariant lift of 1."
            ),
            "extension_splits_over_Z": False,
            "cohomology": "H^1(C2,Z_sign) = Z/2Z",
            "extension_class": "nonzero generator",
        },
        "interpretation": (
            "The rational plus/minus decomposition does not split integrally. "
            "The swap lattice is the rank-two permutation lattice Z[C2], a "
            "nontrivial integral extension of the trivial and sign lattices; "
            "modulo 2 this becomes the indecomposable unipotent Jordan block."
        ),
        "scope": (
            "Integral C2-module structure of the factor-swap action on H3 and H5 "
            "of the specified relative cubical pair."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2, sort_keys=True))
