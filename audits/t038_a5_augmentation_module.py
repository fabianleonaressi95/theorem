"""Exact rational augmentation-module audit for the degree-five A5 action."""
from __future__ import annotations
import importlib.util
from pathlib import Path
from collections import Counter
from fractions import Fraction

def load_t037():
    path = Path(__file__).with_name("t037_a5_five_a4_classes.py")
    spec = importlib.util.spec_from_file_location("t037_exact", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load T037 exact A5 action")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))

def permutation_order(p):
    identity = tuple(range(len(p)))
    power = identity
    for n in range(1, 61):
        power = compose(p, power)
        if power == identity:
            return n
    raise AssertionError("Permutation order exceeded group order bound")

def audit() -> dict:
    source = load_t037().audit()
    perms = {tuple(p) for p in source["induced_permutations"]}
    if len(perms) != 60:
        raise AssertionError(f"Expected 60 distinct permutations, got {len(perms)}")
    orders = Counter(permutation_order(p) for p in perms)
    expected_orders = {1: 1, 2: 15, 3: 20, 5: 24}
    if dict(orders) != expected_orders:
        raise AssertionError(f"Unexpected A5 element-order distribution: {dict(orders)}")
    fixed = Counter(sum(1 for i, image in enumerate(p) if i == image) for p in perms)
    expected_fixed = {5: 1, 1: 15, 2: 20, 0: 24}
    if dict(fixed) != expected_fixed:
        raise AssertionError(f"Unexpected permutation character: {dict(fixed)}")
    chi4 = (4, 0, 1, -1, -1)
    class_sizes = (1, 15, 20, 12, 12)
    inner_product = Fraction(sum(s * v * v for s, v in zip(class_sizes, chi4)), 60)
    if inner_product != 1:
        raise AssertionError(f"Augmentation character is not irreducible: {inner_product}")
    return {
        "passed": True,
        "source": "T037 exact conjugation action of 2I on five conjugate 2T subgroups",
        "group_order": len(perms),
        "permutation_module": "Q^5 = Q*(1,1,1,1,1) direct_sum W",
        "augmentation_module": "W = {x in Q^5 : sum(x_i)=0}",
        "augmentation_dimension": 4,
        "element_order_distribution": dict(sorted(orders.items())),
        "permutation_character_fixed_point_distribution": dict(sorted(fixed.items())),
        "augmentation_character_by_A5_classes": {
            "identity": 4, "order_2": 0, "order_3": 1,
            "order_5_class_1": -1, "order_5_class_2": -1
        },
        "character_inner_product": str(inner_product),
        "irreducibility": "IRREDUCIBLE over C, therefore irreducible over Q",
        "epistemic_status": "EXACT_CERTIFICATE",
        "scope": "Certifies the degree-five permutation module and its four-dimensional augmentation constituent; no specific 600-cell subcomplex is identified."
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
