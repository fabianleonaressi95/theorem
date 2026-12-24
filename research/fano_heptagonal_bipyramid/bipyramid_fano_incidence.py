"""Exact incidence audit for the heptagonal bipyramid over a Singer-labelled Fano plane.

The construction is deliberately a face-to-line correspondence, not a simplicial
map: each triangular face has two equatorial vertices and one apex, whereas a
Fano line has three Fano points.  The third Fano point is the unique completion
of the equatorial edge; the apex is not assigned a Fano point.
"""
from __future__ import annotations

import json

# Powers alpha^0,...,alpha^6 in F_8, with alpha^3 + alpha + 1 = 0,
# expressed in the basis (1, alpha, alpha^2).
FANO_POINTS = (1, 2, 4, 3, 6, 7, 5)
NORTH, SOUTH = "N", "S"


def fano_line(i: int) -> frozenset[int]:
    """The Fano line through alpha^i and alpha^(i+1)."""
    i %= 7
    return frozenset((FANO_POINTS[i], FANO_POINTS[(i + 1) % 7],
                      FANO_POINTS[(i + 3) % 7]))


def all_fano_lines() -> frozenset[frozenset[int]]:
    return frozenset(fano_line(i) for i in range(7))


def bipyramid_faces() -> tuple[tuple[str, int, int], ...]:
    """14 oriented-by-label triangles (pole, equatorial i, equatorial i+1)."""
    return tuple(
        (pole, i, (i + 1) % 7)
        for pole in (NORTH, SOUTH)
        for i in range(7)
    )


def bipyramid_edges() -> frozenset[tuple[str, int]]:
    """Tagged edges: ('eq', i) or ('spoke-N'/'spoke-S', i)."""
    edges = {("eq", i) for i in range(7)}
    edges.update((f"spoke-{pole}", i)
                 for pole in (NORTH, SOUTH) for i in range(7))
    return frozenset(edges)


def face_line(face: tuple[str, int, int]) -> frozenset[int]:
    """Complete the face's equatorial edge to its unique Fano line."""
    _pole, i, j = face
    if j != (i + 1) % 7:
        raise ValueError("face base must be a positively indexed cycle edge")
    return fano_line(i)


def certificate() -> dict:
    faces = bipyramid_faces()
    lines = all_fano_lines()
    face_images = [face_line(face) for face in faces]
    image_multiplicities = {
        str(i): sum(1 for image in face_images if image == fano_line(i))
        for i in range(7)
    }
    # The seven equatorial edges are in bijection with the seven Fano lines.
    edge_line_map = {i: fano_line(i) for i in range(7)}
    # Every line contains exactly its corresponding cycle edge among the
    # seven equatorial edges.
    line_edge_degrees = {
        str(i): sum(
            1 for j in range(7)
            if {FANO_POINTS[j], FANO_POINTS[(j + 1) % 7]}.issubset(fano_line(i))
        )
        for i in range(7)
    }
    return {
        "vertices": 9,
        "edges": len(bipyramid_edges()),
        "faces": len(faces),
        "euler_characteristic": 9 - len(bipyramid_edges()) + len(faces),
        "fano_points": len(set(FANO_POINTS)),
        "fano_lines": len(lines),
        "equatorial_edge_to_fano_line_bijective": len(set(edge_line_map.values())) == 7,
        "every_face_base_edge_in_its_fano_line": all(
            {FANO_POINTS[face[1]], FANO_POINTS[face[2]]}.issubset(face_line(face))
            for face in faces
        ),
        "each_fano_line_has_one_equatorial_edge": set(line_edge_degrees.values()) == {1},
        "face_to_line_fibre_sizes": sorted(image_multiplicities.values()),
        "rotation_equivariant": all(
            fano_line(i + 1) == frozenset(
                FANO_POINTS[(j + 1) % 7]
                for j in fano_line(i)
                for _ in (0,)
            )
            for i in range(7)
        ),
        "image_multiplicities": sorted(image_multiplicities.values()),
        "line_edge_degrees": sorted(line_edge_degrees.values()),
        "scope": (
            "exact face-to-line incidence correspondence; not a simplicial map, "
            "not a cellular map Q6-to-bipyramid, and not a Hodge intertwiner"
        ),
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
