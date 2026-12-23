#!/usr/bin/env python3
"""T337: exact automorphism audit for the 4x3 Adiprasito torus.

This script distinguishes:
1. the finite simplicial automorphism group of the fixed 4x3 triangulation;
2. its induced action on H_1(T^2,Z);
3. the subgroup preserving the particular T326 l.s.o.p.

The four T334 Hesse matrices are nontrivial unipotents of infinite order.
The fixed triangulation has 24 simplicial automorphisms, whose H_1 image is
{I,-I}; only the identity preserves the chosen T326 l.s.o.p. Consequently
the Hesse matrices are not induced by simplicial automorphisms of this
fixed, marked Artinian model.

This is not an obstruction to a mapping-class-group action after changing
triangulations, using correspondences, or constructing a genuine flat
connection between fibers. Those are different constructions.
Requires: sympy.
"""
from itertools import combinations
from sympy import Matrix, zeros

VERTICES = [(j, i) for i in range(3) for j in range(4)]
VID = {v: k for k, v in enumerate(VERTICES)}
N = len(VERTICES)


def build_faces():
    faces = []
    for i in range(3):
        for j in range(4):
            jp, ip = (j + 1) % 4, (i + 1) % 3
            faces.append(tuple(sorted(VID[x] for x in ((j, i), (jp, i), (jp, ip)))))
            faces.append(tuple(sorted(VID[x] for x in ((j, i), (jp, ip), (j, ip)))))
    return faces


FACES = build_faces()
FACE_SET = set(FACES)
EDGES = sorted({tuple(sorted(e)) for f in FACES for e in combinations(f, 2)})
EDGE_INDEX = {e: k for k, e in enumerate(EDGES)}
EDGE_SET = set(EDGES)


def adjacency():
    result = [set() for _ in range(N)]
    for a, b in EDGES:
        result[a].add(b)
        result[b].add(a)
    return result


ADJ = adjacency()


def enumerate_simplicial_automorphisms():
    """Backtrack over graph automorphisms, then impose triangle preservation."""
    order = list(range(N))
    mapping = {}
    used = set()
    automorphisms = []

    def visit(k):
        if k == N:
            p = tuple(mapping[i] for i in range(N))
            image_faces = {tuple(sorted(p[x] for x in face)) for face in FACE_SET}
            if image_faces == FACE_SET:
                automorphisms.append(p)
            return

        vertex = order[k]
        for image in range(N):
            if image in used:
                continue
            if all(
                ((other in ADJ[vertex]) == (mapping[other] in ADJ[image]))
                for other in mapping
            ):
                mapping[vertex] = image
                used.add(image)
                visit(k + 1)
                used.remove(image)
                del mapping[vertex]

    visit(0)
    return sorted(set(automorphisms))


def edge_chain_vector(a, b):
    """Oriented edge [a,b] in the basis with ascending endpoint order."""
    out = zeros(len(EDGES), 1)
    if a < b:
        out[EDGE_INDEX[(a, b)]] = 1
    else:
        out[EDGE_INDEX[(b, a)]] = -1
    return out


def build_homology_data():
    # Simplicial boundary C_1 -> C_0.
    d1 = zeros(N, len(EDGES))
    for k, (a, b) in enumerate(EDGES):
        d1[a, k] = -1
        d1[b, k] = 1

    # Simplicial boundary C_2 -> C_1, with each face in ascending order.
    d2 = zeros(len(EDGES), len(FACES))
    for k, (a, b, c) in enumerate(FACES):
        d2[:, k] = (
            edge_chain_vector(b, c)
            - edge_chain_vector(a, c)
            + edge_chain_vector(a, b)
        )

    # Two explicit fundamental cycles: one horizontal and one vertical.
    horizontal = zeros(len(EDGES), 1)
    for j in range(4):
        horizontal += edge_chain_vector(VID[(j, 0)], VID[((j + 1) % 4, 0)])

    vertical = zeros(len(EDGES), 1)
    for i in range(3):
        vertical += edge_chain_vector(VID[(0, i)], VID[(0, (i + 1) % 3)])

    H = Matrix.hstack(horizontal, vertical)
    assert d1 * horizontal == zeros(N, 1)
    assert d1 * vertical == zeros(N, 1)
    assert d2.rank() == 23
    assert H.rank() == 2
    assert Matrix.hstack(d2, H).rank() == 25
    assert len(EDGES) - d1.rank() - d2.rank() == 2
    return d1, d2, H


