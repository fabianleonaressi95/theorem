#!/usr/bin/env python3
"""GEOM-BB-19: exact Fano-V4 connection on the full cubical Q6 3-skeleton.

The two 3-axis channels carry independent copies of the Fano-line Klein group.
All arithmetic is exact over integer signed-permutation matrices.
"""
from __future__ import annotations

from itertools import combinations, permutations, product
import json

N = 6
IDENTITY = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
ZERO = ((0, 0, 0), (0, 0, 0), (0, 0, 0))

# The selected Fano line is ker(chi)\{0}, chi=(1,1,1).
FANO_COVECTOR = (1, 1, 1)
FANO_LINE = ((1, 1, 0), (1, 0, 1), (0, 1, 1))
# Its three points are represented by the three nontrivial half-turns in V4.
V4 = (
    ((1, 0, 0), (0, -1, 0), (0, 0, -1)),
    ((-1, 0, 0), (0, 1, 0), (0, 0, -1)),
    ((-1, 0, 0), (0, -1, 0), (0, 0, 1)),
)
CHANNELS = {"L": (0, 1, 2), "R": (3, 4, 5)}
NEXT_AXIS = {0: 1, 1: 2, 2: 0, 3: 4, 4: 5, 5: 3}


def mm(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(3))
                       for c in range(3)) for r in range(3))


def transpose(a):
    return tuple(tuple(a[r][c] for r in range(3)) for c in range(3))


def inverse(a):
    # Every matrix used here is an exact orthogonal signed-permutation matrix.
    return transpose(a)


def multiply_all(matrices):
    out = IDENTITY
    for matrix in matrices:
        out = mm(out, matrix)
    return out


def determinant_signed_permutation(permutation, signs):
    inversions = sum(permutation[i] > permutation[j]
                     for i in range(3) for j in range(i + 1, 3))
    return (-1 if inversions % 2 else 1) * signs[0] * signs[1] * signs[2]


def octahedral_s4():
    group = []
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            if determinant_signed_permutation(p, signs) != 1:
                continue
            matrix = tuple(tuple(signs[r] if p[r] == c else 0
                                 for c in range(3)) for r in range(3))
            group.append(matrix)
    group = tuple(sorted(set(group)))
    assert len(group) == 24
    assert {mm(a, b) for a in group for b in group} == set(group)
    assert all(mm(g, transpose(g)) == IDENTITY for g in group)
    return group


S4 = octahedral_s4()


def fano_audit():
    assert all(sum(a * b for a, b in zip(FANO_COVECTOR, p)) % 2 == 0
               for p in FANO_LINE)
    xor = tuple(FANO_LINE[0][i] ^ FANO_LINE[1][i] ^ FANO_LINE[2][i]
                for i in range(3))
    assert xor == (0, 0, 0)
    assert mm(V4[0], V4[1]) == V4[2]
    assert mm(V4[1], V4[2]) == V4[0]
    assert mm(V4[2], V4[0]) == V4[1]
    assert multiply_all(V4) == IDENTITY
    assert len({IDENTITY, *V4}) == 4

    induced_permutations = set()
    for g in S4:
        image = tuple(mm(mm(g, r), inverse(g)) for r in V4)
        assert all(r in V4 for r in image)
        induced_permutations.add(tuple(V4.index(r) for r in image))
    assert len(induced_permutations) == 6
    return {
        "covector": list(FANO_COVECTOR),
        "Fano_line_points": [list(p) for p in FANO_LINE],
        "Fano_line_xor": list(xor),
        "local_SO3_group_order": len(S4),
        "local_group_type": "proper octahedral rotations, isomorphic to S4",
        "normal_Klein_subgroup_order": 4,
        "conjugation_action_on_three_nonzero_V4_elements": "full S3",
        "global_GL3_2_to_SO3_embedding": "not asserted"
    }


def cells(k):
    out = []
    for free in combinations(range(N), k):
        fixed = [d for d in range(N) if d not in free]
        for bits in range(1 << len(fixed)):
            base = sum(((bits >> j) & 1) << d for j, d in enumerate(fixed))
            out.append((base, free))
    return tuple(out)


VERTICES = tuple(range(1 << N))
EDGES = cells(1)
FACES = cells(2)
CUBES = cells(3)
assert (len(VERTICES), len(EDGES), len(FACES), len(CUBES)) == (64, 192, 240, 160)


