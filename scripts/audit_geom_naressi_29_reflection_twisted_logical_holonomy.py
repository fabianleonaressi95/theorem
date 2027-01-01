#!/usr/bin/env python3
"""Exact audit of a C2-equivariant noncentral U(2) holonomy on a punctured Q3.

The spectator cube has coordinates (x1,x2,x3). Remove the two opposite
faces x3=0 and x3=1, retaining all twelve edges and the four side faces.
The residual reflection swaps x1<->x2 and reverses the puncture loop.
On the logical doublet it acts by X_M. The proposed holonomy is i Z_M.
"""
from itertools import combinations, product
import json

VERTICES = list(product((0, 1), repeat=3))
EDGES = []
EDGE_INDEX = {}
for v in VERTICES:
    for axis in range(3):
        if v[axis] == 0:
            w = list(v)
            w[axis] = 1
            w = tuple(w)
            EDGE_INDEX[(v, axis)] = len(EDGES)
            EDGES.append((v, w, axis))

FACES = []
for a, b in combinations(range(3), 2):
    fixed = next(k for k in range(3) if k not in (a, b))
    for bit in (0, 1):
        v = [0, 0, 0]
        v[fixed] = bit
        v = tuple(v)
        va, vb = list(v), list(v)
        va[a], vb[b] = 1, 1
        va, vb = tuple(va), tuple(vb)
        boundary = (
            EDGE_INDEX[(v, a)], EDGE_INDEX[(v, b)],
            EDGE_INDEX[(vb, a)], EDGE_INDEX[(va, b)],
        )
        FACES.append({
            "fixed_axis": fixed, "fixed_bit": bit,
            "boundary": boundary,
        })


def rank_f2(vectors):
    pivots = {}
    for value in vectors:
        x = value
        while x:
            p = x.bit_length() - 1
            if p in pivots:
                x ^= pivots[p]
            else:
                pivots[p] = x
                break
    return len(pivots)


def boundary_mask(face):
    out = 0
    for edge in face["boundary"]:
        out ^= 1 << edge
    return out


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def mmul(a, b):
    return [[gadd(gmul(a[i][0], b[0][j]),
                  gmul(a[i][1], b[1][j])) for j in range(2)]
            for i in range(2)]


def mtranspose(a):
    return [[a[j][i] for j in range(2)] for i in range(2)]


def audit():
    # The retained surface is the four-face side belt; the two x3 faces
    # are removed as a C2-invariant antipodal pair.
    removed = [f for f in FACES if f["fixed_axis"] == 2]
    retained = [f for f in FACES if f["fixed_axis"] != 2]
    removed_masks = [boundary_mask(f) for f in removed]
    retained_masks = [boundary_mask(f) for f in retained]
    graph_cycle_rank = len(EDGES) - len(VERTICES) + 1
    d2_rank = rank_f2(retained_masks)
    h1 = graph_cycle_rank - d2_rank
    assert (len(VERTICES), len(EDGES), len(FACES)) == (8, 12, 6)
    assert (len(removed), len(retained), d2_rank, h1) == (2, 4, 4, 1)

    # Boundary of the removed face x3=0 is the generator cycle.
    puncture = next(f for f in removed
                    if f["fixed_bit"] == 0)
    cycle_edges = puncture["boundary"]
    cycle_mask = boundary_mask(puncture)
    assert cycle_mask not in span_masks(retained_masks)
    assert cycle_mask.bit_count() == 4

    # Reflection rho swaps x1 and x2. It preserves the removed pair and
    # reverses the oriented x3=0 boundary cycle.
    def rho_vertex(v):
        return (v[1], v[0], v[2])

    cycle_vertices = [
        (0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 0)
    ]
    rho_cycle = [rho_vertex(v) for v in cycle_vertices]
    reversed_cycle = list(reversed(cycle_vertices[:-1]))
    reversed_cycle.append(reversed_cycle[0])
    assert rho_cycle == reversed_cycle

    # Gaussian-integer 2x2 matrices:
    # X_M = [[0,1],[1,0]], U = i Z_M = diag(i,-i).
    zero, one, minus_one = (0, 0), (1, 0), (-1, 0)
    plus_i, minus_i = (0, 1), (0, -1)
    X = [[zero, one], [one, zero]]
    U = [[plus_i, zero], [zero, minus_i]]
    Uinv = [[minus_i, zero], [zero, plus_i]]
    Z = [[one, zero], [zero, minus_one]]
    Y = [[zero, minus_i], [plus_i, zero]]
    minus_I = [[minus_one, zero], [zero, minus_one]]

    assert mmul(U, U) == minus_I
    assert mmul(U, Uinv) == [[one, zero], [zero, one]]
    assert mmul(mmul(X, U), X) == Uinv
    assert mmul(mmul(U, X), Uinv) == [[zero, minus_one],
                                      [minus_one, zero]]
    assert mmul(mmul(U, Z), Uinv) == Z
    assert mmul(mmul(U, Y), Uinv) == [[zero, plus_i],
                                      [minus_i, zero]]

    return {
        "complex": {
            "vertices": len(VERTICES),
            "edges": len(EDGES),
            "removed_faces": ["x3=0", "x3=1"],
            "retained_faces": ["x1=0", "x1=1", "x2=0", "x2=1"],
            "graph_cycle_rank": graph_cycle_rank,
            "rank_retained_square_boundaries": d2_rank,
            "dim_H1_F2": h1,
            "puncture_loop_is_nontrivial": True,
        },
        "residual_symmetry": {
            "group": "C2",
            "geometry": "swap x1<->x2",
            "action_on_puncture_loop": "gamma -> gamma^{-1}",
            "logical_representation": "X_M",
            "removed_face_pair_preserved": True,
        },
        "logical_holonomy": {
            "matrix": "diag(i,-i) = i Z_M",
            "inverse": "diag(-i,i)",
            "order": 4,
            "square": "-I2",
            "conjugation_by_X": "X_M U X_M^{-1} = U^{-1}",
            "Pauli_action": {
                "X_M": "-X_M",
                "Y_M": "-Y_M",
                "Z_M": "Z_M",
            },
            "projective_gate": "Z_M",
            "noncentral": True,
        },
        "status": "EXACT_CERTIFICATE_TOPOLOGY_AND_GAUSSIAN_INTEGER_MATRIX_IDENTITIES",
        "scope_limit": (
            "This is an exact equivariant representation of the punctured "
            "complex fundamental-group symmetry relation. It does not yet "
            "supply a microscopic Hamiltonian, energy-minimizing defect, "
            "Majorana zero modes, or a physical braid protocol."
        ),
    }


def span_masks(vectors):
    span = {0}
    for v in vectors:
        span |= {x ^ v for x in tuple(span)}
    return span


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))
