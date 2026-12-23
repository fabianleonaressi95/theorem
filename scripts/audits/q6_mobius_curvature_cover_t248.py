#!/usr/bin/env python3
"""Exact cochain and cycle-cover audit extending T247.

This audit deliberately separates:
  (i) an edge-sign extension with its forced, Bianchi-closed curvature;
  (ii) an abstract codimension-two excision criterion (not an embedded K);
  (iii) the connected double cover of the T117 cycle (not of S^4).
"""
import json
import sys
from pathlib import Path
from collections import Counter
from functools import lru_cache

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.audits.q6_mobius_permutohedral_bridge import audit as audit_t247

N = 6
FACE_CYCLE = (0, 1, 2, 5, 4, 3)
SIGNS = (1, 1, 1, 1, 1, -1)


def strict_chains(vertices, length):
    # Generate only valid inclusion chains; avoid scanning |V|^4 tuples.
    result = []
    def extend(prefix):
        if len(prefix) == length:
            result.append(tuple(prefix))
            return
        lower = prefix[-1] if prefix else 0
        for upper in vertices:
            if upper > lower and (lower & upper) == lower:
                extend(prefix + [upper])
    extend([])
    return result


@lru_cache(maxsize=1)
def audit():
    # The proper Boolean order complex: vertices are nonempty proper masks.
    vertices = list(range(1, 63))
    edges = strict_chains(vertices, 2)
    triangles = strict_chains(vertices, 3)
    tetrahedra = strict_chains(vertices, 4)
    edge_id = {e: i for i, e in enumerate(edges)}

    # Lift the T117 signs to the 12-edge subdivided cycle.
    axis = {face: i for i, face in enumerate(FACE_CYCLE)}
    cycle_edges = []
    omega = [0] * len(edges)  # 0 means +1; 1 means -1.
    for k, face in enumerate(FACE_CYCLE):
        nxt = FACE_CYCLE[(k + 1) % N]
        a, b = 1 << axis[face], 1 << axis[nxt]
        pair = a | b
        first, second = (a, pair), (b, pair)
        cycle_edges.extend((first, second))
        omega[edge_id[first]] = int(SIGNS[k] == -1)
        # The second edge is assigned +1.

    cycle_holonomy_bit = sum(omega[edge_id[e]] for e in cycle_edges) % 2
    assert cycle_holonomy_bit == 1

    # F = delta omega on every 2-simplex. This is a genuine coboundary.
    F = []
    for a, b, c in triangles:
        F.append(omega[edge_id[(a, b)]] ^
                 omega[edge_id[(a, c)]] ^
                 omega[edge_id[(b, c)]])
    support = [triangles[i] for i, value in enumerate(F) if value]

    # Discrete Bianchi identity delta F = 0 on every 3-simplex.
    triangle_id = {t: i for i, t in enumerate(triangles)}
    for a, b, c, d in tetrahedra:
        faces = ((a, b, c), (a, b, d), (a, c, d), (b, c, d))
        assert sum(F[triangle_id[t]] for t in faces) % 2 == 0

    # Reconstruct the explicit 24-triangle filling from T247 and apply Stokes.
    t247 = audit_t247()["T117_cycle_embedding"]
    filling_flags = t247["filling_chain_flags"]
    filling = []
    for flag in filling_flags:
        masks = tuple(sum(1 << x for x in subset) for subset in flag)
        filling.append(masks)
    assert len(filling) == 24
    filling_curvature = sum(F[triangle_id[t]] for t in filling) % 2
    assert filling_curvature == cycle_holonomy_bit == 1

    # A curvature supported on exactly one triangle cannot satisfy Bianchi:
    # every 2-simplex lies in at least one 3-simplex of this pure 4-complex.
    cofaces = Counter()
    for a, b, c, d in tetrahedra:
        for t in ((a, b, c), (a, b, d), (a, c, d), (b, c, d)):
            cofaces[t] += 1
    assert all(cofaces[t] > 0 for t in triangles)
    single_triangle_is_bianchi_closed = False

    # Double cover of the signed 12-cycle: sheet bit changes across a negative edge.
    lifted = []
    for i in range(12):
        for sheet in (0, 1):
            lifted.append((i, sheet))
    lift_edges = set()
    for i in range(12):
        sign_bit = int(SIGNS[i // 2] == -1) if i % 2 == 0 else 0
        j = (i + 1) % 12
        for sheet in (0, 1):
            lift_edges.add(tuple(sorted(((i, sheet), (j, sheet ^ sign_bit)))))
    # Connectivity and one 24-cycle follow by explicit traversal.
    adjacency = {v: set() for v in lifted}
    for u, v in lift_edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    assert all(len(adjacency[v]) == 2 for v in lifted)
    start, current, previous = (0, 0), (0, 0), None
    visited = []
    while not visited or current != start:
        visited.append(current)
        nxt = next(v for v in adjacency[current] if v != previous)
        previous, current = current, nxt
        assert len(visited) <= 24
    assert len(visited) == 24 and set(visited) == set(lifted)

    return {
        "status": "EXACT_CERTIFICATE",
        "base": {"complex": "proper-part order complex of B6",
                 "homotopy_type": "S^4", "vertices": len(vertices),
                 "edges": len(edges), "triangles": len(triangles),
                 "tetrahedra": len(tetrahedra)},
        "curvature_model": {
            "edge_extension": "T117 signs on first edge of each subdivided pair; +1 on second; +1 elsewhere",
            "curvature_definition": "F = delta omega over F2",
            "negative_triangles": len(support),
            "support_triangle_masks": [list(t) for t in support],
            "bianchi_delta_F_zero_on_all_tetrahedra": True,
            "filling_triangles": len(filling),
            "curvature_pairing_with_filling_mod2": filling_curvature,
            "boundary_holonomy_bit": cycle_holonomy_bit,
            "single_triangle_curvature_support_bianchi_closed": single_triangle_is_bianchi_closed,
            "minimum_support_not_claimed": True
        },
        "excision_model": {
            "candidate": "complement of an unknotted S2 in S4",
            "homology": "H1(S4 minus S2; Z) = Z; hence H1(-; F2) = F2",
            "required_condition": "the embedded Z12 must link the removed S2 oddly",
            "embedded_linking_sphere_constructed": False,
            "status": "CONDITIONAL"
        },
        "double_cover_model": {
            "base": "signed cycle Z12 only",
            "vertices": 24, "edges": 24, "connected_components": 1,
            "cycle_length": 24, "lifted_holonomy": 1,
            "cover_of_full_S4_claimed": False
        },
        "scope": {
            "proved": [
                "an explicit extension of the T117 edge signs exists on the full 1-skeleton",
                "its curvature F=delta omega is Bianchi-closed on every tetrahedron",
                "the curvature pairing with C24 is odd, as required by Stokes",
                "a one-triangle curvature support is incompatible with the Bianchi identity",
                "the signed Z12 has a connected 24-vertex double cover with trivial lifted holonomy"
            ],
            "conditional_or_open": [
                "minimum-cardinality curvature support among all extensions",
                "an embedded codimension-two excision K linked oddly with Z12",
                "a double cover of an excised ambient complex extending the cycle cover",
                "an S6-equivariant geometric realization of the curvature defect",
                "an Extended Jitterbug realization"
            ]
        }
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
