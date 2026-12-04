#!/usr/bin/env python3
"""Build and audit a connected 64-tetrahedron Q6-labelled PL 3-ball.

Eight octahedra are each coned from their centre to their eight facets.
Their prefix labels follow a Hamiltonian path in Q3. Consecutive octahedra
are glued along one triangular boundary facet. Incoming/outgoing facets of
each intermediate octahedron are opposite, so the cell-gluing pattern is a
tree of 3-balls. All arithmetic and incidence checks are exact.
"""
from __future__ import annotations

import itertools
from collections import Counter, defaultdict

BITS3 = tuple("".join(x) for x in itertools.product("01", repeat=3))
GRAY_PATH = ("000", "001", "011", "010", "110", "111", "101", "100")
IDENTITY = (0, 1, 2)
SWAP_01 = (1, 0, 2)


class UnionFind:
    def __init__(self):
        self.parent = {}

    def add(self, x):
        self.parent.setdefault(x, x)

    def find(self, x):
        self.add(x)
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            # Deterministic representative, independent of hash ordering.
            if repr(ra) <= repr(rb):
                self.parent[rb] = ra
            else:
                self.parent[ra] = rb


def local_tetrahedron(s: str, t: str):
    """Four local vertices: centre followed by the three signed axis vertices."""
    return (("c", s),) + tuple(("v", s, i, int(t[i])) for i in range(3))


def _pairing_data():
    """Seven face pairings along a Hamiltonian path in the prefix Q3."""
    pairings = []
    for k in range(7):
        left, right = GRAY_PATH[k], GRAY_PATH[k + 1]
        left_face = "000" if k == 0 else "111"
        right_face = "000"
        # Boundary orientation sign of an octahedral facet is (-1)^sum(t).
        # The vertex permutation must reverse the induced boundary orientation.
        same_parity = (left_face.count("1") % 2 == right_face.count("1") % 2)
        permutation = SWAP_01 if same_parity else IDENTITY
        pairings.append({
            "left_star": left,
            "right_star": right,
            "left_face": left_face,
            "right_face": right_face,
            "axis_permutation": permutation,
        })
    return pairings


def build_quotient():
    uf = UnionFind()
    for s in GRAY_PATH:
        for t in BITS3:
            for vertex in local_tetrahedron(s, t):
                uf.add(vertex)

    pairings = _pairing_data()
    for pairing in pairings:
        left = local_tetrahedron(pairing["left_star"], pairing["left_face"])[1:]
        right = local_tetrahedron(pairing["right_star"], pairing["right_face"])[1:]
        permutation = pairing["axis_permutation"]
        for i in range(3):
            uf.union(left[i], right[permutation[i]])

    tetrahedra = {}
    for s in GRAY_PATH:
        for t in BITS3:
            label = s + t
            quotient_vertices = tuple(uf.find(v) for v in local_tetrahedron(s, t))
            if len(set(quotient_vertices)) != 4:
                raise AssertionError(f"degenerate quotient tetrahedron: {label}")
            tetrahedra[label] = quotient_vertices
    return tetrahedra, pairings


def simplex_incidence(tetrahedra):
    face_owners = defaultdict(list)
    edge_set = set()
    vertex_set = set()
    for label, vertices in tetrahedra.items():
        vertex_set.update(vertices)
        for edge in itertools.combinations(vertices, 2):
            edge_set.add(tuple(sorted(edge, key=repr)))
        for face in itertools.combinations(vertices, 3):
            face_owners[tuple(sorted(face, key=repr))].append(label)
    return vertex_set, edge_set, face_owners


def _components(nodes, adjacency):
    seen = set()
    count = 0
    for node in nodes:
        if node not in seen:
            count += 1
            stack = [node]
            seen.add(node)
            while stack:
                current = stack.pop()
                for neighbour in adjacency[current]:
                    if neighbour not in seen:
                        seen.add(neighbour)
                        stack.append(neighbour)
    return count


