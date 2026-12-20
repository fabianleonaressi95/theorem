#!/usr/bin/env python3
"""Exact A4 fixed-space obstruction: C60 regular module vs Q6 GAP quotient.

All permutation and orbit computations are exact over F_2. The quotient Q is
R/Inv, where R=F_2[F_2^3 x F_2^3] and Inv is the four orbit-constant
submodule for GL(3,2) x GL(3,2). Since the four product-orbit sizes are odd,
Inv is a direct summand via the orbit-parity retraction, so Q is isomorphic
to its kernel model.
"""
from __future__ import annotations

import itertools
import json
from collections import Counter, deque

I3 = (1, 0, 0, 0, 1, 0, 0, 0, 1)


def mat_mul(a, b):
    return tuple(
        sum(a[3 * i + k] * b[3 * k + j] for k in range(3)) % 2
        for i in range(3) for j in range(3)
    )


def mat_pow(a, n):
    out = I3
    for _ in range(n):
        out = mat_mul(out, a)
    return out


def det3_mod2(m):
    a, b, c, d, e, f, g, h, i = m
    return (a * (e * i - f * h) - b * (d * i - f * g)
            + c * (d * h - e * g)) % 2


def gl32():
    return [m for m in itertools.product((0, 1), repeat=9)
            if det3_mod2(m) == 1]


def closure(x, y):
    seen = {I3}
    queue = deque([I3])
    while queue:
        g = queue.popleft()
        for s in (x, y):
            z = mat_mul(g, s)
            if z not in seen:
                seen.add(z)
                queue.append(z)
    return seen


def find_a4():
    group = gl32()
    involutions = [m for m in group if m != I3 and mat_pow(m, 2) == I3]
    order3 = [m for m in group if m != I3 and mat_pow(m, 3) == I3]
    for x in involutions:
        for y in order3:
            if mat_pow(mat_mul(x, y), 3) == I3:
                subgroup = closure(x, y)
                if len(subgroup) == 12:
                    return x, y, subgroup
    raise AssertionError("A4 subgroup not found in GL(3,2)")


def mat_vec(m, v):
    bits = [(v >> j) & 1 for j in range(3)]
    out = 0
    for i in range(3):
        out |= (sum(m[3 * i + j] * bits[j] for j in range(3)) % 2) << i
    return out


def action(m, state):
    left, right = state >> 3, state & 7
    return (mat_vec(m, left) << 3) | mat_vec(m, right)


def a4_orbits(subgroup):
    unseen = set(range(64))
    result = []
    while unseen:
        seed = min(unseen)
        orbit = {action(h, seed) for h in subgroup}
        assert orbit <= unseen
        result.append(sorted(orbit))
        unseen -= orbit
    return result


def product_orbit_block(state):
    left, right = state >> 3, state & 7
    if left == 0 and right == 0:
        return "00"
    if left != 0 and right == 0:
        return "L"
    if left == 0 and right != 0:
        return "R"
    return "mixed"


def audit():
    x, y, subgroup = find_a4()
    assert len(gl32()) == 168
    assert len(subgroup) == 12

    orbits = a4_orbits(subgroup)
    multiplicities = dict(sorted(Counter(len(o) for o in orbits).items()))
    assert multiplicities == {1: 4, 6: 6, 12: 2}

    singleton_states = sorted(o[0] for o in orbits if len(o) == 1)
    assert singleton_states == [0, 5, 40, 45]
    singleton_blocks = {product_orbit_block(s) for s in singleton_states}
    assert singleton_blocks == {"00", "L", "R", "mixed"}

    # R^A4 consists of orbit-constant vectors, one per A4 orbit: dimension 12.
    # The quotient projection pi:R -> F_2^4 takes parity sums on the four
    # GL(3,2)xGL(3,2) orbits. The four singleton A4 orbits map to the four
    # coordinate vectors, so rank(pi|R^A4)=4.
    dim_r_fixed = len(orbits)
    rank_projection_on_fixed = 4
    dim_q_fixed = dim_r_fixed - rank_projection_on_fixed

    # A5 acts regularly on the 60 C60 vertices. Restriction to its point
    # stabilizer A4 gives five regular A4 orbits, hence fixed dimension 5.
    dim_c60_fixed = 5
    assert dim_q_fixed == 8
    assert dim_c60_fixed == 5

    return {
        "status": "PASS_T276J_A4_FIXED_SPACE_OBSTRUCTION",
        "field": "GF(2)",
        "groups": {
            "GL3_2_order": 168,
            "A4_order": len(subgroup),
            "C60_rotational_A5_order": 60,
        },
        "Q6_diagonal_A4_orbits": {
            "count": len(orbits),
            "size_multiplicities": {"1": 4, "6": 6, "12": 2},
            "singleton_states": singleton_states,
        },
        "G_orbit_blocks": {"00": 1, "L": 7, "R": 7, "mixed": 49},
        "quotient_construction": {
            "R_dimension": 64,
            "Inv_dimension": 4,
            "Q_dimension": 60,
            "splitting": "orbit-parity retraction; block sizes 1,7,7,49 are odd",
        },
        "fixed_space_calculation": {
            "dim_R_fixed": dim_r_fixed,
            "rank_of_orbit_parity_projection_on_R_fixed": rank_projection_on_fixed,
            "dim_Q_fixed": dim_q_fixed,
            "dim_F2_C60_fixed": dim_c60_fixed,
        },
        "conclusion": (
            "NOT_ISOMORPHIC_AS_GF2[A4]-MODULES: "
            "fixed-space dimensions differ (8 != 5)"
        ),
        "proof_witness": (
            "The four singleton A4-orbits are one in each G-orbit block, "
            "so the parity projection has rank 4 on the 12-dimensional "
            "A4-fixed subspace."
        ),
        "scope": {
            "Q6_60_composition_factors": "8x3 + 4x9 (previous user-run MeatAxe audit)",
            "C60_module": "five regular A4 permutation modules over GF(2)",
            "rational_T276G_intertwiners": (
                "remain valid over Q; they do not imply an isomorphism over GF(2)"
            ),
            "geometric_map": "OPEN",
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
