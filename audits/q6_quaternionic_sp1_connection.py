#!/usr/bin/env python3
"""Exact Sp(1) edge connection and square holonomy audit on Q6.

Quaternionic fibre vectors are acted on by right multiplication. This
commutes with the existing left quaternionic action, so the left H-structure
is parallel. A homogeneous link assignment q_1=i, q_2=j, q_3=...=q_6=1
has central plaquette holonomy -1 on the 16 faces of coordinate plane (1,2)
and identity on the other 224 faces.
"""

BASIS = ("1", "i", "j", "k")
# Quaternion product table: basis labels map to indices 0,1,2,3.
PRODUCT = (
    ( 1,  1,  1,  1),  # signs are handled separately below
)
# Each basis product is (sign, basis-index).
MUL = {
    (0, 0): ( 1, 0), (0, 1): ( 1, 1), (0, 2): ( 1, 2), (0, 3): ( 1, 3),
    (1, 0): ( 1, 1), (1, 1): (-1, 0), (1, 2): ( 1, 3), (1, 3): (-1, 2),
    (2, 0): ( 1, 2), (2, 1): (-1, 3), (2, 2): (-1, 0), (2, 3): ( 1, 1),
    (3, 0): ( 1, 3), (3, 1): ( 1, 2), (3, 2): (-1, 1), (3, 3): (-1, 0),
}


def qmul(a, b):
    """Multiply sparse unit quaternions (sign, basis-index)."""
    sa, ia = a
    sb, ib = b
    s, i = MUL[(ia, ib)]
    return sa * sb * s, i


def qinv(q):
    s, i = q
    return (s, i) if i == 0 else (-s, i)


def right_matrix(q):
    """Integer matrix of v -> v*q in basis (1,i,j,k), column convention."""
    out = [[0] * 4 for _ in range(4)]
    for col in range(4):
        sign, idx = qmul((1, col), q)
        out[idx][col] = sign
    return out


def left_matrix(q):
    """Integer matrix of v -> q*v in basis (1,i,j,k)."""
    out = [[0] * 4 for _ in range(4)]
    for col in range(4):
        sign, idx = qmul(q, (1, col))
        out[idx][col] = sign
    return out


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def is_identity(a):
    return a == eye(len(a))


def link_quaternions():
    return ((1, 1), (1, 2), (1, 0), (1, 0), (1, 0), (1, 0))


def plaquette_holonomy(qr, qs):
    """Holonomy for x -> x+e_r -> x+e_r+e_s -> x+e_s -> x."""
    # Operators act sequentially on column vectors: right products compose
    # in the same path order q_r q_s q_r^{-1} q_s^{-1}.
    tr, ts = right_matrix(qr), right_matrix(qs)
    tri, tsi = right_matrix(qinv(qr)), right_matrix(qinv(qs))
    return matmul(tsi, matmul(tri, matmul(ts, tr)))


def run_audit():
    qdirs = link_quaternions()
    left_generators = (left_matrix((1, 1)), left_matrix((1, 2)),
                       left_matrix((1, 3)))
    # Every link preserves the left quaternionic structure:
    # R_q L_a = L_a R_q, exactly over Z.
    for q in qdirs:
        right = right_matrix(q)
        for left in left_generators:
            assert matmul(right, left) == matmul(left, right)

    face_count = 0
    nontrivial = 0
    identity = 0
    by_plane = {}
    minus_identity = scale(-1, eye(4))
    for r in range(6):
        for s in range(r + 1, 6):
            hol = plaquette_holonomy(qdirs[r], qdirs[s])
            # There are 2^(6-2)=16 square faces in each coordinate plane.
            count = 0
            for x in range(64):
                if ((x >> r) & 1) or ((x >> s) & 1):
                    continue
                count += 1
                face_count += 1
                if hol == eye(4):
                    identity += 1
                else:
                    nontrivial += 1
                    assert hol == minus_identity
            assert count == 16
            by_plane[f"{r + 1}{s + 1}"] = {
                "faces": count,
                "holonomy": "−I4" if hol == minus_identity else "I4",
            }

    assert face_count == 240
    assert nontrivial == 16
    assert identity == 224
    return {
        "edge_links_in_Sp1": "PASS",
        "left_quaternionic_structure_parallel": "PASS",
        "plaquette_count": face_count,
        "nontrivial_plaquettes": nontrivial,
        "identity_plaquettes": identity,
        "nontrivial_holonomy": "−I4",
        "nontrivial_coordinate_plane": "12",
        "faces_per_coordinate_plane": 16,
        "plane_holonomies": by_plane,
        "arithmetic": "exact integer matrices; no floating point",
    }


if __name__ == "__main__":
    print(run_audit())
