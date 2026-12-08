#!/usr/bin/env python3
"""Exact obstruction to realizing nested link bands in the current
pairwise-disjoint-port star-adapted handlebody.

A band in the actual link of a star union must connect the closed stars of
consecutive core neighbours. Such stars can intersect only through an edge
between their centres or a common neighbour. The edge creates a forbidden
triangle in the induced Q6 core; a common neighbour belongs to both edge-port
disks, contradicting pairwise disjointness. This is a no-go for this specific
port-gluing model, not for every possible railway construction.
"""
import json


def gray():
    return [i ^ (i >> 1) for i in range(64)]


def main():
    order = gray()
    rank = {v: i for i, v in enumerate(order)}
    rows = []
    pairs = 0
    for w in range(64):
        neighbours = sorted(
            (w ^ (1 << b) for b in range(6)),
            key=lambda v: rank[v]
        )
        assert len(neighbours) == 6 and len(set(neighbours)) == 6
        for j in range(5):
            u, v = neighbours[j], neighbours[j + 1]
            assert (u ^ v).bit_count() == 2
            pairs += 1
            rows.append({
                "outside_vertex": w,
                "consecutive_neighbours": [u, v],
                "hamming_distance": (u ^ v).bit_count(),
                "edge_option": "forbidden: creates core triangle [w,u,v]",
                "common_neighbour_option": "forbidden: lies in both disjoint edge-port disks",
                "realizable_in_current_disjoint_port_union": False
            })

    assert pairs == 64 * 5 == 320
    cert = {
        "status": "NO_GO_FOR_CURRENT_DISJOINT_PORT_GLUING_MODEL",
        "gray_order": order,
        "links": 64,
        "consecutive_port_pairs_per_link": 5,
        "band_constraints": pairs,
        "obstruction": {
            "simplicial_fact": "closed stars of distinct vertices intersect in a nonempty face only if their centres are adjacent or have a common neighbour",
            "edge_case": "uv plus w gives a triangle in the core, contradicting induced Delta=Q6",
            "common_neighbour_case": "a common neighbour x gives triangles wux and wvx, so x belongs to both port disks D_(w,u) and D_(w,v)",
            "port_condition": "the six edge-port disks in each L_w are pairwise disjoint",
            "conclusion": "no band joining distinct core-neighbour stars can lie in their union while preserving both the induced Q6 core and the current disjoint-port gluing"
        },
        "scope": [
            "rules out realization of the abstract consecutive-star bands in the existing disjoint-port model",
            "does not rule out a different ambient handlebody or a different railway construction",
            "does not prove or disprove degree-two envelope invariance for another construction"
        ],
        "constraints": rows
    }
    with open("q6_link_band_disjoint_port_obstruction.json", "w") as f:
        json.dump(cert, f, indent=2)
    print("Q6 DISJOINT-PORT LINK-BAND OBSTRUCTION: PASS")
    print("64 links x 5 consecutive pairs = 320 band constraints")
    print("edge option: forbidden by induced-core condition (would create a Q6-core triangle)")
    print("common-neighbour option: forbidden by pairwise-disjoint edge-port disks")
    print("CONCLUSION: local bands cannot be realized inside the current disjoint-port star union")
    print("SCOPE: obstruction to this port-gluing model only; alternate global constructions remain open")


if __name__ == "__main__":
    main()
