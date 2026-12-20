#!/usr/bin/env python3
"""Exact A4 restriction/intertwiner audit between C60 and Q6.

The common group is constructed twice:
* as an order-12 subgroup of GL(3,2), acting diagonally on F2^3 x F2^3;
* as the point stabilizer A4 < A5, acting by left multiplication on the
  60-element rotational group (the regular vertex torsor of C60).

The audit constructs explicit 64 x 60 rational permutation intertwiners.
It does NOT claim A5-equivariance, a C7 embedding in A5, or a geometric
map preserving Q6 Hamming edges.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import deque
from pathlib import Path


I3 = (1, 0, 0, 0, 1, 0, 0, 0, 1)
ZERO_PERM = (0, 1, 2, 3, 4)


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
    a,b,c,d,e,f,g,h,i = m
    return (a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)) % 2


def gl32():
    return [m for m in itertools.product((0, 1), repeat=9)
            if det3_mod2(m) == 1]


def mat_vec(m, v):
    bits = ((v >> 0) & 1, (v >> 1) & 1, (v >> 2) & 1)
    out = 0
    for i in range(3):
        bit = sum(m[3*i+j] * bits[j] for j in range(3)) % 2
        out |= bit << i
    return out


def closure_two_generators(x, y):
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


def find_a4_in_gl32():
    mats = gl32()
    involutions = [m for m in mats if mat_pow(m, 2) == I3 and m != I3]
    order3 = [m for m in mats if mat_pow(m, 3) == I3 and m != I3]
    for x in involutions:
        for y in order3:
            if mat_pow(mat_mul(x, y), 3) != I3:
                continue
            h = closure_two_generators(x, y)
            if len(h) == 12:
                return x, y, h
    raise AssertionError("No (2,3,3) A4 presentation found inside GL(3,2)")


def perm_mul(a, b):
    """Composition a o b (apply b first)."""
    return tuple(a[b[i]] for i in range(5))


def perm_pow(p, n):
    out = ZERO_PERM
    for _ in range(n):
        out = perm_mul(out, p)
    return out


def parity(p):
    inv = sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5))
    return inv % 2


def a5_group():
    return [p for p in itertools.permutations(range(5)) if parity(p) == 0]


def closure_permutations(x, y):
    seen = {ZERO_PERM}
    queue = deque([ZERO_PERM])
    while queue:
        g = queue.popleft()
        for s in (x, y):
            z = perm_mul(g, s)
            if z not in seen:
                seen.add(z)
                queue.append(z)
    return seen


def build_a4_isomorphism(x, y, h_gl):
    # A4 < A5 is the even permutation group fixing point 4.
    x5 = (1, 0, 3, 2, 4)  # (0 1)(2 3)
    y5 = (1, 2, 0, 3, 4)  # (0 1 2)
    assert perm_pow(x5, 2) == ZERO_PERM
    assert perm_pow(y5, 3) == ZERO_PERM
    assert perm_pow(perm_mul(x5, y5), 3) == ZERO_PERM
    h5 = closure_permutations(x5, y5)
    assert len(h5) == 12
    assert all(p[4] == 4 and parity(p) == 0 for p in h5)

    # Transfer the same positive words in x,y to the permutation copy.
    matrix_to_perm = {I3: ZERO_PERM}
    queue = deque([I3])
    while queue:
        g = queue.popleft()
        p = matrix_to_perm[g]
        for gm, gp in ((x, x5), (y, y5)):
            g2 = mat_mul(g, gm)
            p2 = perm_mul(p, gp)
            if g2 in matrix_to_perm:
                assert matrix_to_perm[g2] == p2
            else:
                matrix_to_perm[g2] = p2
                queue.append(g2)
    assert set(matrix_to_perm) == h_gl
    assert set(matrix_to_perm.values()) == h5

    # Check multiplication for every one of the 144 pairs.
    for a in h_gl:
        for b in h_gl:
            lhs = matrix_to_perm[mat_mul(a, b)]
            rhs = perm_mul(matrix_to_perm[a], matrix_to_perm[b])
            assert lhs == rhs
    return matrix_to_perm, h5


def q6_action(m, state):
    left, right = state >> 3, state & 7
    return (mat_vec(m, left) << 3) | mat_vec(m, right)


def q6_orbit(h_gl, seed):
    return {q6_action(h, seed) for h in h_gl}


def left_cosets_a5(h5, a5):
    unseen = set(a5)
    cosets = []
    while unseen:
        rep = min(unseen)
        coset = {perm_mul(h, rep) for h in h5}
        assert len(coset) == 12 and coset <= unseen
        cosets.append((rep, coset))
        unseen -= coset
    assert len(cosets) == 5 and not unseen
    return cosets


def construct_orbit_intertwiner(h_gl, matrix_to_perm, q_seed, coset_rep):
    """Sparse description of a 64x60 0/1 matrix as (row,column) entries."""
    h5 = list(matrix_to_perm.values())
    columns = {perm_mul(matrix_to_perm[h], coset_rep): h for h in h_gl}
    assert len(columns) == 12
    entries = set()
    for g, h in columns.items():
        entries.add((q6_action(h, q_seed), g))
    assert len(entries) == 12
    return entries


def audit():
    x, y, h_gl = find_a4_in_gl32()
    matrix_to_perm, h5 = build_a4_isomorphism(x, y, h_gl)
    a5 = a5_group()
    assert len(a5) == 60

    # Find a free A4 orbit in Q6: its stabilizer is trivial.
    free_seed = None
    free_orbit = None
    for q in range(64):
        orb = q6_orbit(h_gl, q)
        if len(orb) == 12:
            free_seed, free_orbit = q, orb
            break
    assert free_seed is not None, "No regular A4 orbit found on Q6 states"

    cosets = left_cosets_a5(h5, a5)
    intertwiner_data = []
    for index, (rep, coset) in enumerate(cosets):
        entries = construct_orbit_intertwiner(
            h_gl, matrix_to_perm, free_seed, rep
        )
        assert len(entries) == 12
        assert {g for _, g in entries} == coset
        assert {q for q, _ in entries} == free_orbit
        # Exact equivariance: M(h.q, h.g) = M(q,g), for all h and all entries.
        for h in h_gl:
            hp = matrix_to_perm[h]
            for q, g in entries:
                assert (q6_action(h, q), perm_mul(hp, g)) in entries
        intertwiner_data.append({
            "coset_index": index,
            "coset_representative": list(rep),
            "support_size": len(entries),
            "rank_over_Q": 12,
            "equivariance_checks": 12 * 12,
        })

    # The five maps have disjoint column supports and are linearly independent
    # as elements of Hom_A4(Q[C60], Q[Q6]); each has rank 12.
    for i in range(5):
        for j in range(i + 1, 5):
            ci = {g for _, g in construct_orbit_intertwiner(
                h_gl, matrix_to_perm, free_seed, cosets[i][0])}
            cj = {g for _, g in construct_orbit_intertwiner(
                h_gl, matrix_to_perm, free_seed, cosets[j][0])}
            assert ci.isdisjoint(cj)

    return {
        "status": "PASS_T276G_A4_INTERTWINER",
        "groups": {
            "GL32_order": len(gl32()),
            "A4_order": len(h_gl),
            "A5_order": len(a5),
            "A4_embedding_in_A5": "even permutations fixing point 4",
            "A4_isomorphism": "explicit generator-word map; all 144 products checked",
        },
        "Q6": {
            "states": 64,
            "action": "same A4 subgroup of GL(3,2) on both F2^3 factors",
            "free_A4_orbit_seed": free_seed,
            "free_A4_orbit_size": len(free_orbit),
            "Hamming_graph_automorphism_claim": False,
        },
        "C60": {
            "vertices_model": "regular A5 torsor, 60 group elements",
            "A4_orbits": 5,
            "orbit_sizes": [12, 12, 12, 12, 12],
        },
        "intertwiners": {
            "matrix_shape": [64, 60],
            "coefficient_field": "Q",
            "number_constructed": 5,
            "each_support_size": 12,
            "each_rank": 12,
            "independence": "disjoint source-coset supports",
            "equivariance": "M(rho_Q(h)q, rho_C(h)g) = M(q,g), all h in A4",
            "status": "EXACT_CERTIFICATE for the restricted A4 actions",
        },
        "scope": {
            "A5_equivariance": "NOT CLAIMED",
            "Singer_C7_inside_A5": "IMPOSSIBLE (7 does not divide 60)",
            "geometric_C60_to_Q6_map": "OPEN",
            "Q6_Hamming_adjacency_preservation": "NOT CLAIMED",
            "interpretation": (
                "A genuine nonzero rational representation intertwiner exists "
                "after restriction to the explicitly identified common A4; "
                "it is an algebraic module map, not a canonical geometric map."
            ),
        },
        "intertwiner_summary": intertwiner_data,
        "epistemic": {
            "A4_subgroups_and_isomorphism": "EXACT_CERTIFICATE",
            "Q6_regular_A4_orbit": "EXACT_CERTIFICATE",
            "C60_regular_A5_torsor_model": "EXACT_GROUP_MODEL",
            "five_intertwiners": "EXACT_CERTIFICATE",
            "geometric_or_kinematic_correspondence": "OPEN",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] != "PASS_T276G_A4_INTERTWINER":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
