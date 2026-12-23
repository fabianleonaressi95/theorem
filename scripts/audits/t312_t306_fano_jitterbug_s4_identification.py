#!/usr/bin/env python3
"""Exact cross-audit: T306 local Fano S4 representation = T312 panel rotations.

The four affine points of AGL(2,2) label the four unoriented tetrahedral
axes. Their point stabilizers S3 preserve an axis line; the even C3 subgroup
fixes its orientation. Odd elements reverse the oriented axis. All arithmetic
is exact (integers/Fractions); no external dependencies.
"""
from fractions import Fraction as F
from itertools import permutations, product

AFFINE_POINTS = tuple(product((0, 1), repeat=2))
TETRA = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
PHASE_INDEX = {(2, 0): 0, (1, 3): 1, (-1, 3): 2,
               (-2, 0): 3, (-1, -3): 4, (1, -3): 5}


def sign(p):
    inv = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4))
    return -1 if inv % 2 else 1


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3))
                       for j in range(3)) for i in range(3))


def inverse3(a):
    aug = [[F(a[i][j]) for j in range(3)] +
           [F(int(i == j)) for j in range(3)] for i in range(3)]
    for k in range(3):
        pivot = next(i for i in range(k, 3) if aug[i][k])
        aug[k], aug[pivot] = aug[pivot], aug[k]
        scale = aug[k][k]
        aug[k] = [x / scale for x in aug[k]]
        for i in range(3):
            if i != k:
                scale = aug[i][k]
                aug[i] = [aug[i][j] - scale * aug[k][j]
                          for j in range(6)]
    return tuple(tuple(aug[i][j + 3] for j in range(3))
                 for i in range(3))


def tetra_rotation(p, vertex_inverse):
    # Q_p sends tetra vertex i to vertex p(i); rho(p)=sgn(p) Q_p.
    w = tuple(tuple(TETRA[p[j]][i] for j in range(3)) for i in range(3))
    q = matmul(w, vertex_inverse)
    return tuple(tuple(F(sign(p)) * x for x in row) for row in q)


def determinant(a):
    return (a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0]))


def mat_vec(a, v):
    return tuple(sum(a[i][j] * v[j] for j in range(3))
                 for i in range(3))


def phase_data(rotation, u):
    up = mat_vec(rotation, u)
    e1 = (-u[1], u[0], 0)
    e1_target = (-up[1], up[0], 0)
    e2_target = (-up[2]*up[0], -up[2]*up[1], 2)
    moved_e1 = mat_vec(rotation, e1)
    c2 = sum(x*y for x, y in zip(moved_e1, e1_target))
    s = sum(x*y for x, y in zip(moved_e1, e2_target))
    return up, PHASE_INDEX[(c2, s)]


def cube_rotations():
    out = set()
    for p in permutations(range(3)):
        inv = sum(p[i] > p[j] for i in range(3)
                  for j in range(i + 1, 3))
        for signs in product((-1, 1), repeat=3):
            if (-1 if inv % 2 else 1) * signs[0]*signs[1]*signs[2] == 1:
                out.add(tuple(tuple(signs[i] if p[i] == j else 0
                                     for j in range(3)) for i in range(3)))
    return out


def audit():
    perms = tuple(permutations(range(4)))
    basis = tuple(tuple(TETRA[j][i] for j in range(3)) for i in range(3))
    basis_inv = inverse3(basis)
    rho = {p: tetra_rotation(p, basis_inv) for p in perms}
    rotations = set(rho.values())

    # This is exactly the same proper-rotation group used by T312.
    assert len(rotations) == 24
    assert rotations == cube_rotations()
    assert all(determinant(r) == 1 for r in rotations)
    assert all(all(sum(abs(x) for x in row) == 1 for row in r)
               for r in rotations)

    # Verify the full phase cocycle on the four affine-point / axis labels.
    phase_checks = 0
    for p in perms:
        for q in perms:
            pq = tuple(p[q[i]] for i in range(4))
            for i, u in enumerate(TETRA):
                qu, tq = phase_data(rho[q], u)
                pqu, tp = phase_data(rho[p], qu)
                direct, t_direct = phase_data(rho[pq], u)
                assert direct == pqu
                assert t_direct == (tp + tq) % 6
                assert direct == tuple(sign(pq) * x for x in TETRA[pq[i]])
                phase_checks += 1

    axis_line_stabilizers = []
    oriented_stabilizers = []
    axis_phase_data = []
    for i, u in enumerate(TETRA):
        point_stab = tuple(p for p in perms if p[i] == i)
        even = tuple(p for p in point_stab if sign(p) == 1)
        odd = tuple(p for p in point_stab if sign(p) == -1)
        assert len(point_stab) == 6 and len(even) == len(odd) == 3

        even_phases, odd_phases = [], []
        for p in even:
            up, t = phase_data(rho[p], u)
            assert up == u and t % 2 == 0
            even_phases.append(t)
        for p in odd:
            up, t = phase_data(rho[p], u)
            assert up == tuple(-x for x in u) and t % 2 == 1
            odd_phases.append(t)

        assert sorted(even_phases) == [0, 2, 4]
        assert sorted(odd_phases) == [1, 3, 5]
        axis_line_stabilizers.append(frozenset(rho[p] for p in point_stab))
        oriented_stabilizers.append(frozenset(rho[p] for p in even))
        axis_phase_data.append({
            "axis_index": i,
            "affine_point": AFFINE_POINTS[i],
            "unoriented_axis_stabilizer_order": len(point_stab),
            "oriented_axis_stabilizer_order": len(even),
            "orientation_preserving_phases_pi_over_3": sorted(even_phases),
            "orientation_reversing_phases_pi_over_3": sorted(odd_phases),
        })

    assert len(set(axis_line_stabilizers)) == 4
    assert len(set(oriented_stabilizers)) == 4

    # Each affine point's S3 stabilizer is the stabilizer of the matching
    # unoriented tetrahedral axis; its A3 subgroup fixes each orientation.
    all_axis_line = set().union(*axis_line_stabilizers)
    all_oriented = set().union(*oriented_stabilizers)
    assert len(all_axis_line) == 15
    assert len(all_oriented) == 9  # identity plus two nontrivial rotations per axis line

    return {
        "status": "PASS",
        "T306_local_S4_order": 24,
        "T312_proper_cube_rotation_order": 24,
        "same_SO3_matrix_group": True,
        "affine_points_identified_with_unoriented_tetrahedral_axes": 4,
        "S3_axis_line_stabilizer_order": 6,
        "C3_oriented_axis_stabilizer_order": 3,
        "even_phase_indices": [0, 2, 4],
        "odd_phase_indices": [1, 3, 5],
        "four_distinct_axis_line_stabilizers": len(set(axis_line_stabilizers)),
        "union_of_four_S3_axis_stabilizers": len(all_axis_line),
        "four_distinct_oriented_C3_subgroups": len(set(oriented_stabilizers)),
        "S4_phase_cocycle_checks": phase_checks,
        "axis_audits": axis_phase_data,
        "interpretation": (
            "For each local Fano S4 fibre, the four AGL(2,2) affine points "
            "label the four unoriented tetrahedral axes. S3 preserves each "
            "axis line; its even C3 subgroup fixes orientation, while odd "
            "elements reverse it with the odd pi/3 phase shifts."
        ),
    }


if __name__ == "__main__":
    audit_result = audit()
    print("T312 T306–Jitterbug local S4 identification: PASS")
    for key, value in audit_result.items():
        print(f"{key}: {value}")
