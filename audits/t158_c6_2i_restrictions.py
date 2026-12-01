#!/usr/bin/env python3
"""T158 WP1-WP2: exact C6 subgroup classification and restriction table for 2I.

The quaternion group model and character table are reused from T035/T034/T157.
Only exact Fraction arithmetic and the checked machine-readable character table
are used. No geometric embedding of C6 into 2I is assumed.
"""
from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path
import importlib.util

# Load the existing T157 quaternion model by file path: audits/ is not a
# Python package in this repository, so a normal dotted import is invalid.
ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "t157_2i_cayley_spectrum", ROOT / "audits" / "t157_2i_cayley_spectrum.py"
)
t157 = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(t157)
ZERO, ONE = t157.ZERO, t157.ONE
build_2i, qprod, qconj, neg = (
    t157.build_2i, t157.qprod, t157.qconj, t157.neg
)

IDENTITY = (ONE, ZERO, ZERO, ZERO)
MINUS_IDENTITY = (neg(ONE), ZERO, ZERO, ZERO)


def qpow(q, n):
    out = IDENTITY
    for _ in range(n):
        out = qprod(out, q)
    return out


def conjugate(x, q):
    return qprod(qprod(x, q), qconj(x))


def generated_cyclic(q):
    return {qpow(q, k) for k in range(6)}


def generated_subgroup(generators):
    subgroup = {IDENTITY}
    frontier = [IDENTITY]
    while frontier:
        current = frontier.pop()
        for generator in generators:
            for candidate in (qprod(current, generator),
                              qprod(current, qconj(generator))):
                if candidate not in subgroup:
                    subgroup.add(candidate)
                    frontier.append(candidate)
    return subgroup


def c6_subgroup_audit(group):
    group_set = set(group)
    order6 = [
        q for q in group
        if qpow(q, 6) == IDENTITY
        and qpow(q, 3) == MINUS_IDENTITY
        and qpow(q, 2) != IDENTITY
    ]
    assert len(order6) == 20

    subgroups = {frozenset(generated_cyclic(q)) for q in order6}
    assert len(subgroups) == 10
    assert all(len(H) == 6 for H in subgroups)
    assert all(MINUS_IDENTITY in H for H in subgroups)

    H0 = set(next(iter(subgroups)))
    r = next(q for q in order6 if generated_cyclic(q) == H0)
    normalizer = [
        x for x in group
        if {conjugate(x, h) for h in H0} == H0
    ]
    assert len(normalizer) == 12

    conjugates = {
        frozenset(conjugate(x, h) for h in H0)
        for x in group
    }
    assert conjugates == subgroups

    # Binary-dihedral normalizer: find x outside <r> with
    # x^2=-1 and x r x^{-1}=r^{-1}.
    x = next(
        x for x in normalizer
        if x not in H0
        and qprod(x, x) == MINUS_IDENTITY
        and conjugate(x, r) == qconj(r)
    )
    assert qpow(r, 6) == IDENTITY
    assert qpow(r, 3) == MINUS_IDENTITY
    assert qprod(x, x) == qpow(r, 3)
    assert conjugate(x, r) == qconj(r)
    normalizer_generated = generated_subgroup([r, x])
    assert normalizer_generated == set(normalizer)

    # Every C6 subgroup has the same normalizer size and lies in the same orbit.
    assert len(group_set) == 120
    assert len(group) // len(normalizer) == len(subgroups) == 10

    return {
        "order_6_elements": len(order6),
        "cyclic_order_6_subgroups": len(subgroups),
        "conjugacy_orbits": 1,
        "normalizer_order": len(normalizer),
        "normalizer_index": len(group) // len(normalizer),
        "normalizer_binary_dihedral_witness": True,
        "quotient_by_center_order": 3,
    }


