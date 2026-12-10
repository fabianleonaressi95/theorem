#!/usr/bin/env python3
"""Exact B6-orbit canonicalization for graphic-matroid flats of Q6.

This is a symmetry-compression primitive, not an enumeration of all flats and
not a construction of the full Chow ring. Vertices are 6-bit integers.
"""
from __future__ import annotations

import itertools
import json
from math import factorial
from pathlib import Path

N = 6
NV = 1 << N
GROUP_ORDER = (1 << N) * factorial(N)


def vertex_image(v: int, perm: tuple[int, ...], flip: int) -> int:
    out = flip
    for i, j in enumerate(perm):
        if (v >> i) & 1:
            out ^= 1 << j
    return out


def all_vertex_maps():
    """Yield the 46,080 signed coordinate-permutation actions on 64 vertices."""
    for perm in itertools.permutations(range(N)):
        for flip in range(NV):
            yield tuple(vertex_image(v, perm, flip) for v in range(NV))


def normalize_partition(blocks) -> tuple[int, ...]:
    """Canonical syntactic form: sorted, disjoint, nonempty vertex bitmasks."""
    masks = tuple(sorted(int(b) for b in blocks))
    if not masks or any(b <= 0 or b >> NV for b in masks):
        raise ValueError("blocks must be nonempty 64-bit vertex masks")
    union = 0
    for b in masks:
        if union & b:
            raise ValueError("partition blocks must be pairwise disjoint")
        union |= b
    if union != (1 << NV) - 1:
        raise ValueError("partition must cover all 64 vertices")
    return masks


def transform_partition(partition: tuple[int, ...], vmap) -> tuple[int, ...]:
    transformed = []
    for block in partition:
        image = 0
        bits = block
        while bits:
            low = bits & -bits
            v = low.bit_length() - 1
            image |= 1 << vmap[v]
            bits ^= low
        transformed.append(image)
    return tuple(sorted(transformed))


def orbit_data(partition):
    """Return canonical orbit representative, orbit size, and stabilizer size."""
    part = normalize_partition(partition)
    canonical = None
    orbit = set()
    for vmap in all_vertex_maps():
        image = transform_partition(part, vmap)
        orbit.add(image)
        if canonical is None or image < canonical:
            canonical = image
    size = len(orbit)
    if GROUP_ORDER % size:
        raise AssertionError("orbit-stabilizer divisibility failed")
    return {
        "canonical_partition_masks": list(canonical),
        "orbit_size": size,
        "stabilizer_size": GROUP_ORDER // size,
    }


def partition_from_blocks(blocks):
    """Build a full vertex partition from explicit blocks; all others singleton."""
    used = set()
    out = []
    for block in blocks:
        b = set(block)
        if not b or used & b or any(v < 0 or v >= NV for v in b):
            raise ValueError("invalid or overlapping explicit block")
        used |= b
        mask = sum(1 << v for v in b)
        out.append(mask)
    out.extend(1 << v for v in range(NV) if v not in used)
    return normalize_partition(out)


def matroid_rank(partition) -> int:
    return sum(mask.bit_count() - 1 for mask in normalize_partition(partition))


def flat_edge_mask(partition):
    """Return the Q6 edge set of the graphic flat induced by the partition."""
    part = normalize_partition(partition)
    owner = {}
    for i, block in enumerate(part):
        bits = block
        while bits:
            low = bits & -bits
            owner[low.bit_length() - 1] = i
            bits ^= low
    edges = []
    for v in range(NV):
        for j in range(N):
            w = v ^ (1 << j)
            if v < w and owner[v] == owner[w]:
                edges.append((v, w))
    return edges


def main():
    # A single cube edge is one B6-orbit of size 192.
    edge_partition = partition_from_blocks([{0, 1}])
    edge_orbit = orbit_data(edge_partition)
    assert matroid_rank(edge_partition) == 1
    assert len(flat_edge_mask(edge_partition)) == 1
    assert edge_orbit["orbit_size"] == 192
    assert edge_orbit["stabilizer_size"] == 240

    # A representative rank-2 flat with a connected 3-vertex path.
    path3_partition = partition_from_blocks([{0, 1, 3}])
    path3_orbit = orbit_data(path3_partition)
    assert matroid_rank(path3_partition) == 2
    assert len(flat_edge_mask(path3_partition)) == 2

    # Two disjoint edges: record the orbit of this representative only.
    two_edges_partition = partition_from_blocks([{0, 1}, {2, 3}])
    two_edges_orbit = orbit_data(two_edges_partition)
    assert matroid_rank(two_edges_partition) == 2
    assert len(flat_edge_mask(two_edges_partition)) == 2

    # Invariance: applying a fixed cube automorphism does not change the key.
    fixed_map = next(all_vertex_maps())
    moved = transform_partition(edge_partition, fixed_map)
    assert orbit_data(moved)["canonical_partition_masks"] == edge_orbit["canonical_partition_masks"]

    result = {
        "object": "graphic matroid M(Q6^(1))",
        "cube_automorphism_group": "B6 = C2 wr S6",
        "group_order": GROUP_ORDER,
        "encoding": "vertex v is the integer with six binary coordinates",
        "orbit_representatives": {
            "single_edge_flat_rank_1": edge_orbit,
            "three_vertex_path_flat_rank_2": path3_orbit,
            "two_disjoint_edges_flat_rank_2": two_edges_orbit,
        },
        "checks": {
            "single_edge_orbit_size_192": True,
            "orbit_stabilizer_exact": True,
            "rank_and_flat_edge_sets": True,
            "canonical_key_invariant_under_group_action": True,
        },
        "scope": {
            "full_flat_orbit_enumeration": "OPEN",
            "orbit-incidence_poset": "OPEN",
            "equivariant Chow quotient and multiplicity spaces": "OPEN",
            "explicit Lefschetz matrices": "OPEN",
            "hodge_riemann_signatures": "OPEN",
        },
        "warning": (
            "Orbit representatives alone do not give the full Chow ring. "
            "The ring is not obtained by simply quotienting by B6; one must "
            "retain stabilizer representations or an equivariant basis."
        ),
    }
    Path("q6_matroidal_b6_orbit_certificate.json").write_text(
        json.dumps(result, indent=2) + "\\n", encoding="utf-8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