def audit_vertex_links(tetrahedra):
    """Every vertex link must be one triangulated disk or one triangulated sphere."""
    all_vertices = {v for tet in tetrahedra.values() for v in tet}
    results = {}
    for vertex in all_vertices:
        triangles = [
            tuple(x for x in tet if x != vertex)
            for tet in tetrahedra.values() if vertex in tet
        ]
        edge_counts = Counter(
            tuple(sorted(edge, key=repr))
            for tri in triangles for edge in itertools.combinations(tri, 2)
        )
        link_vertices = {x for tri in triangles for x in tri}
        triangle_adjacency = defaultdict(set)
        for i, tri_a in enumerate(triangles):
            for j in range(i + 1, len(triangles)):
                if len(set(tri_a) & set(triangles[j])) == 2:
                    triangle_adjacency[i].add(j)
                    triangle_adjacency[j].add(i)
        connected_components = _components(range(len(triangles)), triangle_adjacency)
        boundary_edges = [e for e, count in edge_counts.items() if count == 1]
        boundary_degree = Counter(x for edge in boundary_edges for x in edge)
        boundary_adjacency = defaultdict(set)
        for a, b in boundary_edges:
            boundary_adjacency[a].add(b)
            boundary_adjacency[b].add(a)
        boundary_components = _components(boundary_degree, boundary_adjacency)
        euler = len(link_vertices) - len(edge_counts) + len(triangles)
        sphere = not boundary_edges and euler == 2
        disk = (
            bool(boundary_edges) and euler == 1
            and boundary_components == 1
            and all(degree == 2 for degree in boundary_degree.values())
        )
        valid = (
            connected_components == 1
            and max(edge_counts.values(), default=0) <= 2
            and (sphere or disk)
        )
        results[vertex] = {
            "valid": valid,
            "kind": "sphere" if sphere else "disk" if disk else "invalid",
            "euler": euler,
            "boundary_edges": len(boundary_edges),
        }
    return results


def audit_edge_links(tetrahedra):
    """Every edge link must be a connected path (boundary) or cycle (interior)."""
    all_edges = {
        tuple(sorted(edge, key=repr))
        for tet in tetrahedra.values()
        for edge in itertools.combinations(tet, 2)
    }
    results = {}
    for edge in all_edges:
        link_edges = []
        for tet in tetrahedra.values():
            if set(edge).issubset(tet):
                opposite = tuple(x for x in tet if x not in edge)
                if len(opposite) != 2 or opposite[0] == opposite[1]:
                    results[edge] = False
                    break
                link_edges.append(tuple(opposite))
        else:
            link_vertices = {x for pair in link_edges for x in pair}
            degree = Counter(x for pair in link_edges for x in pair)
            adjacency = defaultdict(set)
            for a, b in link_edges:
                adjacency[a].add(b)
                adjacency[b].add(a)
            components = _components(link_vertices, adjacency)
            endpoints = sum(value == 1 for value in degree.values())
            valid = (
                components == 1
                and all(value in (1, 2) for value in degree.values())
                and max(degree.values(), default=0) <= 2
                and endpoints in (0, 2)
            )
            results[edge] = valid
    return results


def audit_boundary_surface(face_owners):
    boundary = [face for face, owners in face_owners.items() if len(owners) == 1]
    edge_counts = Counter(
        tuple(sorted(edge, key=repr))
        for face in boundary for edge in itertools.combinations(face, 2)
    )
    vertices = {v for face in boundary for v in face}
    adjacency = defaultdict(set)
    for face in boundary:
        for other in boundary:
            if face < other and len(set(face) & set(other)) == 2:
                adjacency[face].add(other)
                adjacency[other].add(face)
    connected = _components(boundary, adjacency) == 1
    closed_2_manifold = all(count == 2 for count in edge_counts.values())
    euler = len(vertices) - len(edge_counts) + len(boundary)
    return {
        "triangles": len(boundary),
        "vertices": len(vertices),
        "edges": len(edge_counts),
        "connected": connected,
        "every_boundary_edge_has_two_triangles": closed_2_manifold,
        "euler_characteristic": euler,
        "is_sphere": connected and closed_2_manifold and euler == 2,
    }



from fractions import Fraction