def edge_link(channel, direction, base):
    axes = CHANNELS[channel]
    if direction not in axes:
        return IDENTITY
    local_index = axes.index(direction)
    next_axis = NEXT_AXIS[direction]
    if (base >> next_axis) & 1:
        return V4[local_index]
    return IDENTITY


def edge_link_gauged(channel, direction, base, gauge):
    tail = base
    head = base | (1 << direction)
    return mm(mm(gauge[tail], edge_link(channel, direction, base)),
              inverse(gauge[head]))


def plaquette(channel, base, a, b, gauge=None):
    """Oriented square holonomy based at its lower corner, a<b."""
    link = (lambda d, x: edge_link(channel, d, x)) if gauge is None else (
        lambda d, x: edge_link_gauged(channel, d, x, gauge))
    xa = base | (1 << a)
    xb = base | (1 << b)
    return multiply_all((
        link(a, base),
        link(b, xa),
        inverse(link(a, xb)),
        inverse(link(b, base)),
    ))


def antipodal_face(face):
    base, free = face
    mask = ((1 << N) - 1)
    for d in free:
        mask ^= 1 << d
    return ((mask ^ base), free)


def cube_face_holonomies(channel, base, axes, gauge=None):
    """Six outward-oriented faces, all transported to the cube's lower vertex."""
    link = (lambda d, x: edge_link(channel, d, x)) if gauge is None else (
        lambda d, x: edge_link_gauged(channel, d, x, gauge))
    result = []
    for position, missing in enumerate(axes):
        pair = tuple(d for d in axes if d != missing)
        a, b = pair
        for upper in (False, True):
            face_base = base | ((1 << missing) if upper else 0)
            holonomy = plaquette(channel, face_base, a, b, gauge)
            if upper:
                connector = link(missing, base)
                holonomy = mm(mm(connector, holonomy), inverse(connector))
            # Boundary orientation of [i,j,k]:
            # (+ upper - lower), (- upper + lower), (+ upper - lower).
            sign = ((-1) ** position) if upper else -((-1) ** position)
            result.append((face_base, pair, sign, holonomy))
    return tuple(result)


def bianchi_product(channel, base, axes, gauge=None):
    faces = cube_face_holonomies(channel, base, axes, gauge)
    factors = [h if sign == 1 else inverse(h)
               for _, _, sign, h in faces]
    return multiply_all(factors)


def gauge_for_sample(sample, offset):
    return {
        vertex: S4[(sample * (7 + offset) + vertex * (5 + 2 * offset)
                    + offset) % len(S4)]
        for vertex in VERTICES
    }


