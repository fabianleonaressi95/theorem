#!/usr/bin/env python3
"""Exact first-stage symmetry certificate for the graphic matroid of Q6.

The full cube automorphism group is C2 wr S6: coordinate permutations
combined with independent coordinate flips. This script certifies its order
and its transitive actions on vertices, edges, and square 2-faces.

It deliberately does NOT quotient the Chow ring or claim that orbit counts
alone determine Lefschetz ranks.
"""
from itertools import permutations, product
import json
from pathlib import Path

N = 6
PERMS = list(permutations(range(N)))
FLIPS = list(product((0, 1), repeat=N))


def act_vertex(v: int, perm: tuple[int, ...], flip: tuple[int, ...]) -> int:
    out = 0
    for i in range(N):
        bit = ((v >> i) & 1) ^ flip[i]
        out |= bit << perm[i]
    return out


def edge(u: int, v: int) -> tuple[int, int]:
    return (u, v) if u < v else (v, u)


def all_edges():
    return {edge(v, v ^ (1 << i)) for v in range(1 << N)
            for i in range(N) if not ((v >> i) & 1)}


def square_faces():
    faces = set()
    for i in range(N):
        for j in range(i + 1, N):
            for base in range(1 << N):
                if (base >> i) & 1 or (base >> j) & 1:
                    continue
                verts = tuple(sorted((base, base ^ (1 << i),
                                      base ^ (1 << j),
                                      base ^ (1 << i) ^ (1 << j))))
                faces.add(verts)
    return faces


def main():
    group_order = len(PERMS) * len(FLIPS)
    vertices = set(range(1 << N))
    edges = all_edges()
    faces = square_faces()

    vertex_orbit = {
        act_vertex(0, p, f)
        for p in PERMS for f in FLIPS
    }
    edge_orbit = set()
    for p in PERMS:
        for f in FLIPS:
            a = act_vertex(0, p, f)
            b = act_vertex(1, p, f)
            edge_orbit.add(edge(a, b))

    # A canonical square representative is the face in coordinates 0,1
    # with all remaining coordinates zero.
    rep = (0, 1, 2, 3)
    face_orbit = set()
    for p in PERMS:
        for f in FLIPS:
            image = tuple(sorted(act_vertex(v, p, f) for v in rep))
            face_orbit.add(image)

    assert group_order == 46080
    assert len(vertices) == 64 and len(vertex_orbit) == 64
    assert len(edges) == 192 and edge_orbit == edges
    assert len(faces) == 240 and face_orbit == faces

    result = {
        "group": "Aut(Q6) = C2 wr S6",
        "group_order": group_order,
        "sets": {
            "vertices": {"size": len(vertices), "orbit_count": 1,
                         "orbit_size": len(vertex_orbit),
                         "stabilizer_order": group_order // len(vertex_orbit)},
            "edges": {"size": len(edges), "orbit_count": 1,
                      "orbit_size": len(edge_orbit),
                      "stabilizer_order": group_order // len(edge_orbit)},
            "square_faces": {"size": len(faces), "orbit_count": 1,
                             "orbit_size": len(face_orbit),
                             "stabilizer_order": group_order // len(face_orbit)}
        },
        "scope": {
            "certified": ["group order", "vertex transitivity",
                          "edge transitivity", "square-face transitivity"],
            "not_claimed": ["all flat orbits", "Chow-ring quotient basis",
                            "Lefschetz multiplication ranks",
                            "Hodge-Riemann signatures"]
        }
    }
    Path("q6_cube_symmetry_certificate.json").write_text(
        json.dumps(result, indent=2) + "\\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
