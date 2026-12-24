"""T370: explicit integral basis and Singer matrix for ker(H1(Q6-state graph)->H1(Heawood)).

The source is the 63-vertex, 168-edge expanded Fano-incidence graph of T369.
The target is the 14-vertex, 21-edge Heawood graph.

A spanning tree of the Heawood graph is lifted through the section p -> (p,0).
The remaining 49 Q6-state vertices are attached as leaves. This makes the
source tree an extension of the lifted target tree. Consequently, the 106
fundamental source cycles split into 8 lifted Heawood cycles and 98 explicit
kernel cycles. The latter form a Z-basis, not merely a Q-basis.

The Singer action on the 98-cycle basis is computed integrally.
This remains a graph-incidence construction, not a cubical 2-chain map.
"""
from __future__ import annotations

import json

from q6_singer_fano_incidence_expansion import (
    source_data, target_data, section_edge_target_to_source,
    singer_source_vertex, singer_target_vertex, edge_action_permutation,
    exact_rank,
)


def spanning_tree(vertices, edges):
    """Deterministic Kruskal tree; returns selected edge indices."""
    index = {v: i for i, v in enumerate(vertices)}
    parent = list(range(len(vertices)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    chosen = []
    for j, (u, v) in enumerate(edges):
        a, b = find(index[u]), find(index[v])
        if a != b:
            parent[a] = b
            chosen.append(j)
    if len(chosen) != len(vertices) - 1:
        raise ValueError("graph is disconnected")
    return tuple(chosen)


def tree_path_chain(vertices, edges, tree_edge_indices, start, end):
    """Oriented edge-chain of the unique tree path, with boundary end-start."""
    adjacency = {v: [] for v in vertices}
    for j in tree_edge_indices:
        u, v = edges[j]  # all graph edges are oriented line -> point/state
        adjacency[u].append((v, j, 1))
        adjacency[v].append((u, j, -1))
    queue = [start]
    previous = {start: None}
    for node in queue:
        if node == end:
            break
        for nxt, edge_index, sign in adjacency[node]:
            if nxt not in previous:
                previous[nxt] = (node, edge_index, sign)
                queue.append(nxt)
    if end not in previous:
        raise ValueError("tree path not found")
    chain = [0] * len(edges)
    node = end
    while node != start:
        prev, edge_index, sign = previous[node]
        # previous[node] stores the traversal sign prev -> node.
        chain[edge_index] += sign
        node = prev
    return chain


def fundamental_cycle(vertices, edges, tree_edges, chord_index):
    """Chord plus tree path from its head back to its tail."""
    tail, head = edges[chord_index]
    cycle = [0] * len(edges)
    cycle[chord_index] = 1
    path = tree_path_chain(vertices, edges, tree_edges, head, tail)
    return [cycle[i] + path[i] for i in range(len(edges))]


def apply_edge_permutation(chain, permutation):
    out = [0] * len(chain)
    for old, new in enumerate(permutation):
        out[new] += chain[old]
    return out


def map_source_chain_to_target(chain, source_edges, target_edges):
    target_index = {e: i for i, e in enumerate(target_edges)}
    out = [0] * len(target_edges)
    for j, coefficient in enumerate(chain):
        if coefficient:
            line_node, state_node = source_edges[j]
            point = state_node[1][0] ^ state_node[1][1]
            target_edge = (line_node, ("P", point))
            out[target_index[target_edge]] += coefficient
    return out


def lift_target_chain_to_source(chain, target_edges, source_edges):
    source_index = {e: i for i, e in enumerate(source_edges)}
    out = [0] * len(source_edges)
    for j, coefficient in enumerate(chain):
        if coefficient:
            line_node, point_node = target_edges[j]
            source_edge = (line_node, ("Q", (point_node[1], 0)))
            out[source_index[source_edge]] += coefficient
    return out


def sparse_vector(vector, labels):
    return [
        {"edge": labels[i], "coefficient": value}
        for i, value in enumerate(vector) if value
    ]


def matrix_multiply(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def matrix_power(a, n):
    out = identity(len(a))
    for _ in range(n):
        out = matrix_multiply(out, a)
    return out


def audit():
    sv, se, _, states = source_data()
    tv, te, _, = target_data()
    source_index = {v: i for i, v in enumerate(sv)}
    target_index = {v: i for i, v in enumerate(tv)}
    source_edge_index = {e: i for i, e in enumerate(se)}
    target_edge_index = {e: i for i, e in enumerate(te)}

    # Fix a target spanning tree, and lift it exactly through the section.
    target_tree = spanning_tree(tv, te)
    section_edges = section_edge_target_to_source(te)
    lifted_target_tree = tuple(source_edge_index[section_edges[j]]
                               for j in target_tree)

    # Attach each of the 49 non-section Q6 state vertices by one edge.
    selected_states = {(p, 0) for p in range(1, 8)}
    source_tree_list = list(lifted_target_tree)
    for state in states:
        if state in selected_states:
            continue
        qnode = ("Q", state)
        candidate = next(j for j, (line_node, state_node) in enumerate(se)
                         if state_node == qnode)
        source_tree_list.append(candidate)
    source_tree = tuple(source_tree_list)

    source_tree_set = set(source_tree)
    target_tree_set = set(target_tree)
    source_chords = tuple(j for j in range(len(se)) if j not in source_tree_set)
    target_chords = tuple(j for j in range(len(te)) if j not in target_tree_set)
    section_chord_source_indices = tuple(
        source_edge_index[section_edges[j]] for j in target_chords
    )
    section_chord_set = set(section_chord_source_indices)
    extra_chords = tuple(j for j in source_chords
                         if j not in section_chord_set)

    if len(target_tree) != 13 or len(source_tree) != 62:
        raise AssertionError("unexpected spanning-tree size")
    if len(target_chords) != 8 or len(source_chords) != 106:
        raise AssertionError("unexpected cycle rank")
    if len(extra_chords) != 98:
        raise AssertionError("kernel chord count is not 98")

    source_cycles = {
        j: fundamental_cycle(sv, se, source_tree, j) for j in source_chords
    }
    target_cycles = {
        j: fundamental_cycle(tv, te, target_tree, j) for j in target_chords
    }

    # The 98 kernel vectors are z_j - G(F(z_j)); their extra-chord
    # coordinates are the 98x98 identity, proving an integral basis.
    kernel_cycles = []
    for chord in extra_chords:
        source_cycle = source_cycles[chord]
        image_cycle = map_source_chain_to_target(source_cycle, se, te)
        target_coordinates = [image_cycle[j] for j in target_chords]
        lifted_image = [0] * len(se)
        for coordinate, target_chord in zip(target_coordinates, target_chords):
            if coordinate:
                lifted_image = [
                    lifted_image[k] + coordinate *
                    lift_target_chain_to_source(target_cycles[target_chord], te, se)[k]
                    for k in range(len(se))
                ]
        kernel_cycles.append([
            source_cycle[k] - lifted_image[k] for k in range(len(se))
        ])

    # Check every kernel cycle is closed and maps to zero as an integral chain.
    def boundary_of_chain(vertices, edges, chain):
        index = {v: i for i, v in enumerate(vertices)}
        boundary = [0] * len(vertices)
        for j, coefficient in enumerate(chain):
            u, v = edges[j]
            boundary[index[u]] -= coefficient
            boundary[index[v]] += coefficient
        return boundary

    kernel_closed = all(
        not any(boundary_of_chain(sv, se, z)) for z in kernel_cycles
    )
    kernel_maps_zero = all(
        not any(map_source_chain_to_target(z, se, te)) for z in kernel_cycles
    )
    kernel_chord_identity = all(
        [z[j] for j in extra_chords] ==
        [int(i == col) for i in range(len(extra_chords))]
        for col, z in enumerate(kernel_cycles)
    )

    # Singer acts on edges; express each transformed kernel cycle in the
    # kernel basis by reading its coefficients on the 98 extra chords.
    singer_edge_perm = edge_action_permutation(se, singer_source_vertex)
    singer_matrix = [[0] * len(kernel_cycles) for _ in kernel_cycles]
    singer_reconstruction = True
    for col, cycle in enumerate(kernel_cycles):
        moved = apply_edge_permutation(cycle, singer_edge_perm)
        coordinates = [moved[j] for j in extra_chords]
        for row, value in enumerate(coordinates):
            singer_matrix[row][col] = value
        reconstructed = [
            sum(coordinates[j] * kernel_cycles[j][k]
                for j in range(len(kernel_cycles)))
            for k in range(len(se))
        ]
        if reconstructed != moved:
            singer_reconstruction = False

    singer_order_7 = matrix_power(singer_matrix, 7) == identity(98)
    singer_trace = [98]
    current = identity(98)
    for _ in range(1, 7):
        current = matrix_multiply(current, singer_matrix)
        singer_trace.append(sum(current[i][i] for i in range(98)))

    # Verify the source cycle basis and the split decomposition integrally.
    source_basis_chord_identity = all(
        [source_cycles[chord][j] for j in source_chords] ==
        [int(i == col) for i in range(len(source_chords))]
        for col, chord in enumerate(source_chords)
    )
    target_basis_chord_identity = all(
        [target_cycles[chord][j] for j in target_chords] ==
        [int(i == col) for i in range(len(target_chords))]
        for col, chord in enumerate(target_chords)
    )

    return {
        "source_tree_edges": len(source_tree),
        "target_tree_edges": len(target_tree),
        "source_fundamental_cycle_count": len(source_chords),
        "target_fundamental_cycle_count": len(target_chords),
        "kernel_cycle_count": len(kernel_cycles),
        "source_cycle_basis_integral_identity": source_basis_chord_identity,
        "target_cycle_basis_integral_identity": target_basis_chord_identity,
        "kernel_cycles_closed": kernel_closed,
        "kernel_cycles_map_to_zero": kernel_maps_zero,
        "kernel_basis_extra_chord_block_is_identity": kernel_chord_identity,
        "kernel_basis_is_integral_Z_basis": (
            kernel_closed and kernel_maps_zero and kernel_chord_identity
        ),
        "kernel_basis_sparse": [
            sparse_vector(z, se) for z in kernel_cycles
        ],
        "kernel_extra_chords": [se[j] for j in extra_chords],
        "singer_matrix_on_kernel_H1": singer_matrix,
        "singer_matrix_reconstructs_all_moved_cycles": singer_reconstruction,
        "singer_matrix_order_7": singer_order_7,
        "singer_kernel_character": singer_trace,
        "expected_singer_kernel_character": [98, 0, 0, 0, 0, 0, 0],
        "scope": (
            "integral H1 kernel of the graph-level Q6-state expansion -> "
            "Heawood graph; not cubical H2 or a Hodge-Laplacian intertwiner"
        ),
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
