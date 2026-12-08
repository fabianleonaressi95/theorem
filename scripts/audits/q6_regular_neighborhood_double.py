#!/usr/bin/env python3
"""Generate and certify a finite triangulation of the double of a Q6 handlebody.

Each Q6 vertex is replaced by a 3x3x3 cubical ball. Its six ports are the
central squares on the six distinct faces. Each Q6 edge is a cubical 1-handle
(a single cube) glued to the corresponding port squares. The resulting
cubical complex is a regular neighborhood of Q6. We double it along its
cubical boundary and take the barycentric subdivision.

The output .tri file contains all tetrahedra and the explicit subdivided Q6
edge paths. This script checks the closed 3-manifold links exactly
combinatorially; it does not rely on floating-point geometry.
"""
from collections import defaultdict, deque
from itertools import combinations, product
import sys


class DSU:
    def __init__(self):
        self.parent = []
        self.rank = []

    def add(self):
        i = len(self.parent)
        self.parent.append(i)
        self.rank.append(0)
        return i

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return
        if self.rank[a] < self.rank[b]:
            a, b = b, a
        self.parent[b] = a
        if self.rank[a] == self.rank[b]:
            self.rank[a] += 1


def all_cells(block, grid_vertices):
    # A cell is a product of point intervals (i,i) and unit intervals (i,i+1).
    options = [[(i, i) for i in range(grid_vertices)] +
               [(i, i + 1) for i in range(grid_vertices - 1)]
               for _ in range(3)]
    for spec in product(*options):
        yield (block, tuple(spec))


def cell_vertices(cell):
    axes = [(lo,) if lo == hi else (lo, hi) for lo, hi in cell[1]]
    return list(product(*axes))


def cell_dim(cell):
    return sum(hi != lo for lo, hi in cell[1])


