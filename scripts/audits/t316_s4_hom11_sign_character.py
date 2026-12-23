#!/usr/bin/env python3
"""Identify the T316 Hom(1,1) extension component with the S4 sign class.

The face/Q6 cross-Hom spaces and the boundary-squared identities are already
audited elsewhere. This script does not recompute either. It takes the
existing cube-face extension cocycle, projects to its trivial-to-trivial
block, and checks pointwise that it is the parity character of S4 acting
on the four unoriented body-diagonal lines.

Over F2 with trivial coefficients, B^1(S4,F2)=0 and
H^1(S4,F2)=Hom(S4,F2)=F2. Thus this pointwise identity identifies the
unique nonzero class, not merely its dimension.
"""
from itertools import permutations

import t316_s4_face_extension_class as face_ext
import t316_s4_sixdimensional_subquotients as audit


def parity(p):
    inversions = sum(
        p[i] > p[j]
        for i in range(len(p))
        for j in range(i + 1, len(p))
    )
    return inversions % 2


def main():
    group = tuple(permutations(range(4)))
    t_module = face_ext.make_t_module(group)
    face_module = face_ext.make_face_module(group)
    _, submodules, _, cocycles = face_ext.build_face_extension(
        group, t_module, face_module
    )
    assert len(submodules) == 1

    # For the trivial coefficient block, the S4 action is trivial.
    # Therefore every 1-coboundary is identically zero.
    component = face_ext.cohomology_component(
        group, t_module, cocycles, "11", (1, 1)
    )
    assert component == (1, 0, 1, False)

    values = {}
    for g, cocycle in zip(group, cocycles):
        observed = cocycle[0][0]
        expected = parity(g)
        assert observed == expected, (
            f"Hom(1,1) cocycle differs from sign at permutation {g}: "
            f"{observed} != {expected}"
        )
        values[observed] = values.get(observed, 0) + 1

    assert values == {0: 12, 1: 12}

    print("T316 Hom(1,1) sign-character identification: PASS")
    print("S4 order:", len(group))
    print("dim Z1 / rank B1 / dim H1:", component[:3])
    print("face scalar cocycle equals permutation parity pointwise: yes")
    print("even / odd elements:", values[0], "/", values[1])
    print("Q6 transported T/T scalar class: zero (from the exact")
    print("bridge-transport audit; no second Hom or boundary-squared audit)")
    print("Interpretation: the sole Ext mismatch is the tetrahedral")
    print("orientation character of the S4 action on four body-diagonal lines.")


if __name__ == "__main__":
    main()
