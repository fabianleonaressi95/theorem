"""T226: exact integral Mayer-Vietoris audit for the Q6 two-sheet complex.

Revision: face-intersection comparison normalized by unoriented cell vertex sets.

All cells are enumerated combinatorially. Boundary matrices have integer
entries. Connectedness gives rank(d1)=#vertices-1; displayed maximal minors
of d2 have determinant -1, certifying rank and primitive image over Z.
"""
from itertools import combinations, product
from collections import defaultdict, deque

N = 6

# Each interval is inclusive. These are row/column sets of explicit
# unimodular maximal minors of the three d2 matrices.
MINORS = {
    "minus": (
        [(0,4),(6,9),(11,14),(16,18),(20,23),(25,27),(29,31),(33,40),
         (42,45),(47,49),(51,53),(55,61),(63,65),(67,72),(74,78),(80,83),
         (85,87),(89,91),(93,98),(100,102),(104,108),(110,113),(115,117),
         (119,122),(124,126),(128,129),(131,134),(136,138),(140,142),
         (144,148),(150,152),(154,157),(159,161),(163,165),(167,169),
         (171,172),(174,174),(176,178),(180,181),(183,183)],
        [(0,61),(63,72),(74,83),(85,94),(96,102),(104,105),(107,113),
         (115,116),(118,124),(126,127),(129,133),(135,135),(137,138),
         (140,144),(146,146),(148,149),(151,154),(157,157),(159,160),
         (162,164)],
    ),
    "plus": (
        [(0,10),(12,21),(23,31),(33,40),(42,42),(44,52),(54,61),(63,69),
         (71,71),(73,79),(81,86),(88,88),(90,94),(96,96),(98,98),(101,108),
         (110,116),(118,123),(125,125),(127,132),(134,138),(140,140),
         (142,145),(147,147),(149,149),(152,156),(158,161),(163,163),
         (165,167),(169,169),(171,171),(174,175),(177,177),(179,179),
         (182,182)],
        [(0,64),(66,75),(77,86),(88,97),(99,104),(106,108),(110,115),
         (117,119),(121,126),(128,130),(132,137),(139,139),(141,141),
         (143,148),(150,150),(152,152),(154,159),(161,161)],
    ),
    "union": (
        [(0,4),(6,9),(11,14),(16,18),(20,23),(25,27),(29,31),(33,43),
         (45,48),(50,52),(54,56),(58,67),(69,71),(73,81),(83,90),(92,92),
         (94,97),(99,101),(103,105),(107,115),(117,119),(121,128),
         (130,136),(138,138),(140,142),(144,150),(152,157),(159,159),
         (161,165),(167,167),(169,169),(172,175),(177,179),(181,183),
         (185,192),(194,196),(198,204),(206,211),(213,213),(215,217),
         (219,224),(226,230),(232,232),(234,237),(239,239),(241,241),
         (244,246),(248,252),(254,257),(259,259),(261,263),(265,265),
         (267,267),(270,271),(273,273),(275,275),(278,278)],
        [(0,61),(63,72),(74,83),(85,94),(96,102),(104,105),(107,113),
         (115,116),(118,124),(126,127),(129,133),(135,135),(137,138),
         (140,144),(146,146),(148,149),(151,154),(157,157),(159,160),
         (162,223),(231,234),(242,245),(253,256),(264,264),(275,275),(286,286)],
    ),
}


def expand(intervals):
    return [i for lo, hi in intervals for i in range(lo, hi + 1)]


def canonical_edge(a, b):
    return (a, b) if a < b else (b, a)


def edge_sign(a, b):
    return 1 if a < b else -1


def square_records():
    records = []
    for axes in combinations(range(N), 2):
        fixed_axes = [i for i in range(N) if i not in axes]
        for fixed in product((0, 1), repeat=N - 2):
            q = {}
            for a, b in product((0, 1), repeat=2):
                v = [0] * N
                v[axes[0]], v[axes[1]] = a, b
                for axis, bit in zip(fixed_axes, fixed):
                    v[axis] = bit
                q[a, b] = tuple(v)
            records.append(q)
    return records


def weight(v):
    return sum(v)


def build_sheet(side, records):
    vertices = sorted(v for v in product((0, 1), repeat=N)
                      if (weight(v) <= 3 if side == "minus" else weight(v) >= 3))
    original_edges, diagonals, faces = set(), set(), []
    for v in product((0, 1), repeat=N):
        for axis in range(N):
            if v[axis] == 0:
                u = list(v)
                u[axis] = 1
                u = tuple(u)
                if side == "minus" and max(weight(v), weight(u)) <= 3:
                    original_edges.add(canonical_edge(v, u))
                if side == "plus" and min(weight(v), weight(u)) >= 3:
                    original_edges.add(canonical_edge(v, u))

    for q in records:
        qverts = [q[0,0], q[1,0], q[1,1], q[0,1]]
        ws = [weight(v) for v in qverts]
        if side == "minus" and max(ws) <= 3:
            faces.append(qverts)
        elif side == "plus" and min(ws) >= 3:
            faces.append(qverts)
        elif sorted(ws) == [2,3,3,4]:
            if side == "minus":
                tri = [q[0,0], q[1,0], q[0,1]]
            else:
                tri = [q[1,0], q[1,1], q[0,1]]
            faces.append(tri)
            diagonals.add(canonical_edge(tri[0] if side == "plus" else tri[1],
                                         tri[2]))
    edges = sorted(original_edges | diagonals)
    return vertices, edges, faces


