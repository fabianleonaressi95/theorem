#!/usr/bin/env python3
"""Exact rational rank certificate for Stachel's 20-body M_O revolute Jacobian.
Standard library only; reference configuration t=1/2.
"""
from __future__ import annotations
from fractions import Fraction
from itertools import combinations, product
import json

def zeros(m, n):
    return [[0 for _ in range(n)] for _ in range(m)]

def skew(v):
    x, y, z = v
    return [[0, -z, y], [z, 0, -x], [-y, x, 0]]

def build_exact_jacobian():
    faces = list(product((1, -1), repeat=3))
    body_ids = ([("dap", i) for i in range(12)] +
                [("panel", f) for f in faces])
    body_index = {body: i for i, body in enumerate(body_ids)}
    panel_origins = {f: tuple(Fraction(2*x, 3) for x in f) for f in faces}
    specs = []
    for i, j in combinations(range(3), 2):
        k = ({0, 1, 2} - {i, j}).pop()
        for si, sj in product((1, -1), repeat=2):
            fa, fb = [None]*3, [None]*3
            fa[i] = fb[i] = si
            fa[j] = fb[j] = sj
            fa[k], fb[k] = 1, -1
            P = [0, 0, 0]
            P[i], P[j] = si, sj
            specs.append((i, j, si, sj, tuple(P), tuple(fa), tuple(fb)))

    J, row0 = zeros(120, 120), 0
    for dap_id, (_i, _j, _si, _sj, P, fa, fb) in enumerate(specs):
        for face in (fa, fb):
            pc = 6*body_index[("panel", face)]
            dc = 6*body_index[("dap", dap_id)]
            r = tuple(Fraction(P[k])-panel_origins[face][k] for k in range(3))
            S = skew(r)
            for k in range(3):
                J[row0+k][pc+k] = 3
                for ell in range(3):
                    J[row0+k][pc+3+ell] = -3*S[k][ell]
                J[row0+k][dc+k] = -3
            sx, sy, sz = face
            q1 = (0, sz, -sy)
            q2 = (-(sy*sy+sz*sz), sx*sy, sx*sz)
            for ell in range(3):
                J[row0+3][pc+3+ell] = 3*q1[ell]
                J[row0+3][dc+3+ell] = -3*q1[ell]
                J[row0+4][pc+3+ell] = 3*q2[ell]
                J[row0+4][dc+3+ell] = -3*q2[ell]
            row0 += 5
    assert row0 == 120
    return J, body_ids, body_index, panel_origins, specs

def pivot_columns(A):
    B = [[Fraction(x) for x in row] for row in A]
    m, n, pivots, r = len(B), len(B[0]), [], 0
    for c in range(n):
        p = next((i for i in range(r, m) if B[i][c]), None)
        if p is None:
            continue
        B[r], B[p] = B[p], B[r]
        pivot = B[r][c]
        B[r] = [x/pivot for x in B[r]]
        for i in range(m):
            if i != r and B[i][c]:
                factor = B[i][c]
                B[i] = [x-factor*y for x, y in zip(B[i], B[r])]
        pivots.append(c)
        r += 1
        if r == m:
            break
    return pivots

def exact_rank(A):
    return len(pivot_columns(A))

def determinant_bareiss(A):
    B, n = [list(map(int, row)) for row in A], len(A)
    sign, previous = 1, 1
    for k in range(n-1):
        p = next((i for i in range(k, n) if B[i][k]), None)
        if p is None:
            return 0
        if p != k:
            B[k], B[p] = B[p], B[k]
            sign = -sign
        pivot = B[k][k]
        for i in range(k+1, n):
            for j in range(k+1, n):
                numerator = B[i][j]*pivot-B[i][k]*B[k][j]
                assert numerator % previous == 0
                B[i][j] = numerator//previous
            B[i][k] = 0
        previous = pivot
    return sign*B[-1][-1] if n else 1

def mat_vec(A, v):
    return [sum(a*x for a, x in zip(row, v)) for row in A]

def build_modes(body_ids, body_index, panel_origins, specs):
    G = zeros(120, 6)
    for body in body_ids:
        idx = body_index[body]
        origin = specs[body[1]][4] if body[0] == "dap" else panel_origins[body[1]]
        S = skew(origin)
        for k in range(3):
            G[6*idx+k][k] = 1
        for i in range(3):
            for j in range(3):
                G[6*idx+i][3+j] = -S[i][j]
            G[6*idx+3+i][3+i] = 1
    tangent = [0]*120
    for dap_id, (i, j, si, sj, _P, _fa, _fb) in enumerate(specs):
        if (i, j) == (0, 2):
            tangent[6*dap_id+i], tangent[6*dap_id+j] = 2*si, -2*sj
        else:
            tangent[6*dap_id+i], tangent[6*dap_id+j] = -2*si, 2*sj
    for face in product((1, -1), repeat=3):
        idx = 6*body_index[("panel", face)]
        parity = face[0]*face[1]*face[2]
        for k in range(3):
            tangent[idx+3+k] = 2*parity*face[k]
    return G, tangent

def transpose(A):
    return [list(row) for row in zip(*A)]

def select(A, rows, cols):
    return [[A[i][j] for j in cols] for i in rows]

def audit():
    J, body_ids, body_index, panel_origins, specs = build_exact_jacobian()
    cols, rows = pivot_columns(J), pivot_columns(transpose(J))
    rank = len(cols)
    det_minor = determinant_bareiss(select(J, rows, cols))
    G, tangent = build_modes(body_ids, body_index, panel_origins, specs)
    rigid_columns = [[G[i][k] for i in range(120)] for k in range(6)]
    assert all(all(x == 0 for x in mat_vec(J, col)) for col in rigid_columns)
    assert all(x == 0 for x in mat_vec(J, tangent))
    mode_rank = exact_rank([G[i]+[tangent[i]] for i in range(120)])
    assert len(body_ids) == 20 and len(specs) == 12
    assert len(J) == len(J[0]) == 120
    assert rank == 113 and det_minor != 0
    assert exact_rank(G) == 6 and mode_rank == 7
    return {
        "status": "PASS",
        "matrix": "120x120 integer-scaled revolute constraint Jacobian",
        "model": "8 triangular panel bodies + 12 DAP bodies + 24 panel-DAP revolute incidences",
        "reference_configuration": "M_O, t=1/2",
        "exact_rank_over_Q": rank,
        "exact_nullity": 120-rank,
        "nonzero_113x113_minor_determinant": str(det_minor),
        "six_global_SE3_modes_in_kernel": True,
        "exact_internal_branch_tangent_in_kernel": True,
        "rank_of_six_rigid_modes_plus_branch_tangent": mode_rank,
        "interpretation": "Nullity 7 = six global rigid motions plus one non-rigid instantaneous mechanism direction.",
        "epistemic_status": "EXACT_RATIONAL_CERTIFICATE_AT_REFERENCE_CONFIGURATION_ONLY"
    }

if __name__ == "__main__":
    print(json.dumps(audit(), indent=2))
