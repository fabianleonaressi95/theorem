#!/usr/bin/env python3
"""Audit the current Jitterbug graph count against Wyler's prefactor."""
from fractions import Fraction
from pathlib import Path
import sys

# Running ``python scripts/<name>.py`` puts only ``scripts/`` on sys.path.
# Add the repository root so the sibling ``audits`` namespace is importable
# both in CI and from a source checkout, independent of the caller directory.
_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from audits.jitterbug_gray_kinematics import (
    cuboctahedron,
    edge_list,
    rigid_triangles,
)


def connected_vertex_count(vertices, edges):
    adjacency = {i: set() for i in range(len(vertices))}
    for i, j in edges:
        adjacency[i].add(j)
        adjacency[j].add(i)
    seen = {0}
    stack = [0]
    while stack:
        node = stack.pop()
        for nxt in adjacency[node] - seen:
            seen.add(nxt)
            stack.append(nxt)
    return len(seen)


def audit():
    vertices = cuboctahedron()
    edges = edge_list(vertices)
    panels = rigid_triangles(vertices)
    connected = connected_vertex_count(vertices, edges)
    cycle_rank = len(edges) - len(vertices) + 1 if connected == len(vertices) else None

    # V(Q5)=(8/3)pi^3 and V(S4)=(8/3)pi^2:
    # 8*pi / (V(Q5)*V(S4)) = [8 / (64/9)] * pi^(-4).
    prefactor_coefficient = Fraction(8, 1) / (Fraction(8, 3) * Fraction(8, 3))
    assert prefactor_coefficient == Fraction(9, 8)

    # D5 volume coefficient is 1/(2^4 * 5!) = 1/1920.
    d5_denominator = 2**4 * 120
    assert d5_denominator == 1920

    assert len(vertices) == 12
    assert len(edges) == 24
    assert connected == 12
    assert cycle_rank == 13
    assert len(panels) == 8

    return {
        "jitterbug": {
            "vertices": len(vertices),
            "struts": len(edges),
            "connected_vertices": connected,
            "graph_cycle_rank": cycle_rank,
            "triangular_panels": len(panels),
            "canonical_nine_loop_count_present": False,
        },
        "wyler": {
            "V_Q5_pi3_coefficient": "8/3",
            "V_S4_pi2_coefficient": "8/3",
            "8pi_over_volume_product_pi_minus4_coefficient": str(prefactor_coefficient),
            "D5_volume_denominator": d5_denominator,
            "prefactor": "9/(8*pi^4)",
            "interpretation_of_9": "3*3 from the two volume normalizations",
        },
        "conclusion": (
            "The current Jitterbug strut graph has cycle rank 13 and eight "
            "triangular panels; it does not define nine independent loops."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