def build_union(minus, plus):
    vertices = sorted(set(minus[0]) | set(plus[0]))
    edges = sorted(set(minus[1]) | set(plus[1]))
    faces = minus[2] + plus[2]
    return vertices, edges, faces


def boundary_matrix(vertices, edges, faces):
    vi = {v: i for i, v in enumerate(vertices)}
    ei = {e: i for i, e in enumerate(edges)}
    d1 = [[0] * len(edges) for _ in vertices]
    for j, (a, b) in enumerate(edges):
        d1[vi[a]][j] = -1
        d1[vi[b]][j] = 1
    d2 = [[0] * len(faces) for _ in edges]
    for j, cycle in enumerate(faces):
        for a, b in zip(cycle, cycle[1:] + cycle[:1]):
            d2[ei[canonical_edge(a, b)]][j] += edge_sign(a, b)
    return d1, d2


def connected(vertices, edges):
    adjacency = defaultdict(set)
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    reached, queue = set(), deque([vertices[0]])
    while queue:
        v = queue.popleft()
        if v in reached:
            continue
        reached.add(v)
        queue.extend(adjacency[v] - reached)
    return len(reached) == len(vertices)


def determinant_bareiss(matrix):
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                if numerator % previous:
                    raise ArithmeticError("non-exact Bareiss division")
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def verify_chain_identity(d1, d2):
    n0, n1, n2 = len(d1), len(d1[0]), len(d2[0])
    for i in range(n0):
        for j in range(n2):
            if sum(d1[i][k] * d2[k][j] for k in range(n1)) != 0:
                return False
    return True


def audit_minor(d2, key, expected_rank):
    row_intervals, col_intervals = MINORS[key]
    rows, cols = expand(row_intervals), expand(col_intervals)
    assert len(rows) == expected_rank and len(cols) == expected_rank
    minor = [[d2[i][j] for j in cols] for i in rows]
    det = determinant_bareiss(minor)
    assert abs(det) == 1, (key, det)
    return det


def audit():
    records = square_records()
    minus = build_sheet("minus", records)
    plus = build_sheet("plus", records)
    union = build_union(minus, plus)
    interface_vertices = {v for v in minus[0] if weight(v) == 3}
    interface_edges = set(minus[1]) & set(plus[1])
    assert len(interface_vertices) == 20 and len(interface_edges) == 90
    assert len(set(minus[0]) & set(plus[0])) == 20
    assert len(set(minus[1]) & set(plus[1])) == 90
    assert not ({frozenset(face) for face in minus[2]} & {frozenset(face) for face in plus[2]})

    results = {}
    for key, complex_ in (("minus", minus), ("plus", plus), ("union", union)):
        vertices, edges, faces = complex_
        d1, d2 = boundary_matrix(vertices, edges, faces)
        assert verify_chain_identity(d1, d2)
        assert connected(vertices, edges)
        rank_d1 = len(vertices) - 1
        rank_d2 = len(edges) - rank_d1
        det = audit_minor(d2, key, rank_d2)
        assert len(faces) - rank_d2 >= 0
        results[key] = {
            "f_vector": (len(vertices), len(edges), len(faces)),
            "rank_d1": rank_d1,
            "rank_d2": rank_d2,
            "unimodular_d2_minor_det": det,
            "H0": "Z",
            "H1": "0",
            "H2": f"Z^{len(faces)-rank_d2}",
        }

    # The interface is J(6,3), a connected 9-regular graph.
    degrees = defaultdict(int)
    for a, b in interface_edges:
        degrees[a] += 1
        degrees[b] += 1
        assert sum(x != y for x, y in zip(a, b)) == 2
    assert set(degrees) == interface_vertices
    assert set(degrees.values()) == {9}
    assert connected(sorted(interface_vertices), sorted(interface_edges))
    b1_interface = len(interface_edges) - len(interface_vertices) + 1
    assert b1_interface == 71

    # Mayer-Vietoris: H2(I)=0; H1(D-)=H1(D+)=0;
    # H0(I)->H0(D-)+H0(D+) is the injective diagonal map.
    assert results["minus"]["H2"] == "Z^20"
    assert results["plus"]["H2"] == "Z^20"
    assert results["union"]["H2"] == "Z^111"
    assert results["union"]["H1"] == "0"

    return {
        "sheet_and_union_homology": results,
        "interface": {
            "graph": "J(6,3)", "vertices": 20, "edges": 90,
            "regular_degree": 9, "connected": True,
            "H0": "Z", "H1": "Z^71", "H2": "0",
        },
        "mayer_vietoris": {
            "short_exact_sequence":
                "0 -> Z^40 -> H2(D) -> Z^71 -> 0",
            "splits": True,
            "H2_D": "Z^111",
            "H1_D": "0",
            "H0_D": "Z",
        },
        "chain_identities": "verified over Z",
        "torsion": "none in the reported homology groups",
    }


if __name__ == "__main__":
    print(audit())
