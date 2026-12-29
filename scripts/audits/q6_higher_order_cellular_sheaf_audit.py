#!/usr/bin/env python3
"""Exact incidence audit for the 2-skeleton of the 6-cube Q6.

This is the flat cellular-sheaf baseline: the same fibre V=Q^d is assigned
to every cell and every restriction map is the identity.  The script builds
the integer cellular coboundaries d0:C0->C1 and d1:C1->C2, checks d1*d0=0
over Z, and computes modular ranks as reproducible rank certificates.

Curved edge transports are deliberately NOT called a cellular sheaf unless
their edge-to-face restrictions satisfy the face-poset composition laws.
"""
from __future__ import annotations
import json
from pathlib import Path

N = 6
PRIMES = (101, 103, 107)


def vertices():
    return list(range(1 << N))


def edge_list():
    # Positively oriented edge (u, u+e_k), with bit k of u equal to zero.
    return [(u, k) for u in vertices() for k in range(N)
            if not (u & (1 << k))]


def face_list():
    # Positively oriented square (u; i,j), i<j, with both base bits zero.
    return [(u, i, j) for u in vertices() for i in range(N)
            for j in range(i + 1, N)
            if not (u & (1 << i)) and not (u & (1 << j))]


def sparse_rows(ncols, rows):
    out = [dict() for _ in rows]
    for r, entries in enumerate(rows):
        for c, value in entries:
            if value:
                out[r][c] = out[r].get(c, 0) + value
    return out


def build_incidence():
    edges = edge_list()
    faces = face_list()
    eidx = {edge: i for i, edge in enumerate(edges)}

    # (d0 f)(u,k) = f(u+e_k)-f(u)
    d0 = sparse_rows(64, [
        [(u, -1), (u ^ (1 << k), 1)] for u, k in edges
    ])

    # (d1 a)(u;i,j) = a_i(u) + a_j(u+e_i)
    #                  - a_i(u+e_j) - a_j(u)
    d1_rows = []
    for u, i, j in faces:
        ui = u ^ (1 << i)
        uj = u ^ (1 << j)
        d1_rows.append([
            (eidx[(u, i)], 1),
            (eidx[(ui, j)], 1),
            (eidx[(uj, i)], -1),
            (eidx[(u, j)], -1),
        ])
    d1 = sparse_rows(len(edges), d1_rows)
    return edges, faces, d0, d1


def compose_is_zero(d1, d0):
    # Sparse exact integer multiplication; no floating-point arithmetic.
    for row in d1:
        acc = {}
        for edge_col, a in row.items():
            for vertex_col, b in d0[edge_col].items():
                acc[vertex_col] = acc.get(vertex_col, 0) + a * b
        if any(acc.values()):
            return False
    return True


def rank_mod(rows, ncols, p):
    # Dense modular Gaussian elimination; matrices are at most 240 x 192.
    a = [[0] * ncols for _ in rows]
    for i, row in enumerate(rows):
        for j, value in row.items():
            a[i][j] = value % p
    m, n = len(a), ncols
    rank = 0
    for col in range(n):
        pivot = next((r for r in range(rank, m) if a[r][col] % p), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for r in range(m):
            if r != rank and a[r][col]:
                q = a[r][col]
                a[r] = [(x - q * y) % p for x, y in zip(a[r], a[rank])]
        rank += 1
        if rank == m:
            break
    return rank


def main():
    edges, faces, d0, d1 = build_incidence()
    assert len(edges) == 192
    assert len(faces) == 240
    assert compose_is_zero(d1, d0), "d1*d0 is nonzero over Z"

    ranks = {
        str(p): {
            "rank_d0_mod_p": rank_mod(d0, 64, p),
            "rank_d1_mod_p": rank_mod(d1, 192, p),
        } for p in PRIMES
    }
    assert all(v["rank_d0_mod_p"] == 63 for v in ranks.values())
    assert all(v["rank_d1_mod_p"] == 129 for v in ranks.values())

    # Cellular sheaf with constant stalk V=Q^d and identity restrictions:
    # coboundaries are d0 tensor I_d and d1 tensor I_d.
    dimensions = {}
    for d in (1, 2, 3, 4):
        dimensions[str(d)] = {
            "C0": 64 * d, "C1": 192 * d, "C2": 240 * d,
            "rank_d0": 63 * d, "rank_d1": 129 * d,
            "betti_0": d, "betti_1": 0, "betti_2": 111 * d,
            "euler_characteristic": 112 * d,
        }

    result = {
        "audit": "Q6_HIGHER_ORDER_CELLULAR_SHEAF_FLAT_BASELINE",
        "status": "EXACT_CERTIFICATE",
        "carrier": "2-skeleton of the 6-cube",
        "cell_counts": {"vertices": 64, "edges": 192, "squares": 240},
        "coboundary_convention": {
            "d0": "(d0 f)(u,k)=f(u+e_k)-f(u)",
            "d1": "(d1 a)(u;i,j)=a_i(u)+a_j(u+e_i)-a_i(u+e_j)-a_j(u)",
        },
        "checks": {
            "d1_d0_zero_over_Z": True,
            "rank_certificates_mod_primes": ranks,
            "rational_ranks_justification": (
                "rank d0=63 from connectedness; rank d1=129 from H1=0 "
                "for the 2-skeleton of the 6-cube (simply connected), "
                "together with dim C1=192."
            ),
        },
        "constant_cellular_sheaf_identity_restrictions": {
            "fibre": "Q^d on every cell",
            "restriction_maps": "identity for every cell inclusion",
            "dimensions_by_stalk_rank": dimensions,
        },
        "scope_warning": (
            "This certifies the flat cellular-sheaf baseline only. A non-flat "
            "edge connection with nontrivial face holonomy is a curved discrete "
            "connection/covariant coboundary, not a cellular sheaf differential "
            "unless face-poset composition compatibility is restored."
        ),
    }
    out = Path(__file__).resolve().parents[2] / "audits" / "Q6_HIGHER_ORDER_CELLULAR_SHEAF.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