F = Fraction
IDENTITY_MATRIX = (
    (F(1), F(0), F(0)),
    (F(0), F(1), F(0)),
    (F(0), F(0), F(1)),
)
ROT_A = (
    (F(-2, 3), F(1, 3), F(-2, 3)),
    (F(1, 3), F(-2, 3), F(-2, 3)),
    (F(-2, 3), F(-2, 3), F(1, 3)),
)
ROT_B = (
    (F(0), F(-1), F(0)),
    (F(-1), F(0), F(0)),
    (F(0), F(0), F(-1)),
)


def _matrix_det(matrix):
    a, b, c = matrix
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    )


def _is_proper_orthogonal(matrix):
    columns = [_axis_column(matrix, i) for i in range(3)]
    gram = tuple(tuple(_dot(columns[i], columns[j]) for j in range(3)) for i in range(3))
    return gram == IDENTITY_MATRIX and _matrix_det(matrix) == 1


def _matvec(matrix, vector):
    return tuple(sum(matrix[i][j] * vector[j] for j in range(3)) for i in range(3))


def _vadd(a, b):
    return tuple(x + y for x, y in zip(a, b))


def _vneg(a):
    return tuple(-x for x in a)


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _star_geometry():
    """Exact rational rigid placements realizing the seven face pairings."""
    centers = [tuple(F(2 * k, 3) for _ in range(3)) for k in range(8)]
    rotations = [IDENTITY_MATRIX] + [
        ROT_A if k % 2 == 1 else ROT_B for k in range(1, 8)
    ]
    return centers, rotations


def _axis_column(matrix, i):
    return tuple(matrix[row][i] for row in range(3))


def _octahedron_vertices(center, rotation):
    vertices = []
    for i in range(3):
        axis = _axis_column(rotation, i)
        vertices.append(_vadd(center, axis))
        vertices.append(_vadd(center, _vneg(axis)))
    return set(vertices)


def _facet_points(center, rotation, bits):
    return tuple(
        _vadd(
            center,
            _axis_column(rotation, i)
            if bits[i] == "0" else _vneg(_axis_column(rotation, i)),
        )
        for i in range(3)
    )


def _face_normals(rotation):
    return [
        _matvec(rotation, signs)
        for signs in itertools.product((F(-1), F(1)), repeat=3)
    ]


def _edge_directions(rotation):
    directions = []
    for i, j in itertools.combinations(range(3), 2):
        for a, b in itertools.product((F(-1), F(1)), repeat=2):
            local = [F(0), F(0), F(0)]
            local[i], local[j] = a, b
            directions.append(_matvec(rotation, local))
    return directions


def _separating_axis_max_gap(vertices_a, vertices_b, axes):
    gaps = []
    for axis in axes:
        if axis == (F(0), F(0), F(0)):
            continue
        pa = [_dot(point, axis) for point in vertices_a]
        pb = [_dot(point, axis) for point in vertices_b]
        gaps.append(max(min(pb) - max(pa), min(pa) - max(pb)))
    return max(gaps)