def induced_h1_matrix(permutation, d2, H):
    """Compute the exact action on H_1 in the chosen cycle basis."""
    decomposition = Matrix.hstack(d2, H)
    columns = []
    for cycle_index in range(2):
        cycle = H[:, cycle_index]
        image = zeros(len(EDGES), 1)
        for k, (a, b) in enumerate(EDGES):
            if cycle[k]:
                image += cycle[k] * edge_chain_vector(permutation[a], permutation[b])

        # Face-boundary coordinates are not unique (the fundamental
        # 2-cycle is a relation), but the final two homology coordinates are.
        solution, _parameters = decomposition.gauss_jordan_solve(image)
        homology_coordinates = solution[-2:, :]
        assert all(not entry.free_symbols for entry in homology_coordinates)
        columns.append(homology_coordinates)

    result = Matrix.hstack(*columns)
    assert result.det() in (1, -1)
    return result


def coefficient_matrix():
    columns = {}
    for j in range(4):
        columns[VID[(j, 0)]] = (
            (1, 0, 0),
            (0, 1, 0),
            (-1, 0, 0),
            (0, -1, 0),
        )[j]
        t = j + 1
        columns[VID[(j, 1)]] = (t, t * t, 1)
        t = j + 5
        columns[VID[(j, 2)]] = (t, t * t, 1)
    return Matrix([[columns[i][r] for i in range(N)] for r in range(3)])


def preserves_lsop(permutation, theta):
    """Does the variable permutation preserve the row space of Theta?"""
    permuted = Matrix([
        [theta[r, permutation[i]] for i in range(N)]
        for r in range(3)
    ])
    return Matrix.vstack(theta, permuted).rank() == 3


HESSE = (
    Matrix([[1, 0], [-3, 1]]),
    Matrix([[1, 3], [0, 1]]),
    Matrix([[-2, 3], [-3, 4]]),
    Matrix([[4, 3], [-3, -2]]),
)


def audit():
    assert len(VERTICES) == 12
    assert len(EDGES) == 36
    assert len(FACES) == 24
    assert len(FACE_SET) == 24

    automorphisms = enumerate_simplicial_automorphisms()
    assert len(automorphisms) == 24

    _d1, d2, H = build_homology_data()
    actions = [induced_h1_matrix(p, d2, H) for p in automorphisms]
    action_keys = sorted({tuple(int(x) for x in M) for M in actions})
    assert action_keys == [(-1, 0, 0, -1), (1, 0, 0, 1)]
    assert all(M.det() == 1 for M in actions)

    theta = coefficient_matrix()
    assert theta.shape == (3, 12)
    assert theta.rank() == 3
    lsop_stabilizer = [p for p in automorphisms if preserves_lsop(p, theta)]
    assert lsop_stabilizer == [tuple(range(N))]

    hesse_checks = []
    identity = Matrix.eye(2)
    for M in HESSE:
        nilpotent = M - identity
        hesse_checks.append(
            M.det() == 1
            and M.trace() == 2
            and M != identity
            and nilpotent != zeros(2, 2)
            and nilpotent * nilpotent == zeros(2, 2)
        )
    assert all(hesse_checks)
    assert all(tuple(int(x) for x in M) not in action_keys for M in HESSE)

    return {
        "triangulation_f_vector": [12, 36, 24],
        "simplicial_automorphism_group_order": len(automorphisms),
        "simplicial_automorphism_group_elements": [list(p) for p in automorphisms],
        "H1_rank": 2,
        "H1_basis": [
            "horizontal cycle through row i=0",
            "vertical cycle through column j=0",
        ],
        "induced_H1_image": [
            [[-1, 0], [0, -1]],
            [[1, 0], [0, 1]],
        ],
        "H1_action_multiplicities": {
            "identity": sum(M == identity for M in actions),
            "minus_identity": sum(M == -identity for M in actions),
        },
        "chosen_T326_LSOP_stabilizer_order": len(lsop_stabilizer),
        "chosen_T326_LSOP_stabilizer": [list(lsop_stabilizer[0])],
        "T334_Hesse_nontrivial_unipotent_checks": hesse_checks,
        "Hesse_matrices_induced_by_fixed_simplicial_automorphisms": False,
        "Hesse_matrices_induced_on_fixed_T326_Artinian_quotient": False,
        "classification": "EXACT_OBSTRUCTION_FOR_FIXED_MARKED_TRIANGULATION_AND_LSOP",
        "scope": (
            "Does not rule out mapping-class transport after subdivision, "
            "changing triangulations, correspondences, or a separately "
            "constructed Gauss-Manin connection."
        ),
    }


def main():
    result = audit()
    for key, value in result.items():
        print(f"{key}={value}")
    print("PASS")


if __name__ == "__main__":
    main()
