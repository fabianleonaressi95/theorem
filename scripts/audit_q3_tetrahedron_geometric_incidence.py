#!/usr/bin/env python3
"""Audit one proposed eight-tetrahedron Q3 star from explicit geometry.

Input JSON schema:
{
  "star_id": "000",
  "tetrahedra": [{"id":"t0","bits":"000","vertices":[0,1,2,3]}, ...],
  "coordinates": {"0":[x,y,z], "1":[x,y,z], ...}
}

This checks combinatorial face incidence, nondegeneracy, and whether the
eight tetrahedron centroids form an affine 3-parallelotope. It does NOT
certify absence of geometric overlap or prove this is Haramein's construction.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from itertools import combinations
import json
import math
from pathlib import Path


BITS = {f"{i:03b}" for i in range(8)}


def det3(a, b, c):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def norm(a):
    return math.sqrt(sum(x * x for x in a))


def tetra_signed_volume(points):
    a, b, c, d = points
    return det3(sub(b, a), sub(c, a), sub(d, a)) / 6.0


def tetra_centroid(points):
    return tuple(sum(p[k] for p in points) / 4.0 for k in range(3))


def face_incidence(tetrahedra):
    faces = defaultdict(list)
    for tet in tetrahedra:
        ids = tuple(tet["vertices"])
        if len(ids) != 4 or len(set(ids)) != 4:
            raise ValueError(f"tetrahedron {tet['id']} must have four distinct vertex IDs")
        for omitted in range(4):
            face = tuple(sorted(ids[:omitted] + ids[omitted + 1 :]))
            faces[face].append(tet["id"])
    return faces


def q3_edges():
    return {
        tuple(sorted((a, b)))
        for a, b in combinations(sorted(BITS), 2)
        if sum(x != y for x, y in zip(a, b)) == 1
    }


def centroid_parallelotope_residual(centroids):
    """Return max coordinate spread among the four opposite-vertex sums."""
    sums = []
    for bits in ("000", "001", "010", "011"):
        opposite = "".join("1" if x == "0" else "0" for x in bits)
        sums.append(add(centroids[bits], centroids[opposite]))
    mean = tuple(sum(v[k] for v in sums) / 4.0 for k in range(3))
    return max(norm(sub(v, mean)) for v in sums)


def audit(data, tolerance=1e-10):
    tetrahedra = data["tetrahedra"]
    coordinates = {
        str(k): tuple(float(x) for x in v)
        for k, v in data["coordinates"].items()
    }
    if tolerance <= 0:
        raise ValueError("tolerance must be positive")
    if len(tetrahedra) != 8:
        raise ValueError(f"expected 8 tetrahedra, got {len(tetrahedra)}")
    ids = [tet["id"] for tet in tetrahedra]
    if len(set(ids)) != len(ids):
        raise ValueError("tetrahedron IDs must be unique")

    by_bits = {}
    for tet in tetrahedra:
        bits = tet["bits"]
        if bits not in BITS or bits in by_bits:
            raise ValueError(f"invalid or duplicate 3-bit label: {bits!r}")
        by_bits[bits] = tet
    if set(by_bits) != BITS:
        raise ValueError("the eight suffix labels must be exactly 000,...,111")

    signed_volumes = {}
    centroids = {}
    for bits, tet in by_bits.items():
        try:
            pts = [coordinates[str(v)] for v in tet["vertices"]]
        except KeyError as exc:
            raise ValueError(f"missing coordinate for vertex ID {exc.args[0]}") from exc
        if any(len(p) != 3 or not all(math.isfinite(x) for x in p) for p in pts):
            raise ValueError("all coordinates must be finite three-dimensional vectors")
        volume = tetra_signed_volume(pts)
        signed_volumes[bits] = volume
        if abs(volume) <= tolerance:
            raise ValueError(f"degenerate tetrahedron at label {bits}")
        centroids[bits] = tetra_centroid(pts)

    faces = face_incidence(tetrahedra)
    nonmanifold = {face: ids for face, ids in faces.items() if len(ids) > 2}
    if nonmanifold:
        raise ValueError(f"non-manifold triangular faces: {nonmanifold}")

    actual_edges = set()
    for ids in faces.values():
        if len(ids) == 2:
            actual_edges.add(tuple(sorted(ids)))
    id_to_bits = {tet["id"]: bits for bits, tet in by_bits.items()}
    actual_bits_edges = {
        tuple(sorted((id_to_bits[a], id_to_bits[b])))
        for a, b in actual_edges
    }
    expected = q3_edges()
    missing = sorted(expected - actual_bits_edges)
    extra = sorted(actual_bits_edges - expected)

    residual = centroid_parallelotope_residual(centroids)
    # Three edge vectors from one centroid; nonzero determinant means a
    # full-dimensional affine image of the 3-cube.
    c0 = centroids["000"]
    generators = [
        sub(centroids["100"], c0),
        sub(centroids["010"], c0),
        sub(centroids["001"], c0),
    ]
    parallelotope_det = abs(det3(*generators))

    boundary_faces = sum(1 for ids in faces.values() if len(ids) == 1)
    shared_faces = sum(1 for ids in faces.values() if len(ids) == 2)
    same_orientation = len({1 if v > 0 else -1 for v in signed_volumes.values()}) == 1

    return {
        "star_id": data.get("star_id"),
        "tetrahedra": len(tetrahedra),
        "face_adjacency_edges": len(actual_bits_edges),
        "expected_q3_edges": len(expected),
        "q3_face_adjacency_exact": not missing and not extra,
        "missing_q3_edges": missing,
        "extra_face_adjacencies": extra,
        "shared_faces": shared_faces,
        "boundary_faces": boundary_faces,
        "nondegenerate_tetrahedra": len(signed_volumes),
        "consistent_input_orientation_sign": same_orientation,
        "centroid_parallelotope_residual": residual,
        "centroid_parallelotope_within_tolerance": residual <= tolerance,
        "centroid_parallelotope_determinant": parallelotope_det,
        "centroid_set_full_dimensional": parallelotope_det > tolerance,
        "geometric_overlap": "not tested",
        "interpretation": (
            "combinatorial Q3 and centroid-parallelotope checks passed"
            if not missing and not extra and residual <= tolerance and parallelotope_det > tolerance
            else "candidate star fails at least one declared Q3/parallelotope criterion"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON file describing one 8-tetrahedron star")
    parser.add_argument("--tolerance", type=float, default=1e-10)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    print(json.dumps(audit(data, tolerance=args.tolerance), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