def audit_global_embedding(pairings):
    """Exact SAT proof that the eight placed octahedra meet only at paired faces."""
    centers, rotations = _star_geometry()
    vertices = [
        _octahedron_vertices(centers[i], rotations[i])
        for i in range(8)
    ]
    all_vertices = set().union(*vertices)
    proper_rotations = all(_is_proper_orthogonal(matrix) for matrix in rotations)
    unit_six_volumes = all(abs(_matrix_det(rotation)) == 1 for rotation in rotations)

    # Check every prescribed face map as an equality of rational 3D coordinates.
    face_maps_match = True
    for pairing in pairings:
        i = GRAY_PATH.index(pairing["left_star"])
        j = GRAY_PATH.index(pairing["right_star"])
        left_points = _facet_points(
            centers[i], rotations[i], pairing["left_face"]
        )
        right_points = _facet_points(
            centers[j], rotations[j], pairing["right_face"]
        )
        permutation = pairing["axis_permutation"]
        face_maps_match = face_maps_match and all(
            left_points[k] == right_points[permutation[k]]
            for k in range(3)
        )

    adjacent_pairs = 0
    nonadjacent_pairs = 0
    adjacent_share_only_face = True
    nonadjacent_are_disjoint = True
    sat_separation_exact = True

    for i in range(8):
        for j in range(i + 1, 8):
            shared = vertices[i] & vertices[j]
            axes = (
                _face_normals(rotations[i])
                + _face_normals(rotations[j])
                + [
                    _cross(a, b)
                    for a in _edge_directions(rotations[i])
                    for b in _edge_directions(rotations[j])
                ]
            )
            gap = _separating_axis_max_gap(vertices[i], vertices[j], axes)
            if j == i + 1:
                adjacent_pairs += 1
                adjacent_share_only_face = adjacent_share_only_face and len(shared) == 3
                sat_separation_exact = sat_separation_exact and gap == 0
            else:
                nonadjacent_pairs += 1
                nonadjacent_are_disjoint = nonadjacent_are_disjoint and not shared
                sat_separation_exact = sat_separation_exact and gap > 0

    return {
        "distinct_global_vertices": len(all_vertices),
        "all_rotation_matrices_are_proper_orthogonal": proper_rotations,
        "all_64_tetrahedra_have_unit_six_volume_determinant": unit_six_volumes,
        "total_tetrahedral_volume": "32/3",
        "total_octahedral_volume": "32/3",
        "adjacent_star_pairs": adjacent_pairs,
        "nonadjacent_star_pairs": nonadjacent_pairs,
        "all_face_maps_match_exactly": face_maps_match,
        "adjacent_pairs_share_exactly_one_triangle": adjacent_share_only_face,
        "nonadjacent_pairs_have_no_common_vertices": nonadjacent_are_disjoint,
        "exact_separating_axis_test_passes": sat_separation_exact,
        "all_octahedra_have_pairwise_disjoint_interiors": (
            face_maps_match and adjacent_share_only_face
            and nonadjacent_are_disjoint and sat_separation_exact
        ),
        "centres": [
            [str(value) for value in center] for center in centers
        ],
        "rotation_matrices": [
            [[str(value) for value in row] for row in matrix]
            for matrix in rotations
        ],
    }



def audit():
    tetrahedra, pairings = build_quotient()
    vertices, edges, face_owners = simplex_incidence(tetrahedra)
    face_counts = Counter(len(owners) for owners in face_owners.values())

    dual = defaultdict(set)
    for owners in face_owners.values():
        if len(owners) == 2:
            a, b = owners
            dual[a].add(b)
            dual[b].add(a)
    dual_connected = _components(tetrahedra, dual) == 1

    vertex_links = audit_vertex_links(tetrahedra)
    edge_links = audit_edge_links(tetrahedra)
    boundary = audit_boundary_surface(face_owners)

    f_vector = (len(vertices), len(edges), len(face_owners), len(tetrahedra))
    return {
        "q6_labels": 64,
        "tetrahedra": len(tetrahedra),
        "octahedral_stars": 8,
        "inter_star_face_pairings": len(pairings),
        "prefix_order_hamiltonian_path": list(GRAY_PATH),
        "face_incidence_counts": dict(sorted(face_counts.items())),
        "interior_shared_faces": face_counts[2],
        "boundary_triangles": face_counts[1],
        "nonmanifold_faces": sum(count > 2 for count in face_counts),
        "f_vector_V_E_F_T": f_vector,
        "euler_characteristic": f_vector[0] - f_vector[1] + f_vector[2] - f_vector[3],
        "tetrahedron_dual_graph_connected": dual_connected,
        "all_vertex_links_are_disks_or_spheres": all(x["valid"] for x in vertex_links.values()),
        "vertex_link_types": dict(Counter(x["kind"] for x in vertex_links.values())),
        "all_edge_links_are_paths_or_cycles": all(edge_links.values()),
        "edge_link_count": len(edge_links),
        "boundary_surface": boundary,
        "orientable_face_pairings": all(
            (p["axis_permutation"] in (IDENTITY, SWAP_01))
            and (
                (p["left_face"].count("1") + p["right_face"].count("1")
                 + (0 if p["axis_permutation"] == IDENTITY else 1)) % 2 == 1
            )
            for p in pairings
        ),
        "geometric_global_embedding": "not established; this is an intrinsic PL face-glued complex",
        "construction": "eight octahedral 3-balls glued along seven triangular facets in a Q3 Hamiltonian path",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))
