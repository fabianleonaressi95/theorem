"""Exact finite audit for the Q3 panel graph and its W(D3) action in Q6.

Uses only the Python standard library. Coordinates are encoded by signs.
"""
from itertools import permutations, product


Q3_VERTICES = tuple(product((-1, 1), repeat=3))
Q3_EDGES = tuple(
    (v, tuple(-x if i == j else x for i, x in enumerate(v)))
    for v in Q3_VERTICES
    for j in range(3)
    if v[j] == -1
)


def wd3_elements():
    """Return all even signed permutations of three coordinates."""
    elements = []
    for perm in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            if signs[0] * signs[1] * signs[2] == 1:
                elements.append((perm, signs))
    return tuple(elements)


def act_wd3(element, vertex):
    perm, signs = element
    return tuple(signs[i] * vertex[perm[i]] for i in range(3))


def embed_q3(vertex):
    """Induced coordinate subcube Q3 -> Q6."""
    return tuple(vertex) + (1, 1, 1)


def act_embedded_wd3(element, vertex_q6):
    """W(D3) subgroup action inside W(D5), fixing Q6 coordinates 4,5,6."""
    return embed_q3(act_wd3(element, vertex_q6[:3]))


def hamming_distance(a, b):
    return sum(x != y for x, y in zip(a, b))


def audit():
    group = wd3_elements()
    images = {
        tuple(act_wd3(g, v) for v in Q3_VERTICES)
        for g in group
    }
    mapped_vertices = {
        act_wd3(g, v)
        for g in group
        for v in Q3_VERTICES
    }
    edge_preservation = all(
        hamming_distance(act_wd3(g, a), act_wd3(g, b)) == 1
        for g in group
        for a, b in Q3_EDGES
    )
    q6_preservation = all(
        act_embedded_wd3(g, embed_q3(v)) in
        tuple(embed_q3(w) for w in Q3_VERTICES)
        for g in group
        for v in Q3_VERTICES
    )
    return {
        "group_elements": len(group),
        "distinct_vertex_permutations": len(images),
        "q3_vertices": len(Q3_VERTICES),
        "q3_edges": len(Q3_EDGES),
        "vertex_action_transitive": len(mapped_vertices) == 8,
        "preserves_q3_edges": edge_preservation,
        "preserves_embedded_q3_in_q6": q6_preservation,
    }


if __name__ == "__main__":
    result = audit()
    print(result)
    if not all(
        result[key]
        for key in (
            "vertex_action_transitive",
            "preserves_q3_edges",
            "preserves_embedded_q3_in_q6",
        )
    ) or result["group_elements"] != 24 or result["distinct_vertex_permutations"] != 24:
        raise SystemExit("W(D3)-Q3 audit failed")
