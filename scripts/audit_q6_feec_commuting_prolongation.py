"""Exact lowest-order tensor-product FEEC prolongation on the Q6 2-skeleton.

The coarse object is the original 64/192/240 cubical 2-skeleton.  Its
standard n-by-n face subdivision is built by
scripts.audit_q6_singular_feec_refinement.  P0, P1 and P2 below are
integer-scaled (by n**2) bilinear / Nedelec / face-flux prolongations.
The two commuting identities are checked over integers; no metric,
Hodge-star, compactness or continuum-convergence claim is made.
"""
from __future__ import annotations

from itertools import combinations
import numpy as np
from scipy.sparse import coo_matrix

try:
    from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
except ModuleNotFoundError:  # direct execution: scripts/ is sys.path[0]
    from audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement


def _varying_axes(vertices):
    return tuple(i for i in range(6)
                 if len({v[i] for v in vertices}) > 1)


def _edge_id(edge_index, fixed, axis):
    lo = list(fixed)
    hi = list(fixed)
    lo[axis], hi[axis] = 0, 1
    a, b = tuple(lo), tuple(hi)
    return edge_index[(a, b) if a < b else (b, a)]


def _face_id(face_index, axes, fixed):
    return face_index[(tuple(axes), tuple(fixed))]


def build_commuting_prolongations(n: int = 2):
    """Return coarse/fine complexes and exact integer-scaled P0,P1,P2.

    Actual FEEC prolongations are Pk/n**2.  A fine edge value is the
    integral of the lowest-order tensor-product Nedelec interpolant;
    a fine face flux is the parent coarse flux divided by n**2.
    """
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ValueError("n must be a positive integer")
    coarse = build_q6_two_skeleton_refinement(1)
    fine = build_q6_two_skeleton_refinement(n)

    vertex_index = {v: i for i, v in enumerate(coarse.vertices)}
    edge_index = {e: i for i, e in enumerate(coarse.edges)}
    face_index = {}
    for fid, face in enumerate(coarse.faces):
        axes = _varying_axes(face)
        fixed_axes = [a for a in range(6) if a not in axes]
        fixed = tuple(face[0][a] for a in fixed_axes)
        face_index[(axes, fixed)] = fid

    # P0: bilinear Q1 interpolation on any incident original square.
    r0, c0, v0 = [], [], []
    for row, vertex in enumerate(fine.vertices):
        interior = [a for a, x in enumerate(vertex) if 0 < x < n]
        if len(interior) == 2:
            i, j = interior
        elif len(interior) == 1:
            i = interior[0]
            j = next(a for a in range(6) if a != i)
        else:
            i, j = 0, 1
        axes = (i, j)
        fixed_axes = [a for a in range(6) if a not in axes]
        fixed = tuple(vertex[a] // n for a in fixed_axes)
        x, y = vertex[i], vertex[j]
        corners = []
        for bi, bj, weight in (
            (0, 0, (n-x)*(n-y)), (1, 0, x*(n-y)),
            (1, 1, x*y), (0, 1, (n-x)*y),
        ):
            q = list(vertex)
            q[i], q[j] = bi, bj
            for a in fixed_axes:
                q[a] = fixed[a if False else fixed_axes.index(a)]
            corners.append((vertex_index[tuple(q)], weight))
        for col, value in corners:
            if value:
                r0.append(row); c0.append(col); v0.append(value)

    # P1: tensor-product lowest-order Nedelec interpolation, integrated
    # over each fine edge.  Choose any transverse axis; shared-edge traces
    # make the result independent of that choice.
    r1, c1, v1 = [], [], []
    for row, (a, b) in enumerate(fine.edges):
        axis = next(k for k in range(6) if a[k] != b[k])
        transverse = [k for k in range(6) if k != axis and 0 < a[k] < n]
        j = transverse[0] if transverse else next(k for k in range(6) if k != axis)
        fixed_axes = [k for k in range(6) if k not in (axis, j)]
        fixed = [0] * 6
        for k in fixed_axes:
            fixed[k] = a[k] // n
        y = a[j]
        f0 = _edge_id(edge_index, fixed, axis)
        fixed1 = fixed.copy(); fixed1[j] = 1
        f1 = _edge_id(edge_index, fixed1, axis)
        w0, w1 = n-y, y
        if w0:
            r1.append(row); c1.append(f0); v1.append(w0)
        if w1:
            r1.append(row); c1.append(f1); v1.append(w1)

    # P2: constant 2-form on each parent square; integral flux is split
    # equally among n**2 children, hence n**2 * P2 has entries 1.
    r2, c2, v2 = [], [], []
    for row, face in enumerate(fine.faces):
        axes = _varying_axes(face)
        fixed_axes = [k for k in range(6) if k not in axes]
        fixed = tuple(face[0][k] // n for k in fixed_axes)
        col = _face_id(face_index, axes, fixed)
        r2.append(row); c2.append(col); v2.append(1)

    shape0 = (len(fine.vertices), len(coarse.vertices))
    shape1 = (len(fine.edges), len(coarse.edges))
    shape2 = (len(fine.faces), len(coarse.faces))
    P0 = coo_matrix((np.asarray(v0, dtype=np.int64), (r0, c0)), shape=shape0).tocsr()
    P1 = coo_matrix((np.asarray(v1, dtype=np.int64), (r1, c1)), shape=shape1).tocsr()
    P2 = coo_matrix((np.asarray(v2, dtype=np.int64), (r2, c2)), shape=shape2).tocsr()
    return coarse, fine, P0, P1, P2


def audit(n_values=(2, 3, 4)):
    rows = []
    for n in n_values:
        coarse, fine, P0, P1, P2 = build_commuting_prolongations(int(n))
        c0 = fine.d0 @ P0 - P1 @ coarse.d0
        c1 = fine.d1 @ P1 - P2 @ coarse.d1
        rows.append({
            "n": int(n),
            "coarse_counts": list(coarse.cell_counts),
            "fine_counts": list(fine.cell_counts),
            "P_shapes": [list(P.shape) for P in (P0, P1, P2)],
            "integer_scaled_by_n_squared": True,
            "d0_P0_equals_P1_d0": c0.nnz == 0,
            "d1_P1_equals_P2_d1": c1.nnz == 0,
            "commutator_nnz": [int(c0.nnz), int(c1.nnz)],
        })
    return {
        "model": "lowest-order tensor-product FEEC prolongation on singular Q6 2-skeleton",
        "status": "exact commuting interpolation; metric and continuum convergence open",
        "rows": rows,
        "all_commuting_checks_passed": all(
            r["d0_P0_equals_P1_d0"] and r["d1_P1_equals_P2_d1"] for r in rows
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))
