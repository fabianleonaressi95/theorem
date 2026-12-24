"""Deterministic G2a graph-spine construction for the Q6 PL boundary atlas.

The dual graph of the join triangulation is the 516 x 516 toroidal grid.
After deleting the 258 selected tetrahedra, a deterministic BFS tree joins
all remaining tetrahedra. Boundary-face leaves and the 129 tube arcs produce
an embedded graph of cycle rank 129 in the G1 boundary.

This constructs a graph carrier and exact word read-back, NOT the final
pairwise-disjoint polygonal link.
"""
from collections import deque
from hashlib import sha256
import json

from scripts.audit_q6_handle_words_t168 import attaching_words

N = 516
REMOVED = frozenset((2 * k, 2 * k) for k in range(258))
N_BASE_TETS = N * N
N_REMAINING_TETS = N_BASE_TETS - len(REMOVED)
N_TUBES = 129


def dual_neighbors(node):
    i, j = node
    candidates = {
        ((i - 1) % N, j),
        ((i + 1) % N, j),
        (i, (j - 1) % N),
        (i, (j + 1) % N),
    }
    return tuple(sorted(x for x in candidates if x not in REMOVED))


def selected_ball_boundary_port(k):
    """Lexicographically first triangular face and its surviving neighbor."""
    i = j = 2 * k
    vertices = tuple(sorted((i, i + 1, N + j, N + j + 1)))
    faces = tuple(sorted(tuple(v for v in vertices if v != missing)
                         for missing in vertices))
    face = faces[0]
    missing = next(iter(set(vertices) - set(face)))
    if missing == i:
        adjacent = ((i + 1) % N, j)
    elif missing == i + 1:
        adjacent = ((i - 1) % N, j)
    elif missing == N + j:
        adjacent = (i, (j + 1) % N)
    elif missing == N + j + 1:
        adjacent = (i, (j - 1) % N)
    else:
        raise AssertionError("selected face has no unique omitted vertex")
    assert adjacent not in REMOVED
    return face, adjacent


def build_dual_bfs_tree():
    root = next((i, j) for i in range(N) for j in range(N)
                if (i, j) not in REMOVED)
    parent = {root: None}
    queue = deque([root])
    while queue:
        node = queue.popleft()
        for neighbor in dual_neighbors(node):
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)
    assert len(parent) == N_REMAINING_TETS
    return root, parent


def tree_path(parent, root, target):
    path = [target]
    while path[-1] != root:
        p = parent[path[-1]]
        assert p is not None
        path.append(p)
    path.reverse()
    return tuple(path)


def build_ports(parent, root):
    ports = []
    for k in range(258):
        face, adjacent_tet = selected_ball_boundary_port(k)
        ports.append({
            "ball": k,
            "face": face,
            "adjacent_tet": adjacent_tet,
            "tree_path": tree_path(parent, root, adjacent_tet),
        })
    return tuple(ports)


def tree_digest(parent):
    rows = []
    for node in sorted(parent):
        p = parent[node]
        rows.append(f"{node[0]},{node[1]}:{'' if p is None else f'{p[0]},{p[1]}'}")
    return sha256(("\n".join(rows) + "\n").encode()).hexdigest()


def expand_word(word, ports):
    """Return signed tube traversals; each traversal is a based graph cycle."""
    expanded = []
    for generator, sign in word:
        r = generator
        if sign == 1:
            start, end = ports[2 * r], ports[2 * r + 1]
        else:
            start, end = ports[2 * r + 1], ports[2 * r]
        expanded.append({
            "generator": r,
            "sign": sign,
            "outbound_tree": start["tree_path"],
            "start_face": start["face"],
            "tube": r,
            "end_face": end["face"],
            "return_tree_reversed": tuple(reversed(end["tree_path"])),
        })
    return tuple(expanded)


def audit():
    root, parent = build_dual_bfs_tree()
    ports = build_ports(parent, root)
    chords, words = attaching_words()
    assert len(chords) == N_TUBES and len(words) == 240
    assert len({p["face"] for p in ports}) == 258
    assert len({p["adjacent_tet"] for p in ports}) == 258

    for node, p in parent.items():
        if p is not None:
            assert node in dual_neighbors(p)

    tree_vertices = N_REMAINING_TETS + 258
    tree_edges = (N_REMAINING_TETS - 1) + 258
    assert tree_edges == tree_vertices - 1
    graph_edges = tree_edges + N_TUBES
    cycle_rank = graph_edges - tree_vertices + 1
    assert cycle_rank == 129

    expanded = tuple(expand_word(w, ports) for w in words)
    readback = tuple(tuple((x["generator"], x["sign"]) for x in row)
                     for row in expanded)
    assert readback == words

    return {
        "base_tetrahedra": N_BASE_TETS,
        "removed_tetrahedra": len(REMOVED),
        "remaining_dual_vertices": len(parent),
        "root_dual_vertex": root,
        "boundary_ports": len(ports),
        "dual_tree_edges": len(parent) - 1,
        "tree_plus_boundary_leaf_vertices": tree_vertices,
        "tree_plus_boundary_leaf_edges": tree_edges,
        "tube_edges": N_TUBES,
        "embedded_graph_cycle_rank": cycle_rank,
        "T168_words": len(words),
        "T168_word_readback": "PASS",
        "dual_tree_sha256": tree_digest(parent),
        "status": "GRAPH_SPINE_CONSTRUCTED; LINK_EMBEDDING_OPEN",
    }


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, indent=2))