def main():
    vertex_count = 64
    q6_edges = sorted({
        tuple(sorted((v, v ^ (1 << bit))))
        for v in range(vertex_count)
        for bit in range(6)
        if not ((v >> bit) & 1)
    })
    assert len(q6_edges) == 192

    # Build 64 cubical vertex blocks and 192 cubical edge handles.
    cells, lookup = [], {}
    for vertex in range(vertex_count):
        for cell in all_cells(vertex, 4):  # 3 x 3 x 3 small cubes
            lookup[cell] = len(cells)
            cells.append(cell)
    for edge_index in range(len(q6_edges)):
        block = vertex_count + edge_index
        for cell in all_cells(block, 2):  # one cubical 1-handle
            lookup[cell] = len(cells)
            cells.append(cell)

    glue = DSU()
    for _ in cells:
        glue.add()

    # Glue the two end squares of each handle to the central port squares.
    # Bit 0,1,2 use +x,+y,+z; bit 3,4,5 use -x,-y,-z.
    for edge_index, (u, v) in enumerate(q6_edges):
        bit = (u ^ v).bit_length() - 1
        axis = bit % 3
        port_coordinate = 3 if bit < 3 else 0
        other_axes = [a for a in range(3) if a != axis]
        tube_block = vertex_count + edge_index

        for end, vertex in ((0, u), (1, v)):
            for tube_face in all_cells(tube_block, 2):
                if tube_face[1][2] != (end, end):
                    continue
                mapped_vertices = []
                for x, y, _ in cell_vertices(tube_face):
                    point = [None, None, None]
                    point[axis] = port_coordinate
                    point[other_axes[0]] = 1 + x
                    point[other_axes[1]] = 1 + y
                    mapped_vertices.append(tuple(point))
                target_vertices = frozenset(mapped_vertices)
                target = None
                for block_cell in all_cells(vertex, 4):
                    if frozenset(cell_vertices(block_cell)) == target_vertices:
                        target = block_cell
                        break
                assert target is not None
                glue.union(lookup[tube_face], lookup[target])

    # Quotient cells of the handlebody and its immediate face incidences.
    roots = {glue.find(i) for i in range(len(cells))}
    root_dim = {}
    for i, cell in enumerate(cells):
        root = glue.find(i)
        d = cell_dim(cell)
        assert root not in root_dim or root_dim[root] == d
        root_dim[root] = d

    subfaces = defaultdict(set)
    for i, cell in enumerate(cells):
        root = glue.find(i)
        for axis, (lo, hi) in enumerate(cell[1]):
            if lo != hi:
                for endpoint in (lo, hi):
                    spec = list(cell[1])
                    spec[axis] = (endpoint, endpoint)
                    face = (cell[0], tuple(spec))
                    subfaces[root].add(glue.find(lookup[face]))

    # Boundary squares are exactly those incident to one 3-cell.
    square_incidence = defaultdict(set)
    for i, cell in enumerate(cells):
        if cell_dim(cell) == 3:
            cube = glue.find(i)
            for face in subfaces[cube]:
                if root_dim[face] == 2:
                    square_incidence[face].add(cube)
    assert all(len(incident) in (1, 2)
               for incident in square_incidence.values())
    boundary = {face for face, incident in square_incidence.items()
                if len(incident) == 1}

    # Include every lower-dimensional face of every boundary square.
    queue = list(boundary)
    while queue:
        cell = queue.pop()
        for face in subfaces[cell]:
            if face not in boundary:
                boundary.add(face)
                queue.append(face)

    # Form the double by identifying corresponding boundary cells.
    global_cells = sorted(roots)
    global_index = {cell: i for i, cell in enumerate(global_cells)}
    double_glue = DSU()
    for _ in range(2 * len(global_cells)):
        double_glue.add()
    for cell in boundary:
        i = global_index[cell]
        double_glue.union(i, len(global_cells) + i)

    double_dim = {}
    for copy in range(2):
        for cell in global_cells:
            index = copy * len(global_cells) + global_index[cell]
            double_cell = double_glue.find(index)
            double_dim[double_cell] = root_dim[cell]

    double_faces = defaultdict(set)
    for copy in range(2):
        for cell in global_cells:
            parent = double_glue.find(
                copy * len(global_cells) + global_index[cell])
            for face in subfaces[cell]:
                child = double_glue.find(
                    copy * len(global_cells) + global_index[face])
                if parent != child:
                    double_faces[parent].add(child)

    by_dimension = defaultdict(list)
    for cell, d in double_dim.items():
        by_dimension[d].append(cell)

    # Barycentric subdivision: tetrahedra are flags vertex < edge < square < cube.
    tetrahedra = set()
    for cube in by_dimension[3]:
        squares = [f for f in double_faces[cube] if double_dim[f] == 2]
        assert len(squares) == 6, (cube, len(squares))
        for square in squares:
            edges = [f for f in double_faces[square] if double_dim[f] == 1]
            assert len(edges) == 4, (square, len(edges))
            for edge in edges:
                vertices = [f for f in double_faces[edge] if double_dim[f] == 0]
                assert len(vertices) == 2, (edge, len(vertices))
                for vertex in vertices:
                    tetrahedra.add((vertex, edge, square, cube))

    assert len(tetrahedra) == 48 * len(by_dimension[3])
    cubical_euler = sum((-1) ** d * len(by_dimension[d]) for d in range(4))
    assert cubical_euler == 0
    simplex_id = {cell: i for i, cell in enumerate(sorted(double_dim))}

    def double_cell(local_cell):
        root = glue.find(lookup[local_cell])
        return double_glue.find(global_index[root])

    # Recover Q6 as a subcomplex, with each original edge subdivided into 8 edges.
    q6_vertices = {
        v: simplex_id[double_cell((v, ((1, 2), (1, 2), (1, 2))))]
        for v in range(vertex_count)
    }
    q6_paths = {}
    for edge_index, (u, v) in enumerate(q6_edges):
        bit = (u ^ v).bit_length() - 1
        axis = bit % 3
        port_coordinate = 3 if bit < 3 else 0
        inner_coordinate = 1 if port_coordinate == 0 else 2
        outer_interval = (0, 1) if port_coordinate == 0 else (2, 3)
        tube_block = vertex_count + edge_index

        def port_cells(vertex):
            central = [(1, 2)] * 3
            inner_face = list(central)
            inner_face[axis] = (inner_coordinate, inner_coordinate)
            outer_cube = list(central)
            outer_cube[axis] = outer_interval
            port_face = list(central)
            port_face[axis] = (port_coordinate, port_coordinate)
            return [
                (vertex, tuple(central)),
                (vertex, tuple(inner_face)),
                (vertex, tuple(outer_cube)),
                (vertex, tuple(port_face)),
            ]

        u_cells, v_cells = port_cells(u), port_cells(v)
        tube_cube = (tube_block, ((0, 1), (0, 1), (0, 1)))
        path_cells = (u_cells + [tube_cube] + list(reversed(v_cells)))
        path_roots = [double_cell(cell) for cell in path_cells]
        for left, right in zip(path_roots, path_roots[1:]):
            assert (right in double_faces[left] or
                    left in double_faces[right]), (u, v, left, right)
        path = [simplex_id[root] for root in path_roots]
        assert len(path) == 9 and len(set(path)) == 9
        q6_paths[(u, v)] = path

    # Distinct edge paths meet only at their common Q6 endpoint(s).
    for edge_a, edge_b in combinations(q6_edges, 2):
        intersection = set(q6_paths[edge_a]) & set(q6_paths[edge_b])
        common_endpoints = set(edge_a) & set(edge_b)
        expected = {q6_vertices[x] for x in common_endpoints}
        assert intersection == expected, (
            edge_a, edge_b, intersection, expected)

    # Exact combinatorial link tests for the barycentric triangulation.
    triangle_incidence = defaultdict(int)
    triangle_tetrahedra = defaultdict(list)
    vertex_link_triangles = defaultdict(list)
    edge_link_edges = defaultdict(list)
    for tetrahedron in tetrahedra:
        for triangle in combinations(tetrahedron, 3):
            key = tuple(sorted(triangle))
            triangle_incidence[key] += 1
            triangle_tetrahedra[key].append(tetrahedron)
        for edge in combinations(tetrahedron, 2):
            opposite = tuple(sorted(x for x in tetrahedron if x not in edge))
            edge_link_edges[tuple(sorted(edge))].append(opposite)
        for vertex in tetrahedron:
            vertex_link_triangles[vertex].append(
                tuple(sorted(x for x in tetrahedron if x != vertex)))
    assert set(triangle_incidence.values()) == {2}

    # Solve coherent tetrahedron orientations across every shared triangle.
    def permutation_sign(values):
        inversions = sum(
            values[i] > values[j]
            for i in range(len(values))
            for j in range(i + 1, len(values)))
        return -1 if inversions % 2 else 1

    oriented_faces = defaultdict(list)
    for tetrahedron in tetrahedra:
        for omitted in range(4):
            face = tuple(x for i, x in enumerate(tetrahedron)
                         if i != omitted)
            canonical_face = tuple(sorted(face))
            boundary_factor = ((-1) ** omitted) * permutation_sign(face)
            oriented_faces[canonical_face].append(
                (tetrahedron, boundary_factor))
    orientation_adjacency = defaultdict(list)
    for face, incident in oriented_faces.items():
        assert len(incident) == 2, face
        (tet_a, factor_a), (tet_b, factor_b) = incident
        relation = -factor_a * factor_b
        orientation_adjacency[tet_a].append((tet_b, relation))
        orientation_adjacency[tet_b].append((tet_a, relation))
    orientation = {}
    for seed in tetrahedra:
        if seed in orientation:
            continue
        orientation[seed] = 1
        queue = deque([seed])
        while queue:
            current = queue.popleft()
            for neighbor, relation in orientation_adjacency[current]:
                required = orientation[current] * relation
                if neighbor in orientation:
                    assert orientation[neighbor] == required, (
                        "nonorientable triangulation", current, neighbor)
                else:
                    orientation[neighbor] = required
                    queue.append(neighbor)
    assert len(orientation) == len(tetrahedra)

    # The tetrahedron adjacency graph is connected.
    tetra_adjacency = defaultdict(set)
    for incident in triangle_tetrahedra.values():
        assert len(incident) == 2
        a, b = incident
        tetra_adjacency[a].add(b)
        tetra_adjacency[b].add(a)
    start_tetrahedron = next(iter(tetrahedra))
    reached_tetrahedra = {start_tetrahedron}
    queue = deque([start_tetrahedron])
    while queue:
        current = queue.popleft()
        for neighbor in tetra_adjacency[current]:
            if neighbor not in reached_tetrahedra:
                reached_tetrahedra.add(neighbor)
                queue.append(neighbor)
    assert len(reached_tetrahedra) == len(tetrahedra)

    # Every edge link is one connected 2-regular graph, hence a circle.
    for edge, link_edges in edge_link_edges.items():
        degree = defaultdict(int)
        adjacency = defaultdict(set)
        for a, b in link_edges:
            degree[a] += 1
            degree[b] += 1
            adjacency[a].add(b)
            adjacency[b].add(a)
        assert all(d == 2 for d in degree.values()), edge
        start = next(iter(degree))
        reached, queue = {start}, deque([start])
        while queue:
            x = queue.popleft()
            for y in adjacency[x]:
                if y not in reached:
                    reached.add(y)
                    queue.append(y)
        assert len(reached) == len(degree), edge

    # Every vertex link is a connected closed triangulated surface with chi=2.
    # Edge-link checks above ensure the local surface condition at its vertices.
    for vertex, triangles in vertex_link_triangles.items():
        edge_counts = defaultdict(int)
        vertices = set()
        adjacency = defaultdict(set)
        for triangle in triangles:
            vertices.update(triangle)
            for a, b in combinations(triangle, 2):
                edge = tuple(sorted((a, b)))
                edge_counts[edge] += 1
                adjacency[a].add(b)
                adjacency[b].add(a)
        assert all(count == 2 for count in edge_counts.values()), vertex
        start = next(iter(vertices))
        reached, queue = {start}, deque([start])
        while queue:
            x = queue.popleft()
            for y in adjacency[x]:
                if y not in reached:
                    reached.add(y)
                    queue.append(y)
        euler_characteristic = (
            len(vertices) - len(edge_counts) + len(triangles))
        assert len(reached) == len(vertices) and euler_characteristic == 2, (
            vertex, len(vertices), len(edge_counts), len(triangles),
            euler_characteristic)

    output_path = sys.argv[1] if len(sys.argv) > 1 else (
        "q6-regular-neighborhood-double.tri")
    with open(output_path, "w", encoding="utf-8") as output:
        output.write("# Q6 regular-neighborhood double: barycentric triangulation\n")
        output.write(f"# simplicial_vertices {len(simplex_id)}\n")
        output.write(f"# tetrahedra {len(tetrahedra)}\n")
        output.write(f"# Q6_vertices {len(q6_vertices)}\n")
        output.write("# Q6_edges 192; each is subdivided into 8 simplicial edges\n")
        output.write("# tetrahedra: T vertex_id vertex_id vertex_id vertex_id\n")
        for tetrahedron in sorted(tetrahedra):
            output.write("T " + " ".join(
                str(simplex_id[x]) for x in tetrahedron) + "\n")
        output.write("# distinguished Q6 vertices: V original_label simplex_id\n")
        for label, simplex_vertex in sorted(q6_vertices.items()):
            output.write(f"V {label} {simplex_vertex}\n")
        output.write("# subdivided Q6 paths: E u v followed by 9 simplex IDs\n")
        for (u, v), path in sorted(q6_paths.items()):
            output.write(f"E {u} {v} " + " ".join(map(str, path)) + "\n")

    print("Q6 regular-neighborhood double: PASS")
    print(f"cubical cells before double: {len(roots)}")
    print(f"boundary cubical cells identified: {len(boundary)}")
    print(f"doubled cubical cells: {len(double_dim)}")
    print(f"simplicial vertices: {len(simplex_id)}")
    print(f"tetrahedra: {len(tetrahedra)}")
    print(f"cubical Euler characteristic: {cubical_euler}")
    print("tetrahedron adjacency connected: PASS")
    print("triangle incidence exactly two: PASS")
    print("global coherent tetrahedron orientation: PASS")
    print(f"edge links: {len(edge_link_edges)} connected circles: PASS")
    print(f"vertex links: {len(vertex_link_triangles)} S2 links (chi=2): PASS")
    print("Q6 subcomplex: 64 vertices, 192 edges, each edge subdivided into 8: PASS")
    print(f"serialized triangulation: {output_path}")


if __name__ == "__main__":
    main()
