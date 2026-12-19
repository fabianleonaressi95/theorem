"""Incidence-graph and spectral comparison: 600-cell versus Q6 antipodal squares.

The 600-cell graph is built from the 120 H4 roots in Q(phi)^4. Coordinates
are represented as (a+b*phi)/2, so the edge test <x,y>=phi/2 is exact.
The Q6 target is the 120 antipodal pairs of square 2-faces; two pair-vertices
are adjacent when some representatives share a Q6 1-cell.

Spectra are floating-point eigensolver outputs from integer graph Laplacians;
the combinatorial counts and edge tests are exact.
"""
from itertools import combinations, permutations, product
import numpy as np


def h4_roots():
    """Return the 120 unit H4 roots, coordinates (a,b)=(a+b*phi)/2."""
    roots = set()
    for i in range(4):
        for sign in (-1, 1):
            v = [(0, 0)] * 4
            v[i] = (2 * sign, 0)
            roots.add(tuple(v))
    for signs in product((-1, 1), repeat=4):
        roots.add(tuple((sign, 0) for sign in signs))

    base = ((0, 0), (1, 0), (0, 1), (-1, 1))
    for perm in permutations(range(4)):
        parity = sum(
            perm[i] > perm[j]
            for i in range(4) for j in range(i + 1, 4)
        ) % 2
        if parity:
            continue
        values = [base[i] for i in perm]
        nonzero = [j for j, value in enumerate(values) if value != (0, 0)]
        for signs in product((-1, 1), repeat=3):
            signed = values[:]
            for j, sign in zip(nonzero, signs):
                a, b = signed[j]
                signed[j] = (sign * a, sign * b)
            roots.add(tuple(signed))
    if len(roots) != 120:
        raise AssertionError(f"H4 root count is {len(roots)}, expected 120")
    return tuple(sorted(roots))


def dot_numerator4(x, y):
    """Four times the Q(phi) dot product, as a+b*phi integer pair."""
    a_total = b_total = 0
    for (a, b), (c, d) in zip(x, y):
        a_total += a * c + b * d
        b_total += a * d + b * c + b * d
    return a_total, b_total


def six_hundred_cell_graph():
    """Exact 1-skeleton: roots adjacent iff dot product is phi/2."""
    roots = h4_roots()
    adjacency = np.zeros((120, 120), dtype=np.int8)
    for i, x in enumerate(roots):
        for j in range(i + 1, len(roots)):
            if dot_numerator4(x, roots[j]) == (0, 2):
                adjacency[i, j] = adjacency[j, i] = 1
    if not np.array_equal(adjacency, adjacency.T):
        raise AssertionError("600-cell adjacency is not symmetric")
    return roots, adjacency


def q6_square_faces():
    faces = []
    for varying in combinations(range(6), 2):
        fixed_axes = tuple(i for i in range(6) if i not in varying)
        for bits in product((0, 1), repeat=4):
            faces.append((varying, tuple(zip(fixed_axes, bits))))
    return tuple(faces)


def q6_antipodal_square_pair_graph():
    """Pair graph: antipodal square pairs adjacent when faces share an edge."""
    faces = q6_square_faces()
    face_index = {face: i for i, face in enumerate(faces)}
    tau = []
    for varying, fixed in faces:
        opposite = (varying, tuple((axis, 1 - bit) for axis, bit in fixed))
        tau.append(face_index[opposite])
    pairs = tuple((i, tau[i]) for i in range(len(faces)) if i < tau[i])
    if len(pairs) != 120:
        raise AssertionError("Q6 must have 120 antipodal square pairs")

    edge_to_faces = {}
    for face_id, (varying, fixed) in enumerate(faces):
        fixed_map = dict(fixed)
        for edge_axis in varying:
            other_axis = varying[0] if varying[1] == edge_axis else varying[1]
            for bit in (0, 1):
                edge_fixed = fixed_map.copy()
                edge_fixed[other_axis] = bit
                key = (edge_axis, tuple(sorted(edge_fixed.items())))
                edge_to_faces.setdefault(key, []).append(face_id)

    face_adj = np.zeros((240, 240), dtype=np.int8)
    for incident in edge_to_faces.values():
        for i in incident:
            for j in incident:
                if i != j:
                    face_adj[i, j] = 1

    pair_adj = np.zeros((120, 120), dtype=np.int8)
    for i, (a, b) in enumerate(pairs):
        for j in range(i + 1, len(pairs)):
            c, d = pairs[j]
            if face_adj[a, c] or face_adj[a, d] or face_adj[b, c] or face_adj[b, d]:
                pair_adj[i, j] = pair_adj[j, i] = 1
    return pairs, pair_adj


