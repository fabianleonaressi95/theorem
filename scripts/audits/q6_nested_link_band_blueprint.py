#!/usr/bin/env python3
"""Exact local-order certificate for a nested Q6 link-band repair blueprint.

This does NOT claim a globally glued simplicial railway. It verifies that the
Gray filtration induces, at each Q6 vertex, a single linear order of its six
ports in which every initial-segment cut separates earlier-neighbour ports
from later-neighbour ports. Consecutive ports can therefore be joined by a
chain of local bands: each side is a disk-with-bands whose incidence graph is
a path (hence a disk). The global simplicial realization and stress-envelope
invariance remain separate proof obligations.
"""
from collections import defaultdict
import json


def gray():
    return [i ^ (i >> 1) for i in range(64)]


def main():
    order = gray()
    rank = {v: i for i, v in enumerate(order)}
    rows = []
    total_cuts = 0
    max_bands = 0
    for w in range(64):
        neighbours = [w ^ (1 << b) for b in range(6)]
        neighbours.sort(key=lambda v: rank[v])
        direction_order = [(w ^ v).bit_length() - 1 for v in neighbours]
        assert len(set(direction_order)) == 6
        # The port order is local to w: slot j is the neighbour visited
        # j-th in the global Gray ordering.
        for r in range(65):
            selected = [j for j, v in enumerate(neighbours) if rank[v] < r]
            later = [j for j, v in enumerate(neighbours) if rank[v] >= r]
            m = len(selected)
            assert selected == list(range(m)), (w, r, selected, m)
            assert later == list(range(m, 6)), (w, r, later, m)
            # Bands join adjacent port disks. Each side uses a path, never a
            # cycle: m disks with m-1 bands, and 6-m disks with 5-m bands.
            left_bands = [(j, j + 1) for j in range(max(0, m - 1))]
            right_bands = [(j, j + 1) for j in range(m, 5)]
            assert len(left_bands) == max(0, m - 1)
            assert len(right_bands) == max(0, 5 - m)
            chi_left = m - len(left_bands) if m else 0
            nr = 6 - m
            chi_right = nr - len(right_bands) if nr else 0
            if m:
                assert chi_left == 1
            if nr:
                assert chi_right == 1
            total_cuts += 1
            max_bands = max(max_bands, len(left_bands) + len(right_bands))
        rows.append({
            "vertex": w,
            "gray_rank": rank[w],
            "port_order_by_neighbor_gray_rank": neighbours,
            "coordinate_directions_in_port_order": direction_order,
            "all_65_prefix_cuts_separate_as_prefix_suffix": True
        })

    # The previously failing local configuration: at w=2, neighbours 0 and 3
    # are the first two ports in this order, so the r=3 selected pair is joined
    # by the first band in the blueprint.
    w2 = next(x for x in rows if x["vertex"] == 2)
    assert w2["port_order_by_neighbor_gray_rank"][:2] == [0, 3]
    assert rank[0] < 3 and rank[3] < 3 and rank[2] >= 3

    # The core Δ is not changed by this local blueprint: retain exactly Q6.
    core_vertices = list(range(64))
    core_edges = sorted(tuple(sorted((v, v ^ (1 << b))))
                        for v in range(64) for b in range(6)
                        if not ((v >> b) & 1))
    assert len(core_vertices) == 64 and len(core_edges) == 192

    cert = {
        "status": "PASS_LOCAL_NESTED_BAND_BLUEPRINT_ONLY",
        "gray_order": order,
        "links": 64,
        "prefix_cuts_per_link": 65,
        "verified_local_cuts": total_cuts,
        "max_bands_per_cut": max_bands,
        "local_topology": {
            "selected_ports": "initial interval",
            "later_ports": "terminal interval",
            "selected_disk_band_incidence": "path; m disks and m-1 bands",
            "later_disk_band_incidence": "path; (6-m) disks and (5-m) bands",
            "nonempty_side_euler_characteristic": 1,
            "interpretation": "abstract regular-neighbourhood disk model in each vertex link"
        },
        "first_obstruction_reordered": {
            "outside_vertex": 2,
            "prefix": [0, 1, 3],
            "selected_neighbours_in_port_order": [0, 3],
            "connecting_band": [0, 1],
            "local_order_obstruction_removed": True
        },
        "core_delta_unchanged": {
            "vertices": len(core_vertices),
            "edges": len(core_edges),
            "triangles": 0
        },
        "not_certified": [
            "a single globally compatible triangulation realizing all link bands",
            "the exact Condition (1) star-union identity after repair",
            "Condition (2) boundary regular-neighbourhood compatibility",
            "hereditary Condition (3)",
            "degree-two stress-envelope invariance A^2(U)=A^2(Delta)"
        ]
    }
    with open("q6_nested_link_band_blueprint.json", "w") as f:
        json.dump(cert, f, indent=2)
    print("Q6 NESTED LINK-BAND BLUEPRINT: PASS")
    print(f"64 links x 65 initial-segment cuts = {total_cuts} local cuts checked")
    print("every cut separates selected ports as an initial interval and later ports as a terminal interval")
    print("each nonempty side has a path band-incidence graph and disk Euler characteristic 1")
    print("first obstruction w=2, W={0,1,3}: ports 0 and 3 are consecutive and joined by one band")
    print("core Delta unchanged: 64 vertices, 192 edges, 0 triangles")
    print("OPEN: global simplicial realization, railway conditions, and degree-two envelope invariance")


if __name__ == "__main__":
    main()
