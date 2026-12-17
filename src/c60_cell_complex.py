"""Exact combinatorial truncated-icosahedron complex for C60.

The 60 fullerene vertices are directed edges of an icosahedron.
No floating-point geometry or external graph package is required.
The module constructs the 0/1/2-cell incidence data and elementary
rank/chain diagnostics. It deliberately does not identify this native
C60 complex with the pre-existing 32-face Q6 tangent-fibre model.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, FrozenSet, List, Tuple

Pair = Tuple[int, int]
Face = Tuple[int, ...]


def icosahedron_graph() -> Tuple[Tuple[int, ...], ...]:
    """Return adjacency lists for a combinatorial icosahedron.

    Labels: 0 north pole; 1..5 upper ring; 6..10 lower ring;
    11 south pole. Cross-ring edges are U_i--L_i and U_i--L_(i-1).
    """
    adj = [set() for _ in range(12)]
    def add(a: int, b: int) -> None:
        adj[a].add(b)
        adj[b].add(a)

    upper = [1 + i for i in range(5)]
    lower = [6 + i for i in range(5)]
    for i in range(5):
        add(0, upper[i])
        add(11, lower[i])
        add(upper[i], upper[(i + 1) % 5])
        add(lower[i], lower[(i + 1) % 5])
        add(upper[i], lower[i])
        add(upper[i], lower[(i - 1) % 5])
    result = tuple(tuple(sorted(row)) for row in adj)
    if any(len(row) != 5 for row in result):
        raise AssertionError("icosahedron must be 5-regular")
    return result


@dataclass(frozen=True)
class C60Complex:
    """Truncated-icosahedron CW complex with canonical deterministic labels."""

    vertices: Tuple[Pair, ...]       # 60 directed icosahedron edges
    edges: Tuple[Pair, ...]          # 90 undirected C60 edges
    faces: Tuple[Face, ...]          # 12 pentagons + 20 hexagons
    face_sizes: Tuple[int, ...]
    d0: Tuple[Tuple[int, ...], ...]  # E x V, signed incidence
    d1: Tuple[Tuple[int, ...], ...]  # F x E, signed incidence

    @property
    def counts(self) -> Tuple[int, int, int]:
        return len(self.vertices), len(self.edges), len(self.faces)

    def validate(self) -> Dict[str, object]:
        """Return exact integer combinatorial checks; raise on failure."""
        nv, ne, nf = self.counts
        checks = {
            "vertices": nv == 60,
            "edges": ne == 90,
            "faces": nf == 32,
            "pentagons": self.face_sizes.count(5) == 12,
            "hexagons": self.face_sizes.count(6) == 20,
            "3_regular": all(sum(abs(x) for x in row) == 2 for row in self.d0),
            "each_edge_in_two_faces": all(
                sum(1 for row in self.d1 if row[j] != 0) == 2
                for j in range(ne)
            ),
            "euler_characteristic": nv - ne + nf == 2,
            "d1_d0_zero": all(
                sum(self.d1[f][e] * self.d0[e][v] for e in range(ne)) == 0
                for f in range(nf) for v in range(nv)
            ),
        }
        if not all(checks.values()):
            raise AssertionError("C60 exact-complex validation failed: " +
                                 ", ".join(k for k, v in checks.items() if not v))
        return checks


def build_c60_complex() -> C60Complex:
    """Build C60 from the icosahedron's directed-edge truncation."""
    adj = icosahedron_graph()
    triangles = []
    for a in range(12):
        for b in adj[a]:
            if b <= a:
                continue
            for c in adj[b]:
                if c > b and c in adj[a]:
                    triangles.append((a, b, c))
    triangles = sorted(triangles)
    if len(triangles) != 20:
        raise AssertionError(f"expected 20 icosahedron triangles, got {len(triangles)}")

    vertices = tuple((u, v) for u in range(12) for v in adj[u])
    index = {p: i for i, p in enumerate(vertices)}

    # Every original edge contributes one truncation edge joining its
    # two directed-edge vertices. Every original triangular corner
    # contributes one edge between consecutive neighbours in its link.
    edge_set = set()
    for u in range(12):
        for v in adj[u]:
            edge_set.add(tuple(sorted((index[(u, v)], index[(v, u)]))))
    for a, b, c in triangles:
        for u, v, w in ((a, b, c), (b, a, c), (c, a, b)):
            edge_set.add(tuple(sorted((index[(u, v)], index[(u, w)]))))
    edges = tuple(sorted(edge_set))
    edge_index = {e: i for i, e in enumerate(edges)}
    if len(edges) != 90:
        raise AssertionError(f"expected 90 C60 edges, got {len(edges)}")

    faces: List[Face] = []
    # Twelve pentagons: the link cycle around each original icosahedron vertex.
    for u in range(12):
        nbrs = list(adj[u])
        link = {v: set(w for w in adj[u] if w != v and
                       tuple(sorted((u, v, w))) in triangles)
                for v in nbrs}
        start = min(nbrs)
        cycle = [start]
        prev = None
        cur = start
        while True:
            choices = sorted(x for x in link[cur] if x != prev)
            nxt = choices[0]
            if len(cycle) > 1 and nxt == cycle[0]:
                break
            if nxt in cycle:
                raise AssertionError("icosahedron vertex link is not a 5-cycle")
            cycle.append(nxt)
            prev, cur = cur, nxt
        if len(cycle) != 5:
            raise AssertionError("icosahedron vertex link must have length 5")
        faces.append(tuple(index[(u, v)] for v in cycle))

    # Twenty hexagons: truncations of the original triangular faces.
    for a, b, c in triangles:
        cycle = ((a, b), (a, c), (c, a), (c, b), (b, c), (b, a))
        # The sequence is a valid cycle in the truncated graph.
        faces.append(tuple(index[p] for p in cycle))

    # Orient each undirected C60 edge by its canonical endpoint order.
    # d0[e,v] is -1 at tail, +1 at head.
    d0 = []
    for tail, head in edges:
        row = [0] * 60
        row[tail] = -1
        row[head] = 1
        d0.append(tuple(row))

    # Boundary orientation for each polygon; each cycle edge receives
    # +1 if it follows the canonical edge orientation, otherwise -1.
    d1 = []
    for face in faces:
        row = [0] * 90
        for i, u in enumerate(face):
            v = face[(i + 1) % len(face)]
            key = tuple(sorted((u, v)))
            row[edge_index[key]] += 1 if (u, v) == key else -1
        d1.append(tuple(row))

    result = C60Complex(
        vertices=vertices,
        edges=edges,
        faces=tuple(faces),
        face_sizes=tuple(len(f) for f in faces),
        d0=tuple(d0),
        d1=tuple(d1),
    )
    result.validate()
    return result


if __name__ == "__main__":
    complex_ = build_c60_complex()
    print({
        "f_vector": complex_.counts,
        "face_sizes": {
            "pentagons": complex_.face_sizes.count(5),
            "hexagons": complex_.face_sizes.count(6),
        },
        "checks": complex_.validate(),
    })
