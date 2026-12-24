#!/usr/bin/env python3
"""Exact terminal-link H2 gate for the 304-vertex Q6 face-centre republic.

Reuses the frozen republic construction and its exact 303-prefix H1 audit.
It determines the homology that the final star-neighbourhood must have if
Adiprasito Condition (1) is to hold at the last proper prefix.
"""
from collections import defaultdict, deque
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from q6_face_centre_hereditary_republic import (
    build_republic, audit_link_orders, audit_global_prefixes, core_h1
)


def graph_betti1(vertices, edges):
    vertices = set(vertices)
    adjacency = {v: set() for v in vertices}
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    components = 0
    unseen = set(vertices)
    while unseen:
        components += 1
        root = unseen.pop()
        queue = deque([root])
        while queue:
            v = queue.popleft()
            for u in adjacency[v] & unseen:
                unseen.remove(u)
                queue.append(u)
    return len(edges) - len(vertices) + components, components


def exact_homology_2complex(vertices, edges, triangles):
    """Return exact Q-homology ranks for a finite simplicial 2-complex."""
    from sympy import QQ
    from sympy.polys.matrices import DomainMatrix

    vertices = set(vertices)
    edges = tuple(sorted(e for e in edges
                         if e[0] in vertices and e[1] in vertices))
    edge_index = {e: i for i, e in enumerate(edges)}
    triangles = tuple(sorted(t for t in triangles
                             if all(v in vertices for v in t)))

    # Boundary of [a,b,c], with a<b<c:
    # [b,c] - [a,c] + [a,b]. All edge orientations are increasing.
    entries = {}
    for col, (a, b, c) in enumerate(triangles):
        for edge, sign in (((b, c), 1), ((a, c), -1), ((a, b), 1)):
            entries[(edge_index[edge], col)] = sign
    rank_d2 = int(DomainMatrix.from_dok(
        entries, (len(edges), len(triangles)), QQ
    ).rank()) if triangles else 0

    beta1_graph, components = graph_betti1(vertices, edges)
    rank_d1 = len(vertices) - components
    beta1 = len(edges) - rank_d1 - rank_d2
    beta2 = len(triangles) - rank_d2
    return {
        "vertices": len(vertices), "edges": len(edges),
        "triangles": len(triangles), "components": components,
        "rank_d1_over_Q": rank_d1, "rank_d2_over_Q": rank_d2,
        "beta1_over_Q": beta1, "beta2_over_Q": beta2,
    }


def link_graph(vertex, triangles):
    edges = set()
    vertices = set()
    for tri in triangles:
        if vertex not in tri:
            continue
        other = tuple(x for x in tri if x != vertex)
        assert len(other) == 2
        a, b = other
        vertices.update((a, b))
        edges.add(tuple(sorted((a, b))))
    return vertices, edges


