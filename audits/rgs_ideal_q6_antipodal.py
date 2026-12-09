#!/usr/bin/env python3
"""Exact audit of the antipodal Z2 involution on Q6.

No external dependencies. This certifies the combinatorial involution and
its action on the edge ideal's monomial generators; it does not assert a
physical PSU/Anti-Twin interpretation.
"""
from __future__ import annotations

from itertools import combinations
import json


def bits(v: int) -> tuple[int, ...]:
    return tuple((v >> (5 - i)) & 1 for i in range(6))


def hamming(u: int, v: int) -> int:
    return (u ^ v).bit_count()


def antipode(v: int) -> int:
    return v ^ 0b111111


def audit() -> dict:
    vertices = range(64)
    edges = {
        (u, v)
        for u, v in combinations(vertices, 2)
        if hamming(u, v) == 1
    }
    # The antipodal image of an unordered edge is normalized.
    image_edges = {
        tuple(sorted((antipode(u), antipode(v))))
        for u, v in edges
    }
    orbits = {
        tuple(sorted((v, antipode(v))))
        for v in vertices
    }
    six_orbit = (0b000111, 0b001110, 0b011100,
                 0b111000, 0b110001, 0b100011)
    six_orbit_antipode = tuple(antipode(v) for v in six_orbit)
    half_turn_ok = all(
        antipode(six_orbit[i]) == six_orbit[(i + 3) % 6]
        for i in range(6)
    )
    degree = {v: sum(v in e for e in edges) for v in vertices}

    checks = {
        "64_vertices": len(tuple(vertices)) == 64,
        "192_edges": len(edges) == 192,
        "degree_six": all(d == 6 for d in degree.values()),
        "involution": all(antipode(antipode(v)) == v for v in vertices),
        "fixed_point_free": all(antipode(v) != v for v in vertices),
        "32_two_element_orbits": len(orbits) == 32 and all(len(o) == 2 for o in orbits),
        "graph_automorphism": image_edges == edges,
        "edge_ideal_generators_preserved": image_edges == edges,
        "selected_D6_orbit_half_turn": half_turn_ok,
    }
    return {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "involution": "J(v) = v XOR 63 (bitwise complement)",
        "orbits": len(orbits),
        "edge_count": len(edges),
        "selected_six_orbit": list(six_orbit),
        "selected_six_orbit_antipodes": list(six_orbit_antipode),
        "checks": checks,
        "epistemic_boundary": (
            "Exact graph/ideal symmetry only; no physical sheet or gauge "
            "interpretation is established."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
    raise SystemExit(0 if audit()["status"] == "PASS" else 1)
