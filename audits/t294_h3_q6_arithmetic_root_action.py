"""T294: connect the T292 arithmetic conjugation to T293 root permutations.

The four cubic splitting fields are defined over K=Q(sqrt(5)).
T292 certifies exact coefficient conjugacy of each 3/3' cubic pair and
of their degree-six primitive minimal polynomials, with matching
primitive-element coefficients. T293 supplies the faithful degree-12
permutation model. This audit combines those certificates and makes
the induced action on transported root labels explicit.

The root labels in a conjugate block are transported through the field
isomorphism defined by the conjugate primitive generator. They are not
claimed to be independently chosen numerical roots or radical formulas.
"""
from sympy.combinatorics import Permutation

BLOCKS = ("3_+", "3'_+", "3_-", "3'_-")
PARTNER = {
    "3_+": "3'_+",
    "3'_+": "3_+",
    "3_-": "3'_-",
    "3'_-": "3_-",
}
ROOTS_PER_BLOCK = 3
DEGREE = 12


def root_index(block, local_index):
    """Return a one-based label for local root 0, 1, or 2."""
    return 3 * BLOCKS.index(block) + local_index + 1


def transported_root_action():
    """The chosen coefficient-conjugation lift, on transported root labels."""
    images = list(range(1, DEGREE + 1))
    for block in BLOCKS:
        target = PARTNER[block]
        for local_index in range(ROOTS_PER_BLOCK):
            images[root_index(block, local_index) - 1] = root_index(
                target, local_index
            )
    return tuple(images)


def audit():
    from audits.t292_h3_q6_absolute_galois_extension import audit as t292_audit
    from audits.t293_h3_q6_explicit_permutation_galois_group import (
        BLOCK_LABELS as T293_BLOCKS,
        audit as t293_audit,
        build_generators,
    )

    arithmetic = t292_audit()
    permutation_model = t293_audit()
    if tuple(T293_BLOCKS) != BLOCKS:
        raise AssertionError("T293 root-block order differs from T294")

    if arithmetic["absolute_galois_group"]["order"] != 2592:
        raise AssertionError("T292 absolute extension order is not 2592")
    if arithmetic["induced_factor_permutation"] != PARTNER:
        raise AssertionError("T292 arithmetic factor action differs from T294")

    # The field isomorphism on each paired degree-six primitive generator
    # is certified by exact conjugation of its minimal polynomial and by
    # equality of the primitive-element coefficients.
    primitive_checks = {}
    for sign in ("+", "-"):
        pair = arithmetic["conjugate_splitting_field_pairs"][sign]
        checks = pair["checks"]
        required = (
            "cubic_coefficients_conjugate",
            "primitive_element_coefficients_match",
            "primitive_minimal_polynomials_conjugate",
            "both_relative_groups_are_S3",
            "both_splitting_field_degrees_are_six",
        )
        primitive_checks[sign] = {key: bool(checks[key]) for key in required}
        if not all(primitive_checks[sign].values()):
            raise AssertionError(
                f"arithmetic conjugation failed in sign sector {sign}"
            )

    images = transported_root_action()
    tau_roots = Permutation(
        [image - 1 for image in images], size=DEGREE
    )
    identity = Permutation(list(range(DEGREE)))
    if tau_roots * tau_roots != identity:
        raise AssertionError("transported arithmetic conjugation is not involutive")

    generators = build_generators()
    if tau_roots != generators["tau"]:
        raise AssertionError("root action does not match the T293 tau generator")

    root_block_action = {}
    for block in BLOCKS:
        target = PARTNER[block]
        source_roots = [
            root_index(block, i) for i in range(ROOTS_PER_BLOCK)
        ]
        target_roots = [
            root_index(target, i) for i in range(ROOTS_PER_BLOCK)
        ]
        transported = [images[root - 1] for root in source_roots]
        root_block_action[block] = {
            "target_block": target,
            "source_root_labels": source_roots,
            "transported_root_labels": transported,
            "matches_target_labels": transported == target_roots,
        }
        if not root_block_action[block]["matches_target_labels"]:
            raise AssertionError(f"root-label transport failed for {block}")

    if permutation_model["full_permutation_group_order"] != 2592:
        raise AssertionError("T293 permutation model has unexpected order")
    if permutation_model["kernel_order"] != 1296:
        raise AssertionError("T293 kernel has unexpected order")

    return {
        "base_field": "Q(sqrt(5))",
        "ground_field": "Q",
        "coefficient_field_automorphism": "sqrt(5) -> -sqrt(5)",
        "paired_primitive_generator_isomorphisms": primitive_checks,
        "transported_root_labels": {
            "degree": DEGREE,
            "one_based_image_tuple": list(images),
            "permutation_cycles": str(tau_roots),
            "square_is_identity": True,
            "block_action": root_block_action,
        },
        "group_orders": {
            "relative_kernel": permutation_model["kernel_order"],
            "absolute_group": permutation_model["full_permutation_group_order"],
        },
        "status": "EXACT_ARITHMETICALLY_LABELLED_PERMUTATION_MODEL",
        "scope": {
            "coefficient_conjugation_on_primitive_generators": "EXACT_CERTIFICATE",
            "induced_action_on_transported_root_labels": "EXACT_CERTIFICATE",
            "degree_12_permutation_model_order": "EXACT_CERTIFICATE",
            "explicit_radical_or_numerical_root_expressions": "OPEN",
            "canonical_root_ordering independent_of_transport": "OPEN",
            "eigenvectors_over_absolute_normal_closure": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