def main():
    order, global_rank, edge_set, triangle_set, centre_data = build_republic()
    edges = set(edge_set)
    triangles = set(triangle_set)
    assert len(order) == 304 and len(edges) == 1152 and len(triangles) == 960

    # Verify the full core 2-skeleton H1 independently; coning each square
    # boundary to its centre preserves this H1 value for the republic.
    full_core_h1 = core_h1(range(64))
    assert full_core_h1["beta1_over_Q"] == 0

    # Re-run the exact global H1 and local-link prefix/suffix gates.
    local = audit_link_orders(order, global_rank, triangles)
    prefix_rows = audit_global_prefixes(order, global_rank, centre_data)
    assert len(prefix_rows) == 303

    terminal = order[-1]
    assert terminal == 32, terminal
    remaining = set(range(304)) - {terminal}
    remaining_edges = {e for e in edges if terminal not in e}
    remaining_triangles = {t for t in triangles if terminal not in t}

    # Compute H1 from the actual simplicial boundary map of the full
    # 2-complex. A graph cycle-rank check alone is NOT H1 of a 2-complex.
    deleted_homology = exact_homology_2complex(
        remaining, remaining_edges, remaining_triangles
    )
    full_homology = exact_homology_2complex(
        set(range(304)), edges, triangles
    )
    assert deleted_homology["components"] == 1
    assert deleted_homology["rank_d2_over_Q"] == 829
    assert deleted_homology["beta1_over_Q"] == 0
    assert deleted_homology["beta2_over_Q"] == 101
    assert full_homology["components"] == 1
    assert full_homology["rank_d2_over_Q"] == 849
    assert full_homology["beta1_over_Q"] == 0
    assert full_homology["beta2_over_Q"] == 111
    chi_deleted = (len(remaining) - len(remaining_edges)
                   + len(remaining_triangles))
    chi_full = 304 - 1152 + 960
    assert chi_deleted == 102 and chi_full == 112
    components = deleted_homology["components"]
    beta1 = deleted_homology["beta1_over_Q"]
    beta2_deleted = deleted_homology["beta2_over_Q"]
    beta2_full = full_homology["beta2_over_Q"]

    # Exact link graph of the terminal core vertex: subdivision of K_6.
    link_vertices, link_edges = link_graph(terminal, triangles)
    link_beta1, link_components = graph_betti1(link_vertices, link_edges)
    assert (len(link_vertices), len(link_edges), link_components, link_beta1) == (21, 30, 1, 10)

    # Relative pair (Gamma, Gamma-32): C_2(rel) has one generator
    # per triangle through 32, hence one per link edge; C_1(rel)
    # has one generator per edge through 32, hence one per link vertex.
    # The relative boundary is the graph incidence map of lk(32).
    relative_c2 = sum(1 for tri in triangles if terminal in tri)
    relative_c1 = sum(1 for edge in edges if terminal in edge)
    relative_rank_d2 = len(link_vertices) - link_components
    relative_beta2 = relative_c2 - relative_rank_d2
    assert (relative_c2, relative_c1, relative_rank_d2,
            relative_beta2) == (30, 21, 20, 10)

    # In the long exact sequence of (Gamma, Gamma-32), the connecting
    # map H_2(Gamma) -> H_2(Gamma,Gamma-32) is onto because
    # H_1(Gamma-32;Q)=0. Its rank is therefore dim H_2(rel)=10.
    # The exact rational boundary ranks above independently give the
    # same dimension difference 111-101=10.
    connection_rank = beta2_full - beta2_deleted
    assert connection_rank == relative_beta2 == link_beta1 == 10

    # Classify every republic vertex link. The 64 core links are subdivisions
    # of K6; the 240 square-centre links are 4-cycles.
    core_link_hist = defaultdict(int)
    centre_link_hist = defaultdict(int)
    for v in range(304):
        lv, le = link_graph(v, triangles)
        b1, cc = graph_betti1(lv, le)
        assert cc == 1
        if v < 64:
            core_link_hist[(len(lv), len(le), b1)] += 1
        else:
            centre_link_hist[(len(lv), len(le), b1)] += 1
    assert dict(core_link_hist) == {(21, 30, 10): 64}
    assert dict(centre_link_hist) == {(4, 4, 1): 240}

    cert = {
        "status": "PASS_EXACT_TERMINAL_LINK_H2_GATE",
        "republic_f_vector": [304, 1152, 960],
        "frozen_order_last_vertex": terminal,
        "proper_terminal_prefix": 303,
        "full_republic": {
            "chi": chi_full, "beta1_Q": full_homology["beta1_over_Q"],
            "rank_d2_Q": full_homology["rank_d2_over_Q"],
            "beta2_Q": beta2_full
        },
        "terminal_prefix": {
            "vertices": len(remaining),
            "edges": len(remaining_edges),
            "triangles": len(remaining_triangles),
            "chi": chi_deleted,
            "components": components,
            "rank_d2_Q": deleted_homology["rank_d2_over_Q"],
            "beta1_Q": beta1,
            "beta2_Q": beta2_deleted
        },
        "terminal_link": {
            "vertices": len(link_vertices),
            "edges": len(link_edges),
            "components": link_components,
            "beta1_Q": link_beta1,
            "type": "subdivision of K6"
        },
        "relative_pair": {
            "C2_dimension": relative_c2,
            "C1_dimension": relative_c1,
            "rank_relative_d2_Q": relative_rank_d2,
            "beta2_relative_Q": relative_beta2,
            "connecting_map_rank_Q": connection_rank
        },
        "all_core_vertex_links": {
            "count": 64, "f_vector_graph": [21, 30],
            "beta1_Q": 10
        },
        "all_square_centre_links": {
            "count": 240, "f_vector_graph": [4, 4],
            "beta1_Q": 1
        },
        "all_303_global_prefix_H1_gates": "PASS exact rational boundary ranks",
        "all_2000_vertex_link_prefix_suffix_connectivity_gates": "PASS",
        "necessary_railway_condition": (
            "If N_W303 strongly deformation retracts onto Gamma[W303], "
            "then beta2(N_W303)=101. The missing 10 classes relative to "
            "U~Gamma must be accounted for by the terminal complementary "
            "piece/link data; they cannot be discarded."
        )
    }
    Path("q6_track_b_terminal_link_h2_gate.json").write_text(
        json.dumps(cert, indent=2) + "\n", encoding="utf-8"
    )
    print("Q6 TRACK B TERMINAL-LINK H2 GATE: PASS")
    print("f(Γ)=(304,1152,960); β2(Γ)=111")
    print("frozen final vertex=32; Γ−32 has f=(303,1131,930)")
    print("rank_Q(∂2 Γ)=849; β1(Γ)=0; β2(Γ)=111")
    print("rank_Q(∂2 (Γ−32))=829; β1(Γ−32)=0; β2(Γ−32)=101")
    print("lk_Γ(32)=sd(K6): 21 vertices, 30 edges, β1=10")
    print("relative pair: dim C2=30, dim C1=21, rank ∂2=20")
    print("connecting map H2(Γ) -> H2(Γ,Γ−32) has rank 10")
    print("all 64 core links: β1=10; all 240 centre links: β1=1")
    print("all 303 global H1 gates and 2000 local link cuts: PASS")
    print("full and deleted H1 recomputed from exact rational ∂2 ranks")
    print("NECESSARY: terminal métro piece must carry β2=101;")
    print("the terminal complement/link must account for the 10 lost classes.")
    print("OPEN: geometric relative triangulation and literal star identities.")


if __name__ == "__main__":
    main()
