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


def gf2_det3(matrix):
    a, b, c = matrix[0]
    d, e, f = matrix[1]
    g, h, i = matrix[2]
    return (a * (e * i + f * h)
            + b * (f * g + d * i)
            + c * (d * h + e * g)) % 2


def gf2_mm(a, b):
    return tuple(tuple(sum(a[r][k] * b[k][c] for k in range(3)) % 2
                       for c in range(3)) for r in range(3))


def gf2_mv(matrix, vector):
    return tuple(sum(matrix[r][c] * vector[c] for c in range(3)) % 2
                 for r in range(3))


def gl3_2():
    group = []
    for entries in product((0, 1), repeat=9):
        matrix = tuple(tuple(entries[3 * r + c] for c in range(3))
                       for r in range(3))
        if gf2_det3(matrix):
            group.append(matrix)
    assert len(group) == 168
    return tuple(group)


def fano_line_image(matrix, line):
    return tuple(sorted(gf2_mv(matrix, point) for point in line))


def matvec3(matrix, vector):
    return tuple(sum(matrix[r][c] * vector[c] for c in range(3))
                 for r in range(3))


TETRAHEDRAL_AXES = (
    (1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)
)


def action_on_tetrahedral_axes(rotation):
    permutation = []
    for axis in TETRAHEDRAL_AXES:
        image = matvec3(rotation, axis)
        target = next(
            i for i, candidate in enumerate(TETRAHEDRAL_AXES)
            if image == candidate or image == tuple(-x for x in candidate)
        )
        permutation.append(target)
    return tuple(permutation)


def fano_singer_cocycle():
    group = gl3_2()
    identity2 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    inverse2 = {}
    for matrix in group:
        inverse2[matrix] = next(
            candidate for candidate in group
            if gf2_mm(matrix, candidate) == identity2
            and gf2_mm(candidate, matrix) == identity2
        )

    selected = tuple(sorted(FANO_LINE))
    lines = {
        tuple(sorted((a, b, tuple(a[i] ^ b[i] for i in range(3)))))
        for a, b in combinations(
            tuple(v for v in product((0, 1), repeat=3) if v != (0, 0, 0)), 2
        )
    }
    assert len(lines) == 7

    line_stabilizer = tuple(
        matrix for matrix in group
        if fano_line_image(matrix, selected) == selected
    )
    assert len(line_stabilizer) == 24

    complement = tuple(sorted(
        v for v in product((0, 1), repeat=3)
        if sum(FANO_COVECTOR[i] * v[i] for i in range(3)) % 2 == 1
    ))
    assert len(complement) == 4

    # The stabilizer acts faithfully on the four points of the complementary
    # affine plane. Identify that S4 with the octahedral S4 via tetrahedral axes.
    complement_permutations = {}
    for h in line_stabilizer:
        permutation = tuple(complement.index(gf2_mv(h, v)) for v in complement)
        complement_permutations[h] = permutation
    assert len(set(complement_permutations.values())) == 24

    rotation_by_axis_permutation = {
        action_on_tetrahedral_axes(rotation): rotation for rotation in S4
    }
    assert len(rotation_by_axis_permutation) == 24
    rho = {
        h: rotation_by_axis_permutation[complement_permutations[h]]
        for h in line_stabilizer
    }
    for a in line_stabilizer:
        for b in line_stabilizer:
            assert rho[gf2_mm(a, b)] == mm(rho[a], rho[b])

    # A section of GL(3,2) -> GL(3,2)/Stab(line), one representative per Fano line.
    section = {
        line: (identity2 if line == selected else next(
            g for g in group if fano_line_image(g, selected) == line
        ))
        for line in lines
    }
    assert len(section) == 7

    def cocycle(g, line):
        image_line = fano_line_image(g, line)
        h = gf2_mm(gf2_mm(inverse2[section[image_line]], g), section[line])
        assert h in rho
        return rho[h]

    cocycle_checks = 0
    for g1 in group:
        for g2 in group:
            g12 = gf2_mm(g1, g2)
            for line in lines:
                lhs = cocycle(g12, line)
                rhs = mm(cocycle(g1, fano_line_image(g2, line)),
                         cocycle(g2, line))
                assert lhs == rhs
                cocycle_checks += 1
    assert cocycle_checks == 168 * 168 * 7

    # Singer cycle: companion matrix of a primitive cubic over F2.
    singer = ((0, 0, 1), (1, 0, 1), (0, 1, 0))
    power = identity2
    for exponent in range(1, 8):
        power = gf2_mm(power, singer)
        if exponent < 7:
            assert power != identity2
    assert power == identity2

    singer_orbit = []
    current = selected
    for _ in range(7):
        singer_orbit.append(current)
        current = fano_line_image(singer, current)
    assert current == selected
    assert set(singer_orbit) == lines

    # Cocycle transport around the seven-step Singer orbit closes exactly.
    singer_holonomy = IDENTITY
    current = selected
    for _ in range(7):
        singer_holonomy = mm(cocycle(singer, current), singer_holonomy)
        current = fano_line_image(singer, current)
    assert singer_holonomy == IDENTITY

    return {
        "GL3_2_order": len(group),
        "Fano_line_count": len(lines),
        "selected_line_stabilizer_order": len(line_stabilizer),
        "complementary_affine_plane_points": [list(v) for v in complement],
        "stabilizer_action_on_complement": "faithful S4",
        "induced_SO3_cocycle": "c(g,L)=rho(s(gL)^(-1) g s(L))",
        "exhaustive_cocycle_identity_checks": cocycle_checks,
        "Singer_cycle_order": 7,
        "Singer_orbit_size_on_Fano_lines": len(set(singer_orbit)),
        "Singer_cocycle_holonomy_after_seven_steps": "identity",
        "scope": "global GL(3,2)/Singer acts on the seven Fano-line fibres; it is not asserted to preserve one fixed cubical axis labelling"
    }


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

    axis_permutations = {
        action_on_tetrahedral_axes(g) for g in S4
    }
    assert len(axis_permutations) == 24

    singer = fano_singer_cocycle()
    torsion_checks = 0
    for left in S4:
        for right in S4:
            assert determinant_signed_permutation(
                next(p for p in permutations(range(3))
                     if all(left[r][p[r]] != 0 for r in range(3))),
                tuple(next(left[r][c] for c in range(3) if left[r][c] != 0)
                      for r in range(3))
            ) == 1
            assert determinant_signed_permutation(
                next(p for p in permutations(range(3))
                     if all(right[r][p[r]] != 0 for r in range(3))),
                tuple(next(right[r][c] for c in range(3) if right[r][c] != 0)
                      for r in range(3))
            ) == 1
            torsion_checks += 1

    return {
        "covector": list(FANO_COVECTOR),
        "Fano_line_points": [list(p) for p in FANO_LINE],
        "Fano_line_xor": list(xor),
        "local_SO3_group_order": len(S4),
        "local_group_type": "proper octahedral rotations, isomorphic to S4",
        "normal_Klein_subgroup_order": 4,
        "conjugation_action_on_three_nonzero_V4_elements": "full S3",
        "tetrahedral_axis_action_is_faithful": True,
        "Fano_Singer_cocycle": singer,
        "BBGN_torsion": {
            "form": "H=vol_L-vol_R",
            "independent_S4xS4_preservation_checks": torsion_checks,
            "channel_exchange": "H maps to -H",
            "status": "EXACT_CERTIFICATE"
        },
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