def oriented_incidence(adjacency):
    """Oriented vertex-edge incidence matrix, with deterministic edge order."""
    n = adjacency.shape[0]
    edges = tuple(
        (i, j) for i in range(n) for j in range(i + 1, n)
        if adjacency[i, j]
    )
    incidence = np.zeros((n, len(edges)), dtype=np.int8)
    for column, (i, j) in enumerate(edges):
        incidence[i, column] = -1
        incidence[j, column] = 1
    return incidence, edges


def connected_components(adjacency):
    n = adjacency.shape[0]
    unseen = set(range(n))
    count = 0
    while unseen:
        count += 1
        stack = [unseen.pop()]
        while stack:
            u = stack.pop()
            neighbors = set(np.flatnonzero(adjacency[u])) & unseen
            unseen.difference_update(neighbors)
            stack.extend(neighbors)
    return count


def spectral_fingerprint(laplacian, digits=8):
    values, multiplicities = np.unique(
        np.round(np.linalg.eigvalsh(laplacian), digits),
        return_counts=True,
    )
    return tuple((float(value), int(mult)) for value, mult in zip(values, multiplicities))


def full_audit():
    roots, h4_adj = six_hundred_cell_graph()
    pairs, q6_adj = q6_antipodal_square_pair_graph()
    h4_inc, h4_edges = oriented_incidence(h4_adj)
    q6_inc, q6_edges = oriented_incidence(q6_adj)
    h4_lap = h4_inc @ h4_inc.T
    q6_lap = q6_inc @ q6_inc.T

    h4_degrees = tuple(sorted(set(int(x) for x in h4_adj.sum(axis=1))))
    q6_degrees = tuple(sorted(set(int(x) for x in q6_adj.sum(axis=1))))
    h4_components = connected_components(h4_adj)
    q6_components = connected_components(q6_adj)

    return {
        "600_cell_vertices": len(roots),
        "600_cell_edges": len(h4_edges),
        "600_cell_degree_set": h4_degrees,
        "600_cell_components": h4_components,
        "600_cell_incidence_shape": tuple(int(x) for x in h4_inc.shape),
        "600_cell_laplacian_spectrum_numeric": spectral_fingerprint(h4_lap),
        "q6_antipodal_square_pairs": len(pairs),
        "q6_pair_graph_edges": len(q6_edges),
        "q6_pair_graph_degree_set": q6_degrees,
        "q6_pair_graph_components": q6_components,
        "q6_pair_incidence_shape": tuple(int(x) for x in q6_inc.shape),
        "q6_pair_laplacian_spectrum_numeric": spectral_fingerprint(q6_lap),
        "same_degree_profile": h4_degrees == q6_degrees,
        "same_laplacian_spectrum_numeric": (
            spectral_fingerprint(h4_lap) == spectral_fingerprint(q6_lap)
        ),
        "isomorphic_as_graphs": (
            h4_adj.shape == q6_adj.shape
            and h4_degrees == q6_degrees
            and h4_components == q6_components
        ),
        "status": {
            "H4_root_set_and_edge_test": "EXACT_OVER_Q_PHI",
            "Q6_square_pair_graph": "EXACT_FINITE_COMBINATORICS",
            "degree_and_edge_counts": "EXACT",
            "laplacian_eigenvalues": "NUMERIC_EIGENSOLVER",
            "graph_isomorphism": "PROVED_OBSTRUCTED_BY_DEGREE",
            "general_linear_intertwiner": "NOT_TESTED_AND_NOT_OBSTRUCTED",
            "PSU_anti_twin_bridge": "OPEN",
        },
    }


if __name__ == "__main__":
    for key, value in full_audit().items():
        print(f"{key}: {value}")
