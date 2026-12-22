#!/usr/bin/env python3
"""Exact audit: Gray-coded 8x8 torus grid as a spanning subgraph of Q6.

Standard library only. This is combinatorial bookkeeping, not an optical
realization or a physiological claim.
"""
import json
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "audits" / "Q6_TORUS_GRAY_CODE_AUDIT.json"

# Cyclic 3-bit Gray code: every consecutive pair, including 100 -> 000,
# differs in exactly one coordinate.
GRAY = [
    (0, 0, 0),
    (0, 0, 1),
    (0, 1, 1),
    (0, 1, 0),
    (1, 1, 0),
    (1, 1, 1),
    (1, 0, 1),
    (1, 0, 0),
]

def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))

def edge(a, b):
    return tuple(sorted((a, b)))

assert len(GRAY) == 8
assert len(set(GRAY)) == 8
assert all(hamming(GRAY[i], GRAY[(i + 1) % 8]) == 1 for i in range(8))

# Vertices of the toroidal 1-skeleton; labels lie in F_2^3 x F_2^3.
vertices = {(i, j): GRAY[i] + GRAY[j] for i, j in product(range(8), repeat=2)}
assert len(vertices) == 64
assert len(set(vertices.values())) == 64

torus_edges = set()
for i, j in product(range(8), repeat=2):
    torus_edges.add(edge(vertices[(i, j)], vertices[((i + 1) % 8, j)]))
    torus_edges.add(edge(vertices[(i, j)], vertices[(i, (j + 1) % 8)]))

q6_states = list(product((0, 1), repeat=6))
q6_edges = {
    edge(a, tuple(1 - bit if k == idx else bit for k, bit in enumerate(a)))
    for a in q6_states
    for idx in range(6)
}
# Each undirected edge is generated twice above.
assert len(q6_edges) == 192
assert len(torus_edges) == 128
assert torus_edges <= q6_edges
assert all(sum(e[0] == v or e[1] == v for e in torus_edges) == 4
           for v in q6_states)
assert all(sum(e[0] == v or e[1] == v for e in q6_edges) == 6
           for v in q6_states)

# Product CW structure on S^1 x S^1 with eight 0-cells and eight 1-cells
# on each factor: 64 vertices, 128 edges, 64 square 2-cells.
cell_counts = {"vertices": 64, "edges": 128, "faces": 64}
euler_characteristic = cell_counts["vertices"] - cell_counts["edges"] + cell_counts["faces"]
assert euler_characteristic == 0
assert 64 - 128 + 64 == 0

result = {
    "schema": "Q6_TORUS_GRAY_CODE_AUDIT_v1",
    "gray_code_cycle": ["".join(map(str, g)) for g in GRAY],
    "gray_cycle": {
        "labels": 8,
        "distinct_labels": len(set(GRAY)),
        "cyclic_neighbor_hamming_distance": 1,
        "status": "EXACT",
    },
    "toroidal_1_skeleton": {
        "graph": "C8 square C8",
        "vertices": len(vertices),
        "undirected_edges": len(torus_edges),
        "degree_each_vertex": 4,
        "status": "EXACT",
    },
    "q6_hypercube": {
        "vertices": len(q6_states),
        "undirected_edges": len(q6_edges),
        "degree_each_vertex": 6,
        "toroidal_edges_embedded": len(torus_edges),
        "q6_edges_not_in_toroidal_grid": len(q6_edges - torus_edges),
        "toroidal_grid_is_spanning_subgraph": torus_edges <= q6_edges,
        "status": "EXACT",
    },
    "product_CW_structure": {
        "space": "S1 x S1",
        **cell_counts,
        "euler_characteristic": euler_characteristic,
        "betti_numbers": [1, 2, 1],
        "status": "EXACT",
    },
    "interpretive_guardrails": [
        "The 64 torus vertices, 128 edges, and 64 square faces are different cell dimensions; the 64 face labels must not be conflated with the 64 vertices.",
        "The toroidal 1-skeleton C8 square C8 is a 128-edge spanning subgraph of the 192-edge Q6 hypercube, not the full Q6 graph.",
        "The Gray code preserves cyclic adjacency of the eight sectors; ordinary binary order does not preserve the 7-to-0 wraparound edge.",
        "This is an abstract combinatorial embedding, not a derivation from Vesica/Vieth-Muller optics or a neural code.",
        "The common-input C1 grid result remains 12 of 64 observed pairs on 10,625 samples; no continuous surjectivity is inferred."
    ],
    "literature_bridge": {
        "adiprasito": {
            "work": "Combinatorial Lefschetz Theorems Beyond Positivity",
            "arxiv": "1812.10454",
            "theorem": "9.2",
            "potential_dimension_specialization": "For a triangulated 2-manifold, d-1=2 so d=3; the theorem's k-range is k=0,1.",
            "status": "CONCEPTUAL_TOOL_ONLY_NOT_APPLIED_TO_Q6"
        },
        "giesler": {
            "work": "Jacobian rings and the infinitesimal Torelli Theorem",
            "arxiv": "2601.17765",
            "potential_bridge": "Complexify S1 x S1 inside (C*)^2; a Giesler-style application would require specifying a Laurent polynomial and studying its hypersurface/Jacobian and Hodge-period data.",
            "status": "CONDITIONAL_RESEARCH_BRIDGE_NOT_A_RESULT_ABOUT_THIS_TORUS"
        }
    },
    "epistemic_status": {
        "gray_cycle_and_graph_counts": "EXACT",
        "toroidal_graph_as_spanning_subgraph_of_q6": "EXACT",
        "CW_counts_and_euler_characteristic": "EXACT",
        "betti_numbers_of_torus": "EXACT_TOPOLOGICAL_FACT",
        "adiprasito_application_to_a_chosen_triangulation": "OPEN",
        "giesler_style_laurent_hypersurface_application": "OPEN",
        "physical_optical_realization": "OPEN",
        "physiological_independence": "OPEN"
    }
}
OUTPUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
print(json.dumps(result, indent=2, sort_keys=True))