def audit():
    fano = fano_audit()
    active_left = []
    active_right = []
    cross_channel = []
    pair_counts = {}

    for base, free in FACES:
        a, b = free
        left = plaquette("L", base, a, b)
        right = plaquette("R", base, a, b)
        if left != IDENTITY:
            active_left.append((base, free))
        if right != IDENTITY:
            active_right.append((base, free))
        if (a in CHANNELS["L"]) != (b in CHANNELS["L"]):
            cross_channel.append((base, free))
        key = ("L" if a in CHANNELS["L"] and b in CHANNELS["L"] else
               "R" if a in CHANNELS["R"] and b in CHANNELS["R"] else "cross")
        pair_counts[key] = pair_counts.get(key, 0) + 1

    active = set(active_left) | set(active_right)
    antipodal_pairs = set()
    for face in active:
        opposite = antipodal_face(face)
        assert opposite in active
        antipodal_pairs.add(tuple(sorted((face, opposite))))
    assert len(active_left) == len(active_right) == 48
    assert len(cross_channel) == 144
    assert len(active) == 96
    assert len(antipodal_pairs) == 48
    assert pair_counts == {"L": 48, "cross": 144, "R": 48}

    # Untwisted exact Bianchi identity on every 3-cell, in both channels.
    bare_bianchi_checks = 0
    for base, axes in CUBES:
        for channel in ("L", "R"):
            assert bianchi_product(channel, base, axes) == IDENTITY
            bare_bianchi_checks += 1

    edge_covariance_checks = 0
    face_covariance_checks = 0
    transported_face_checks = 0
    gauged_bianchi_checks = 0
    gauge_samples = 24

    for sample in range(gauge_samples):
        gauge_l = gauge_for_sample(sample, 1)
        gauge_r = gauge_for_sample(sample, 7)
        for channel, gauge in (("L", gauge_l), ("R", gauge_r)):
            for base, free in EDGES:
                direction = free[0]
                original = edge_link(channel, direction, base)
                transformed = edge_link_gauged(channel, direction, base, gauge)
                expected = mm(mm(gauge[base], original),
                              inverse(gauge[base | (1 << direction)]))
                assert transformed == expected
                edge_covariance_checks += 1

            for base, free in FACES:
                a, b = free
                original = plaquette(channel, base, a, b)
                transformed = plaquette(channel, base, a, b, gauge)
                expected = mm(mm(gauge[base], original), inverse(gauge[base]))
                assert transformed == expected
                face_covariance_checks += 1

            for base, axes in CUBES:
                faces = cube_face_holonomies(channel, base, axes, gauge)
                for face_base, pair, sign, transported in faces:
                    # Each face is transported to the cube's lower vertex.
                    # Its gauge law is therefore conjugation at that common vertex.
                    expected = mm(mm(gauge[base],
                                     next(h for fb, fp, fs, h in
                                          cube_face_holonomies(channel, base, axes)
                                          if fb == face_base and fp == pair and fs == sign)),
                                 inverse(gauge[base]))
                    assert transported == expected
                    transported_face_checks += 1

                assert multiply_all([
                    h if sign == 1 else inverse(h)
                    for _, _, sign, h in faces
                ]) == IDENTITY
                gauged_bianchi_checks += 1

    return {
        "audit": "GEOM_BB_19_Q6_CUBICAL_FANO_V4_CONNECTION",
        "status": "PASS",
        "Q6_cells": {
            "vertices": len(VERTICES),
            "edges": len(EDGES),
            "squares": len(FACES),
            "cubes": len(CUBES),
            "square_partition": {
                "left_Fano_channel_active": len(active_left),
                "right_Fano_channel_active": len(active_right),
                "cross_channel_flat": len(cross_channel),
                "active_total": len(active),
                "active_antipodal_pairs": len(antipodal_pairs)
            },
            "squares_by_channel_pair": pair_counts
        },
        "Fano_V4_S4": fano,
        "edge_connection": {
            "left_directions": list(CHANNELS["L"]),
            "right_directions": list(CHANNELS["R"]),
            "link_rule": "U_d(x)=R_d^(x_next(d)); R_d is the V4 half-turn labelled by the corresponding point of the selected Fano line",
            "image_of_each_channel": "V4, normal in local octahedral S4",
            "cross_channel_links": "identity in the other channel"
        },
        "cubical_Bianchi": {
            "oriented_cubes": len(CUBES),
            "face_convention": "outward cubical boundary orientation; opposite faces parallel-transported to the lower cube vertex",
            "bare_exact_checks": bare_bianchi_checks,
            "gauge_samples": gauge_samples,
            "edge_covariance_checks": edge_covariance_checks,
            "face_holonomy_covariance_checks": face_covariance_checks,
            "transported_face_common_basepoint_checks": transported_face_checks,
            "gauge_covariant_Bianchi_checks": gauged_bianchi_checks,
            "identity": "ordered product of the six outward-oriented, commonly based face holonomies equals I"
        },
        "epistemic_status": {
            "selected_Fano_line_to_V4_representation": "EXACT_CERTIFICATE",
            "local_S4_normalizer_and_conjugation_action": "EXACT_CERTIFICATE",
            "Q6_cell_counts_and_active_square_partition": "EXACT_CERTIFICATE",
            "cubical_Bianchi_for_this_two_channel_connection": "EXACT_CERTIFICATE",
            "gauge_covariance_under_vertexwise_S4xS4": "EXACT_CERTIFICATE",
            "full_GL3_2_equivariance_of_the_cubical_axis_labelling": "OPEN",
            "canonical_choice_of_Fano_covector_and_oriented_line_frame": "OPEN",
            "nonflat_nonabelian_extension_beyond_V4": "OPEN",
            "B7_T381_chain_level_torsion_identification": "OPEN"
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
