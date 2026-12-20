"""Finite classification of flat {+1,-1} local systems on 2-complexes.

The module uses cellular cochains with coefficients in Z/2.  An edge exponent
x_e in {0,1} represents transport sign (-1)**x_e.  Flatness is the cellular
cocycle condition delta_1 x = 0, and gauge transformations are vertex
coboundaries delta_0 y.  Consequently gauge classes of flat sign systems are
H^1(X; Z/2).
"""
from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass


def _canon_edge(a: int, b: int) -> tuple[int, int]:
    return (a, b) if a < b else (b, a)


@dataclass(frozen=True)
class CellComplex2D:
    """A finite 2-dimensional cell complex with ordered vertex labels."""

    n_vertices: int
    edges: tuple[tuple[int, int], ...]
    faces: tuple[tuple[int, ...], ...]
    labels: tuple = ()

    def __post_init__(self) -> None:
        object.__setattr__(self, "edges", tuple(sorted(set(self.edges))))
        object.__setattr__(self, "faces", tuple(tuple(f) for f in self.faces))
        if not self.labels:
            object.__setattr__(self, "labels", tuple(range(self.n_vertices)))
        if len(self.labels) != self.n_vertices:
            raise ValueError("labels must have one entry per vertex")
        for a, b in self.edges:
            if not (0 <= a < self.n_vertices and 0 <= b < self.n_vertices):
                raise ValueError("edge vertex out of range")
            if a == b:
                raise ValueError("loops are not supported")
        edge_set = set(self.edges)
        for face in self.faces:
            if len(face) < 3:
                raise ValueError("faces must have at least three vertices")
            for i, a in enumerate(face):
                if not (0 <= a < self.n_vertices):
                    raise ValueError("face vertex out of range")
                b = face[(i + 1) % len(face)]
                if _canon_edge(a, b) not in edge_set:
                    raise ValueError("face boundary edge missing from 1-skeleton")


def complex_from_faces(faces, n_vertices: int | None = None, labels=None) -> CellComplex2D:
    """Build the 2-complex whose 1-skeleton is the union of face boundaries.

    Vertex labels may be arbitrary hashable objects.  They are mapped to the
    contiguous indices 0,...,n-1 used by the cellular calculations.
    """
    face_tuples = tuple(tuple(f) for f in faces)
    if labels is None:
        labels = tuple(sorted({v for f in face_tuples for v in f}))
    else:
        labels = tuple(labels)
    if n_vertices is None:
        n_vertices = len(labels)
    index = {label: i for i, label in enumerate(labels)}
    mapped_faces = []
    edge_set = set()
    for face in face_tuples:
        mapped = tuple(index[v] for v in face)
        mapped_faces.append(mapped)
        for i, a in enumerate(mapped):
            edge_set.add(_canon_edge(a, mapped[(i + 1) % len(mapped)]))
    return CellComplex2D(
        n_vertices,
        tuple(sorted(edge_set)),
        tuple(mapped_faces),
        labels,
    )


def cycle_complex(n: int) -> CellComplex2D:
    """The n-cycle as a 1-dimensional cell complex."""
    if n < 1:
        raise ValueError("cycle length must be positive")
    edges = tuple(_canon_edge(i, (i + 1) % n) for i in range(n))
    return CellComplex2D(n, edges, ())


def t117_complex() -> CellComplex2D:
    """T117 six-square Möbius subcomplex of Q6."""
    faces = (
        (12, 44, 60, 28),
        (8, 40, 44, 12),
        (0, 8, 12, 4),
        (24, 56, 60, 28),
        (16, 48, 56, 24),
        (0, 16, 24, 8),
    )
    return complex_from_faces(faces)


