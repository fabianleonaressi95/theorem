#!/usr/bin/env python3
"""Jitterbug octahedral: full octahedral-group action on T156 edge bits and face trigrams.

This is an executable audit, not a kinematic/chirality theorem. It derives the
six octahedron vertices from the six retained square caps of T156, identifies
the twelve split squares with octahedron edges, and acts by all 48 signed
coordinate permutations (O_h). It reports orbit/stabilizer data and whether
proper/improper symmetries carry one T156 coloring to the other.
"""
from itertools import permutations, product
from math import sqrt

try:
    from scripts.audit_t154_in2infinity_geometry import (
        vertices_rhombic_cuboctahedron, hull_faces, norm, sub,
    )
    from scripts.audit_t156_jitterbug_incidence import (
        face_edges, cyclic_square,
    )
except ModuleNotFoundError:
    from audit_t154_in2infinity_geometry import (
        vertices_rhombic_cuboctahedron, hull_faces, norm, sub,
    )
    from audit_t156_jitterbug_incidence import face_edges, cyclic_square


A = "010101010101"
B = "101010101010"


def parity(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))


def signed_permutations():
    """Yield (axis permutation, signs, determinant) for all 48 O_h maps."""
    for p in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            yield p, signs, parity(p) * signs[0] * signs[1] * signs[2]


def transform_oct_vertex(v, p, signs):
    out = [0, 0, 0]
    for new_axis in range(3):
        out[new_axis] = signs[new_axis] * v[p[new_axis]]
    return tuple(out)


def edge_key(a, b):
    return tuple(sorted((a, b)))


def build_octahedral_edge_model():
    raw = vertices_rhombic_cuboctahedron()
    shortest = min(norm(sub(a, b)) for i, a in enumerate(raw) for b in raw[i + 1:])
    vertices = [tuple(x / shortest for x in v) for v in raw]
    faces = list(hull_faces(vertices).keys())
    triangles = [f for f in faces if len(f) == 3]
    squares = [f for f in faces if len(f) == 4]
    tri_edges = set().union(*(face_edges(f, vertices) for f in triangles))
    lateral = [f for f in squares if face_edges(f, vertices) & tri_edges]
    caps = [f for f in squares if not (face_edges(f, vertices) & tri_edges)]
    assert (len(triangles), len(lateral), len(caps)) == (8, 12, 6)

    # Label each cap by the signed coordinate axis of its centre.
    cap_label = {}
    label_to_cap = {}
    for cap in caps:
        centre = tuple(sum(vertices[i][k] for i in cap) / 4.0 for k in range(3))
        axis = max(range(3), key=lambda k: abs(centre[k]))
        assert abs(centre[axis]) > 1e-8
        assert all(abs(centre[k]) < 1e-7 for k in range(3) if k != axis)
        label = tuple(1 if k == axis and centre[k] > 0 else
                      -1 if k == axis else 0 for k in range(3))
        cap_label[cap] = label
        label_to_cap[label] = cap
    assert len(label_to_cap) == 6

    # Each lateral square shares one edge with each of its two cap squares.
    lateral_to_edge = {}
    for face in lateral:
        adjacent = []
        f_edges = face_edges(face, vertices)
        for cap in caps:
            shared = f_edges & face_edges(cap, vertices)
            if shared:
                assert len(shared) == 1
                adjacent.append(cap_label[cap])
        assert len(adjacent) == 2
        a, b = adjacent
        assert sum(x != 0 for x in a) == sum(x != 0 for x in b) == 1
        assert sum(a[k] != 0 and b[k] != 0 for k in range(3)) == 0
        lateral_to_edge[face] = edge_key(a, b)

    assert len(set(lateral_to_edge.values())) == 12
    all_edges = sorted(lateral_to_edge.values())
    assert all(len({k for v in e for k, x in enumerate(v) if x}) == 2 for e in all_edges)
    return vertices, lateral, caps, lateral_to_edge, all_edges


def coloring_from_pattern(lateral, lateral_to_edge, pattern):
    assert len(pattern) == len(lateral) == 12
    return {lateral_to_edge[f]: int(bit) for f, bit in zip(lateral, pattern)}


def act_coloring(coloring, p, signs):
    transformed = {}
    for (a, b), bit in coloring.items():
        aa = transform_oct_vertex(a, p, signs)
        bb = transform_oct_vertex(b, p, signs)
        transformed[edge_key(aa, bb)] = bit
    return transformed


def canonical_coloring(coloring, all_edges):
    return tuple(coloring[e] for e in all_edges)


def face_trigrams(coloring):
    """Return all eight face words, positions ordered XY, XZ, YZ."""
    rows = []
    for sx, sy, sz in product((-1, 1), repeat=3):
        vx = (sx, 0, 0)
        vy = (0, sy, 0)
        vz = (0, 0, sz)
        word = (
            coloring[edge_key(vx, vy)],
            coloring[edge_key(vx, vz)],
            coloring[edge_key(vy, vz)],
        )
        rows.append(((sx, sy, sz), "".join(map(str, word))))
    return rows


def run_audit():
    _, lateral, _, lateral_to_edge, all_edges = build_octahedral_edge_model()
    ca = coloring_from_pattern(lateral, lateral_to_edge, A)
    cb = coloring_from_pattern(lateral, lateral_to_edge, B)
    assert all(cb[e] == 1 - ca[e] for e in all_edges)

    group = list(signed_permutations())
    assert len(group) == 48
    assert sum(det == 1 for _, _, det in group) == 24
    assert sum(det == -1 for _, _, det in group) == 24

    key_a = canonical_coloring(ca, all_edges)
    key_b = canonical_coloring(cb, all_edges)
    orbit_a, orbit_b = set(), set()
    proper_a_to_b, improper_a_to_b = [], []
    stabilizer_a = []
    for p, signs, det in group:
        image_a = act_coloring(ca, p, signs)
        image_b = act_coloring(cb, p, signs)
        ka = canonical_coloring(image_a, all_edges)
        kb = canonical_coloring(image_b, all_edges)
        orbit_a.add(ka)
        orbit_b.add(kb)
        if ka == key_a:
            stabilizer_a.append((p, signs, det))
        if ka == key_b:
            (proper_a_to_b if det == 1 else improper_a_to_b).append((p, signs))

    trigrams = face_trigrams(ca)
    counts = {}
    for _, word in trigrams:
        counts[word] = counts.get(word, 0) + 1

    # The face-word distribution is reported as data; no expected Bagua
    # coverage is imposed by the test.
    return {
        "octahedral_group_order": len(group),
        "proper_order": 24,
        "improper_order": 24,
        "edge_count": len(all_edges),
        "face_count": 8,
        "orbit_size_A": len(orbit_a),
        "orbit_size_B": len(orbit_b),
        "stabilizer_size_A": len(stabilizer_a),
        "A_and_B_same_Oh_orbit": key_b in orbit_a,
        "proper_maps_A_to_B": len(proper_a_to_b),
        "improper_maps_A_to_B": len(improper_a_to_b),
        "A_face_trigrams": trigrams,
        "A_trigram_counts": dict(sorted(counts.items())),
    }


if __name__ == "__main__":
    from pprint import pprint
    pprint(run_audit())
    print("Jitterbug octahedral octahedral action audit: PASS")
