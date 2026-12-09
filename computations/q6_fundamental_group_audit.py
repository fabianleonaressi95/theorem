#!/usr/bin/env python3
"""Independent combinatorial audit of the cubical Q6 pi_1 presentation.

Model: the standard cubical 6-cube, vertices 0..63.
No third-party packages are required.

The script enumerates all 192 unoriented edges, constructs the 63-edge
spanning tree, labels the 129 non-tree edges, enumerates all 240 square
faces, builds each signed relator word, and checks incidence counts.

It does not attempt to decide whether an arbitrary finitely presented
group is trivial.  For the standard cubical 2-skeleton, triviality follows
from the separate topological proof in the accompanying research note.
"""
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

DIM = 6
NVERT = 1 << DIM


def bit(v: int, i: int) -> int:
    return (v >> i) & 1


def all_edges():
    """Canonical unoriented edges as (lower endpoint, coordinate)."""
    return [
        (v, i)
        for i in range(DIM)
        for v in range(NVERT)
        if bit(v, i) == 0
    ]


def parent(v: int) -> int:
    """Remove the highest nonzero bit; defined for v != 0."""
    if v == 0:
        raise ValueError("root has no parent")
    return v - (1 << (v.bit_length() - 1))


def tree_edges():
    """Return the spanning tree as canonical (lower endpoint, direction)."""
    result = set()
    for v in range(1, NVERT):
        p = parent(v)
        lo, hi = sorted((v, p))
        direction = (hi - lo).bit_length() - 1
        result.add((lo, direction))
    return result


def square_faces():
    """Return every square as (i, j, base), with i < j."""
    return [
        (i, j, v)
        for i, j in combinations(range(DIM), 2)
        for v in range(NVERT)
        if bit(v, i) == 0 and bit(v, j) == 0
    ]


def edge_key(u: int, v: int):
    """Canonical edge key (lower endpoint, coordinate direction)."""
    if u == v:
        raise ValueError("edge endpoints must differ")
    lo, hi = sorted((u, v))
    delta = hi - lo
    if delta & (delta - 1):
        raise ValueError(f"{u} and {v} do not differ in one coordinate")
    direction = delta.bit_length() - 1
    if bit(lo, direction) != 0:
        raise AssertionError("canonical lower endpoint has direction bit set")
    return lo, direction


def build_presentation_data():
    edges = all_edges()
    tree = tree_edges()
    non_tree = [edge for edge in edges if edge not in tree]
    generator_index = {edge: k + 1 for k, edge in enumerate(non_tree)}

    def edge_word(u: int, v: int):
        key = edge_key(u, v)
        if key in tree:
            return 0
        if key not in generator_index:
            raise AssertionError(f"edge absent from tree/non-tree partition: {key}")
        gen = generator_index[key]
        return gen if u < v else -gen

    faces = square_faces()
    relators = []
    edge_square_incidence = Counter()
    vertex_square_incidence = Counter()

    for i, j, base in faces:
        a = base
        b = base + (1 << i)
        c = base + (1 << i) + (1 << j)
        d = base + (1 << j)
        boundary = ((a, b), (b, c), (c, d), (d, a))

        word = []
        for u, v in boundary:
            edge_square_incidence[edge_key(u, v)] += 1
            vertex_square_incidence[u] += 1
            signed_gen = edge_word(u, v)
            if signed_gen:
                word.append(signed_gen)

        relators.append({"face": [i, j, base], "word": word})

    expected_edges = DIM * (1 << (DIM - 1))
    expected_tree_edges = NVERT - 1
    expected_generators = expected_edges - expected_tree_edges
    expected_faces = (DIM * (DIM - 1) // 2) * (1 << (DIM - 2))

    assert len(edges) == expected_edges == 192
    assert len(tree) == expected_tree_edges == 63
    assert len(non_tree) == expected_generators == 129
    assert len(faces) == expected_faces == 240
    assert len(set(faces)) == len(faces)

    # Every edge in a d-cube belongs to d-1 square faces.
    assert set(edge_square_incidence) == set(edges)
    assert set(edge_square_incidence.values()) == {DIM - 1}

    # Every vertex belongs to binomial(d,2) square faces.
    assert set(vertex_square_incidence) == {
        DIM * (DIM - 1) // 2
    }

    # The parent edges connect every non-root vertex to a lower integer.
    # Following parents must terminate at root 0.
    for start in range(1, NVERT):
        current = start
        seen = set()
        while current != 0:
            assert current not in seen, "cycle detected in parent relation"
            seen.add(current)
            current = parent(current)

    return {
        "dimension": DIM,
        "vertices": NVERT,
        "edges": len(edges),
        "tree_edges": len(tree),
        "non_tree_generators": len(non_tree),
        "square_faces": len(faces),
        "edge_square_incidence_per_edge": DIM - 1,
        "square_vertex_incidence_per_vertex": DIM * (DIM - 1) // 2,
        "generator_order": [
            {
                "generator": generator_index[edge],
                "lower_endpoint": edge[0],
                "direction": edge[1],
            }
            for edge in non_tree
        ],
        "relators": relators,
    }


def main():
    data = build_presentation_data()
    summary = {
        key: value
        for key, value in data.items()
        if key not in {"generator_order", "relators"}
    }

    print("Q6 cubical 2-skeleton: independent Python audit")
    for key, value in summary.items():
        print(f"{key}: {value}")
    print(f"generator_order_entries: {len(data['generator_order'])}")
    print(f"relator_entries: {len(data['relators'])}")
    print("All combinatorial assertions passed.")

    output = Path("q6_fundamental_group_presentation.json")
    output.write_text(
        json.dumps(data, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(f"wrote: {output.resolve()}")


if __name__ == "__main__":
    main()
