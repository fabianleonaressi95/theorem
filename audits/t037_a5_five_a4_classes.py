"""Exact lift of the five A4 point stabilizers from 2I to the 600-cell.

All arithmetic is delegated to the exact Q(phi) quaternion model in T035.
The distinguished binary tetrahedral subgroup is the 24 Hurwitz units.
"""
from __future__ import annotations

import importlib.util
import itertools
from pathlib import Path


def load_t035():
    path = Path(__file__).with_name("t035_exact_binary_icosahedral_model.py")
    spec = importlib.util.spec_from_file_location("t035_exact", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("Cannot load T035 exact quaternion model")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def audit() -> dict:
    q = load_t035()
    elements = q.binary_icosahedral_elements()
    index = {x: i for i, x in enumerate(elements)}
    zero, one, half = q.ZERO, q.ONE, q.HALF
    neg = q.quadratic_neg

    # Q8 together with the sixteen half-coordinate Hurwitz units.
    h0 = set()
    for axis in range(4):
        for sign in (-1, 1):
            coords = [zero] * 4
            coords[axis] = one if sign > 0 else neg(one)
            h0.add(tuple(coords))
    for signs in itertools.product((-1, 1), repeat=4):
        h0.add(tuple(half if s > 0 else neg(half) for s in signs))

    if len(h0) != 24 or not h0.issubset(index):
        raise AssertionError("The proposed binary tetrahedral set is not 24 elements of 2I")

    # Verify H0 is a subgroup using the exact Hamilton product.
    for a in h0:
        for b in h0:
            if q.quaternion_mul(a, b) not in h0:
                raise AssertionError("Hurwitz 24-set is not closed")

    # Its conjugates under 2I are the five binary tetrahedral subgroups.
    conjugates = set()
    for g in elements:
        g_inv = q.quaternion_conjugate(g)
        h_g = frozenset(
            q.quaternion_mul(q.quaternion_mul(g, h), g_inv) for h in h0
        )
        if len(h_g) != 24 or not h_g.issubset(index):
            raise AssertionError("Conjugation did not preserve the 24-element subgroup")
        conjugates.add(h_g)

    classes = sorted(conjugates, key=lambda s: tuple(sorted(index[x] for x in s)))
    if len(classes) != 5:
        raise AssertionError(f"Expected five conjugate 2T subgroups, found {len(classes)}")
    class_index = {s: i for i, s in enumerate(classes)}

    # Conjugation induces a permutation representation on the five classes.
    permutations = set()
    kernel = []
    for g in elements:
        g_inv = q.quaternion_conjugate(g)
        perm = []
        for h in classes:
            image = frozenset(
                q.quaternion_mul(q.quaternion_mul(g, x), g_inv) for x in h
            )
            if image not in class_index:
                raise AssertionError("Conjugation action left the five-subgroup family")
            perm.append(class_index[image])
        p = tuple(perm)
        permutations.add(p)
        if p == tuple(range(5)):
            kernel.append(g)

    if len(permutations) != 60 or len(kernel) != 2:
        raise AssertionError(
            f"Expected image 60 and kernel 2; got {len(permutations)} and {len(kernel)}"
        )

    # Every induced permutation is even: the image is a subgroup of A5 of order 60.
    def parity(p):
        inversions = sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5))
        return inversions % 2

    if any(parity(p) for p in permutations):
        raise AssertionError("The induced image is not contained in A5")

    return {
        "passed": True,
        "source_group": "2I",
        "source_order": len(elements),
        "source_geometry": "600-cell vertices as unit quaternions over Q(sqrt(5))",
        "distinguished_subgroup": "binary tetrahedral group 2T (Hurwitz units)",
        "binary_tetrahedral_order": len(h0),
        "number_of_conjugate_2T_subgroups": len(classes),
        "induced_action_degree": 5,
        "induced_permutation_group_order": len(permutations),
        "kernel_order": len(kernel),
        "kernel_identification": "{+1,-1}",
        "quotient": "2I/{+1,-1} ≅ A5",
        "action": "A5 acts faithfully by conjugation on five A4 point stabilizers",
        "exact_checks": {
            "hurwitz_subgroup_closure": 24 * 24,
            "conjugates_enumerated": len(elements),
            "conjugation_permutations": len(elements),
            "all_induced_permutations_even": True,
        },
        "induced_permutations": [list(p) for p in sorted(permutations)],
        "epistemic_status": "EXACT_CERTIFICATE",
        "scope": (
            "Certifies the five conjugate binary tetrahedral subgroups and the "
            "degree-five quotient action. It does not identify these five subgroups "
            "with five vertices of the 600-cell; they are five subgroup objects."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