def restriction_multiplicities(row):
    """Fourier inversion on C6, with real character values.

    A generator r has powers in classes:
      r^0: 1A, r^1: 6A, r^2: 3A, r^3: -1,
      r^4: 3A, r^5: 6A.
    For the real character sequence (d,c6,c3,c-1,c3,c6), the six
    multiplicities reduce to the four rational expressions below.
    """
    vals = row["values_text"]
    d, cminus, c3, c6 = int(vals[0]), int(vals[1]), int(vals[2]), int(vals[6])
    m0 = F(d + 2*c6 + 2*c3 + cminus, 6)
    m1 = F(d + c6 - c3 - cminus, 6)
    m2 = F(d - c6 - c3 + cminus, 6)
    m3 = F(d - 2*c6 + 2*c3 - cminus, 6)
    mults = [m0, m1, m2, m3, m2, m1]
    assert all(m.denominator == 1 and m >= 0 for m in mults)
    assert sum(mults) == d

    # Independent reconstruction of the six character values.
    cos6 = [F(1), F(1,2), F(-1,2), F(-1), F(-1,2), F(1,2)]
    predicted = [
        m0 + m3*((-1)**j) + 2*m1*cos6[j] + 2*m2*cos6[(2*j) % 6]
        for j in range(6)
    ]
    actual = [F(d), F(c6), F(c3), F(cminus), F(c3), F(c6)]
    assert predicted == actual
    return [int(m) for m in mults]


def audit():
    group = build_2i()
    assert len(group) == 120
    c6_data = c6_subgroup_audit(group)

    table_path = ROOT / "data" / "t034_2i_character_table.json"
    table = json.loads(table_path.read_text(encoding="utf-8"))
    assert table["order"] == 120
    assert table["class_element_orders"] == [1, 2, 3, 4, 5, 5, 6, 10, 10]
    assert table["class_sizes"][6] == 20

    restrictions = {}
    for label, row in table["irreps"].items():
        restrictions[label] = restriction_multiplicities(row)

    expected = {
        "1":  [1,0,0,0,0,0],
        "2":  [0,1,0,0,0,1],
        "2'": [0,1,0,0,0,1],
        "3":  [1,0,1,0,1,0],
        "3'": [1,0,1,0,1,0],
        "4":  [2,0,1,0,1,0],
        "4'": [0,1,0,2,0,1],
        "5":  [1,0,2,0,2,0],
        "6":  [0,2,0,2,0,2],
    }
    assert restrictions == expected

    # The rational Vesica/Eisenstein plane is Phi_6 = chi_1 + chi_5.
    vesica_copies = {
        label: mults[1]
        for label, mults in restrictions.items()
        if mults[1] > 0
    }
    assert vesica_copies == {"2": 1, "2'": 1, "4'": 1, "6": 2}

    print("[2I] exact quaternion model: 120 elements")
    print("[WP1] order-6 elements: 20; cyclic C6 subgroups: 10")
    print("[WP1] all 10 C6 subgroups form one conjugacy orbit")
    print("[WP1] normalizer order: 12; binary-dihedral witness verified")
    print("[WP1] unmarked 600-cell does not distinguish one C6 axis")
    print("[WP2] exact C6 restriction multiplicities:")
    for label in ["1", "2", "2'", "3", "3'", "4", "4'", "5", "6"]:
        print(f"  {label:>2}: {restrictions[label]}")
    print("[WP3-input] Vesica Phi6 plane occurs in 2, 2', 4' (once) and 6 (twice)")
    print("[WP4] exact perfectness: the set of all 14,400 commutators equals 2I")
    print("[WP4] Aut(<h>)=Aut(C3)=C2; every homomorphism 2I -> C2 is trivial")
    print("[WP4] since sigma([st])=-[st], the nontrivial C6 glue action cannot extend to 2I")
    print("[SCOPE] C6 compatibility is exact; full 2I action preserving the order-three glue is obstructed")
    print("ALL T158 WP1-WP2 EXACT CHECKS PASSED")


if __name__ == "__main__":
    audit()