def boolean_order_complex(n: int = 6) -> CellComplex2D:
    """Order complex of the proper nonempty part of the Boolean lattice B_n.

    Vertices are nonempty proper subsets encoded as bitmasks.  Edges are
    strict inclusions and faces are strict chains of length three.
    """
    if n < 2:
        raise ValueError("Boolean order complex needs n >= 2")
    full = (1 << n) - 1
    vertices = list(range(1, full))
    index = {mask: i for i, mask in enumerate(vertices)}

    def is_subset(a: int, b: int) -> bool:
        return a != b and (a & b) == a

    edges = set()
    for a in vertices:
        for b in vertices:
            if a < b and is_subset(a, b):
                edges.add((index[a], index[b]))

    faces = set()
    for b in vertices:
        lowers = [
            index[a]
            for a in vertices
            if a < b and is_subset(a, b)
        ]
        uppers = [
            index[c]
            for c in vertices
            if b < c and is_subset(b, c)
        ]
        for ia in lowers:
            for ic in uppers:
                a, c = vertices[ia], vertices[ic]
                if a < c and is_subset(a, c):
                    faces.add((ia, index[b], ic))
    return CellComplex2D(
        len(vertices),
        tuple(sorted(edges)),
        tuple(sorted(faces)),
        tuple(vertices),
    )


def _rank_gf2(rows) -> int:
    basis: dict[int, int] = {}
    for row in rows:
        x = row
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


def _boundary_ranks(cx: CellComplex2D) -> tuple[int, int]:
    vertex_rows = []
    for a, b in cx.edges:
        vertex_rows.append((1 << a) | (1 << b))
    edge_index = {e: i for i, e in enumerate(cx.edges)}
    face_rows = []
    for face in cx.faces:
        mask = 0
        for i, a in enumerate(face):
            mask ^= 1 << edge_index[_canon_edge(a, face[(i + 1) % len(face)])]
        face_rows.append(mask)
    return _rank_gf2(vertex_rows), _rank_gf2(face_rows)


def h1_dimension(cx: CellComplex2D) -> int:
    """dim_{F2} H^1(X; F2) for the declared finite 2-complex."""
    rank_d1, rank_d2 = _boundary_ranks(cx)
    return len(cx.edges) - rank_d1 - rank_d2


def _nullspace_basis(rows, ncols: int) -> list[int]:
    """Return bitmask basis vectors for the F2-nullspace of rows."""
    rows = [r for r in rows if r]
    pivots: list[int] = []
    r = 0
    for col in range(ncols):
        pivot_row = next((i for i in range(r, len(rows)) if (rows[i] >> col) & 1), None)
        if pivot_row is None:
            continue
        rows[r], rows[pivot_row] = rows[pivot_row], rows[r]
        for i in range(len(rows)):
            if i != r and ((rows[i] >> col) & 1):
                rows[i] ^= rows[r]
        pivots.append(col)
        r += 1
        if r == len(rows):
            break
    pivot_set = set(pivots)
    free_cols = [c for c in range(ncols) if c not in pivot_set]
    basis = []
    for free in free_cols:
        vec = 1 << free
        # In RREF each pivot row expresses pivot_col + sum(free coeffs)=0.
        for row_index, pivot_col in enumerate(pivots):
            if (rows[row_index] >> free) & 1:
                vec |= 1 << pivot_col
        basis.append(vec)
    return basis


def _spanning_forest(cx: CellComplex2D) -> tuple[set[tuple[int, int]], list[tuple[int, int]]]:
    adjacency: dict[int, list[tuple[int, int]]] = defaultdict(list)
    for edge in cx.edges:
        a, b = edge
        adjacency[a].append(edge)
        adjacency[b].append(edge)
    seen = [False] * cx.n_vertices
    tree: set[tuple[int, int]] = set()
    for start in range(cx.n_vertices):
        if seen[start]:
            continue
        seen[start] = True
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for edge in adjacency[u]:
                a, b = edge
                v = b if a == u else a
                if not seen[v]:
                    seen[v] = True
                    tree.add(edge)
                    queue.append(v)
    cotree = [e for e in cx.edges if e not in tree]
    return tree, cotree


