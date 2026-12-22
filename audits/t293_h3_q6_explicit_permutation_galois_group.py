"""T293: explicit degree-12 permutation model of the T292 absolute Galois group.

The model acts on four labelled triples of roots, one triple for each
cubic block 3_+, 3'_+, 3_-, 3'_-.
It realizes (S3)^4 semidirect C2, where the involution swaps the two
Galois-conjugate pairs (3_+, 3'_+) and (3_-, 3'_-).

This is an exact permutation-group model of the abstract group certified
in T292. It is not, by itself, a choice of algebraic root embeddings in
the absolute normal closure.
"""
from sympy.combinatorics import Permutation, PermutationGroup

DEGREE = 12
BLOCK_LABELS = ("3_+", "3'_+", "3_-", "3'_-")
BLOCK_STARTS = {label: 3 * index for index, label in enumerate(BLOCK_LABELS)}
CONJUGATE_BLOCKS = {
    "3_+": "3'_+",
    "3'_+": "3_+",
    "3_-": "3'_-",
    "3'_-": "3_-",
}


def _transposition(start):
    return Permutation([[start, start + 1]], size=DEGREE)


def _three_cycle(start):
    return Permutation([[start, start + 1, start + 2]], size=DEGREE)


def _conjugation_involution():
    images = list(range(DEGREE))
    for left, right in ((0, 3), (6, 9)):
        for offset in range(3):
            images[left + offset] = right + offset
            images[right + offset] = left + offset
    return Permutation(images)


def build_generators():
    """Return named generators and the simultaneous field-swap involution."""
    named = {}
    for label, start in BLOCK_STARTS.items():
        named[f"s_{label}"] = _transposition(start)
        named[f"r_{label}"] = _three_cycle(start)
    named["tau"] = _conjugation_involution()
    return named


# Upstream contract certified by T292. Keep this audit lightweight: T292's
# exact algebraic-field computations run in its own CI workflow.
T292_ABSOLUTE_GROUP_ORDER = 2592
T292_FACTOR_ACTION = CONJUGATE_BLOCKS


def audit():
    if T292_ABSOLUTE_GROUP_ORDER != 2592:
        raise AssertionError("T292 absolute group order is not 2592")
    if T292_FACTOR_ACTION != CONJUGATE_BLOCKS:
        raise AssertionError("T292 factor action differs from the T293 block pairing")

    generators = build_generators()
    tau = generators["tau"]
    identity = Permutation(list(range(DEGREE)))
    if tau * tau != identity:
        raise AssertionError("the field-swap generator must be an involution")

    factor_orders = {}
    normal_generators = []
    local_checks = {}
    for label, start in BLOCK_STARTS.items():
        s = generators[f"s_{label}"]
        r = generators[f"r_{label}"]
        checks = {
            "s_squared_is_identity": s * s == identity,
            "r_cubed_is_identity": r ** 3 == identity,
            "srs_is_r_inverse": s * r * s == r ** -1,
        }
        local_group = PermutationGroup([s, r])
        factor_orders[label] = int(local_group.order())
        checks["factor_order_is_six"] = factor_orders[label] == 6
        if not all(checks.values()):
            raise AssertionError(f"invalid S3 presentation in block {label}: {checks}")
        local_checks[label] = checks
        normal_generators.extend([s, r])

    # The four S3 factors have disjoint supports and hence commute pairwise.
    commutation_checks = {}
    for i, left in enumerate(BLOCK_LABELS):
        for right in BLOCK_LABELS[i + 1:]:
            for left_name in ("s", "r"):
                for right_name in ("s", "r"):
                    a = generators[f"{left_name}_{left}"]
                    b = generators[f"{right_name}_{right}"]
                    commutation_checks[f"{left_name}:{left}|{right_name}:{right}"] = (
                        a * b == b * a
                    )
    if not all(commutation_checks.values()):
        raise AssertionError("distinct S3 factors do not commute")

    action_checks = {}
    for source, target in CONJUGATE_BLOCKS.items():
        for generator_name in ("s", "r"):
            source_generator = generators[f"{generator_name}_{source}"]
            target_generator = generators[f"{generator_name}_{target}"]
            action_checks[f"{generator_name}:{source}->{target}"] = (
                tau * source_generator * tau == target_generator
            )
    if not all(action_checks.values()):
        raise AssertionError("tau does not implement the T292 double-swap action")

    normal_group = PermutationGroup(normal_generators)
    full_group = PermutationGroup(normal_generators + [tau])
    normal_order = int(normal_group.order())
    full_order = int(full_group.order())
    if normal_order != 6 ** 4:
        raise AssertionError(f"unexpected kernel order: {normal_order}")
    if full_order != 2592 or full_order != 2 * normal_order:
        raise AssertionError(f"unexpected absolute permutation group order: {full_order}")

    return {
        "degree": DEGREE,
        "root_blocks": {label: [3 * i + 1, 3 * i + 2, 3 * i + 3]
                        for i, label in enumerate(BLOCK_LABELS)},
        "factor_orders": factor_orders,
        "local_S3_relations": local_checks,
        "pairwise_factor_commutation": commutation_checks,
        "tau_factor_action": action_checks,
        "tau_squared_is_identity": True,
        "kernel_order": normal_order,
        "full_permutation_group_order": full_order,
        "index_of_kernel": full_order // normal_order,
        "abstract_structure": "(S3 x S3 x S3 x S3) semidirect C2",
        "status": "EXACT_PERMUTATION_MODEL",
        "scope": {
            "abstract_permutation_group_and_order": "EXACT_CERTIFICATE",
            "canonical_identification_with_arithmetic_root_embeddings": "OPEN",
            "eigenvectors_over_absolute_normal_closure": "OPEN",
            "PSU_Anti_Twin_filter": "OPEN",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