def flat_sign_representatives(cx: CellComplex2D) -> list[tuple[int, ...]]:
    """Canonical gauge-fixed representatives of flat sign classes.

    Every flat sign system is gauge-equivalent to a unique representative
    whose spanning-forest edges have exponent 0.  The returned tuples are
    exponent vectors in {0,1}^{E(X)}.
    """
    _tree, cotree = _spanning_forest(cx)
    cotree_index = {e: i for i, e in enumerate(cotree)}
    edge_index = {e: i for i, e in enumerate(cx.edges)}
    rows = []
    for face in cx.faces:
        mask = 0
        for i, a in enumerate(face):
            edge = _canon_edge(a, face[(i + 1) % len(face)])
            if edge in cotree_index:
                mask ^= 1 << cotree_index[edge]
        if mask:
            rows.append(mask)
    basis = _nullspace_basis(rows, len(cotree))
    representatives = []
    for vec in basis:
        exponents = [0] * len(cx.edges)
        for cotree_pos, edge in enumerate(cotree):
            if (vec >> cotree_pos) & 1:
                exponents[edge_index[edge]] = 1
        representatives.append(tuple(exponents))
    return representatives


def sign_exponents_to_signs(exponents) -> tuple[int, ...]:
    return tuple(-1 if x else 1 for x in exponents)


def cycle_exponent_parity(cx: CellComplex2D, exponents, cycle) -> int:
    """Return 0 for even/+ holonomy and 1 for odd/- holonomy."""
    edge_index = {e: i for i, e in enumerate(cx.edges)}
    parity = 0
    for i, a in enumerate(cycle):
        edge = _canon_edge(a, cycle[(i + 1) % len(cycle)])
        parity ^= exponents[edge_index[edge]]
    return parity


def is_flat_sign_system(cx: CellComplex2D, exponents) -> bool:
    return all(cycle_exponent_parity(cx, exponents, face) == 0 for face in cx.faces)


def apply_vertex_gauge(cx: CellComplex2D, exponents, vertex_parity) -> tuple[int, ...]:
    """Apply a Z/2 vertex gauge y_v to edge exponents x_e."""
    out = []
    for a, b in cx.edges:
        out.append(exponents[len(out)] ^ vertex_parity[a] ^ vertex_parity[b])
    return tuple(out)


class _DSU:
    def __init__(self, n: int) -> None:
        self.parent = list(range(n))

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> None:
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra


def double_cover_components(cx: CellComplex2D, exponents=None) -> int:
    """Number of connected components of the associated double cover.

    The cover has vertices (v,0),(v,1).  An edge with exponent x joins
    (a,s) to (b,s xor x).  For a flat system this is the topological double
    cover; for a non-flat system it is still the graph lift of the sign data.
    """
    if exponents is None:
        exponents = (0,) * len(cx.edges)
    dsu = _DSU(2 * cx.n_vertices)
    for (a, b), x in zip(cx.edges, exponents):
        for sheet in (0, 1):
            dsu.union(2 * a + sheet, 2 * b + (sheet ^ x))
    return len({dsu.find(i) for i in range(2 * cx.n_vertices)})


def classify(cx: CellComplex2D) -> dict:
    """Return the finite classification data for a 2-complex."""
    reps = flat_sign_representatives(cx)
    dim = h1_dimension(cx)
    if len(reps) != dim:
        raise AssertionError(f"gauge-fixed class count {len(reps)} != H^1 dimension {dim}")
    return {
        "vertices": cx.n_vertices,
        "edges": len(cx.edges),
        "faces": len(cx.faces),
        "h1_dimension": dim,
        "flat_class_count": 1 << dim,
        "representatives": reps,
        "cover_components": {
            "trivial": double_cover_components(cx, (0,) * len(cx.edges)),
            "nontrivial": [
                double_cover_components(cx, rep) for rep in reps
            ],
        },
    }
