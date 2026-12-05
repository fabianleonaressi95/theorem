"""Interval rank certificate for the ideal Stachel M_O hinge Jacobian.

The normalized floating-point Jacobian is replaced by a polynomially
row/column-equivalent matrix. A finite cover of [1/4,3/4] is then certified
using local 113x113 minors and an interval Neumann criterion:
||I - B A(t)||_infinity < 1 implies A(t) is nonsingular.

This uses outward-rounded mpmath interval arithmetic. Each interval has its
own midpoint-selected minor; this is a finite minor atlas, not one globally
fixed minor. A PASS certifies rank >=113 on the whole closed interval.
An exact geometric argument in the report gives rank <=113 there.
"""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path
import sys
import time

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.linalg import qr

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

T = sp.symbols("t")
N = 120
RANK_TARGET = 113
LOWER, UPPER = sp.Rational(1, 4), sp.Rational(3, 4)
S2 = 3*T**2 - 3*T + 1


def cross(a, b):
    return sp.Matrix([
        a[1]*b[2] - a[2]*b[1],
        a[2]*b[0] - a[0]*b[2],
        a[0]*b[1] - a[1]*b[0],
    ])


def skew(v):
    x, y, z = v
    return sp.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def build_polynomial_jacobian():
    """Build polynomial hinge rows and verify exact Stachel identities."""
    signs = list(itertools.product((1, -1), repeat=3))
    face_data = {}
    geometry_checks = []
    for sx, sy, sz in signs:
        vertices = [
            sp.Matrix([sx*(1-T), sy*T, 0]),
            sp.Matrix([0, sy*(1-T), sz*T]),
            sp.Matrix([sx*T, 0, sz*(1-T)]),
        ]
        centroid = sum(vertices, sp.zeros(3, 1)) / 3
        normal = cross(vertices[1]-vertices[0], vertices[2]-vertices[0])
        orient_expr = sp.factor(normal.subs(T, sp.Rational(1, 2)).dot(
            centroid.subs(T, sp.Rational(1, 2))))
        orient = 1 if orient_expr > 0 else -1
        normal = sp.simplify(orient*normal)
        expected_normal = S2 * sp.Matrix([sx, sy, sz])
        if any(sp.expand(normal[q]-expected_normal[q]) != 0 for q in range(3)):
            raise AssertionError(f"face-normal identity failed for {(sx, sy, sz)}")

        edge = vertices[1]-vertices[0]
        edge_turn = cross(edge, edge.diff(T))
        expected_turn = sp.Matrix([sy*sz, sx*sz, sx*sy])
        if any(sp.expand(edge_turn[q]-expected_turn[q]) != 0 for q in range(3)):
            raise AssertionError(f"panel-frame turning identity failed for {(sx, sy, sz)}")

        face_data[(sx, sy, sz)] = (centroid, normal)
        geometry_checks.append({
            "face": [sx, sy, sz],
            "normal_identity": "n_f(t) = (3t^2-3t+1) (sx,sy,sz)",
            "edge_turn_cross": [int(x) for x in expected_turn],
        })

    joints = []
    for i, j in itertools.combinations(range(3), 2):
        k = ({0, 1, 2} - {i, j}).pop()
        for si, sj in itertools.product((1, -1), repeat=2):
            edge_t = (1-T) if (i, j) == (0, 2) else T
            P = sp.zeros(3, 1)
            P[i] = (1-edge_t)*si
            P[j] = edge_t*sj
            fa, fb = [None]*3, [None]*3
            fa[i], fa[j], fa[k] = si, sj, 1
            fb[i], fb[j], fb[k] = si, sj, -1
            joints.append((P, tuple(fa), tuple(fb)))

    body_ids = [("dap", i) for i in range(len(joints))]
    body_ids += [("panel", f) for f in sorted(face_data)]
    body_index = {key: i for i, key in enumerate(body_ids)}
    J = sp.zeros(N, N)
    row = 0
    reference_records = []

    for joint_index, (P, fa, fb) in enumerate(joints):
        dap = body_index[("dap", joint_index)]
        for face in (fa, fb):
            panel = body_index[("panel", face)]
            centroid, normal = face_data[face]
            rel = P - centroid

            # Point rows: remove the common sqrt(2)*s(t) lever-arm denominator
            # by a nonzero row scaling and inverse translational-column scaling.
            lever = skew(rel)
            for q in range(3):
                J[row+q, 6*panel+q] = 1
                for c in range(3):
                    J[row+q, 6*panel+3+c] = -lever[q, c]
                J[row+q, 6*dap+q] = -1

            # The fixed reference is never parallel to n_f(t), since every
            # component of n_f is +/- S2 and S2 >= 1/4 on the target interval.
            nmid = np.array([float(x.subs(T, sp.Rational(1, 2))) for x in normal])
            ref = sp.Matrix([0, 1, 0]) if abs(nmid[0]) > 0.8*np.linalg.norm(nmid) else sp.Matrix([1, 0, 0])
            q1 = cross(normal, ref)
            q2 = cross(normal, q1)
            reference_records.append({
                "face": list(face),
                "reference": [int(x) for x in ref],
            })
            for qvec in (q1, q2):
                for c in range(3):
                    J[row+3, 6*panel+3+c] = qvec[c]
                    J[row+3, 6*dap+3+c] = -qvec[c]
                row += 1
            row += 3

    assert row == N
    return J, reference_records, geometry_checks


def to_poly_matrix(J):
    result = [[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            expr = sp.expand(J[i, j])
            if expr == 0:
                result[i][j] = ()
            else:
                p = sp.Poly(expr, T, domain=sp.QQ)
                result[i][j] = tuple((int(k), sp.Rational(c)) for (k,), c in p.terms())
    return result


def eval_float(poly, x):
    return sum(float(c) * x**k for k, c in poly)


def eval_interval(poly, x):
    value = mp.iv.mpf([0, 0])
    for k, c in poly:
        coeff = mp.iv.mpf(str(c.p)) / mp.iv.mpf(str(c.q))
        value += coeff * (x**k)
    return value


def derivative_poly(poly):
    return tuple((k-1, c*k) for k, c in poly if k > 0)


def endpoints(x):
    return float(x.a), float(x.b)


def abs_upper_interval(x):
    lo, hi = endpoints(x)
    upper = math.nextafter(max(abs(lo), abs(hi)), math.inf)
    return mp.iv.mpf([0, repr(upper)])


def choose_minor(poly_matrix, midpoint):
    A = np.array([[eval_float(poly_matrix[i][j], midpoint) for j in range(N)] for i in range(N)])
    _, _, col_piv = qr(A, pivoting=True, mode="economic")
    cols = list(map(int, col_piv[:RANK_TARGET]))
    _, _, row_piv = qr(A[:, cols].T, pivoting=True, mode="economic")
    rows = list(map(int, row_piv[:RANK_TARGET]))
    minor = A[np.ix_(rows, cols)]
    singular = np.linalg.svd(minor, compute_uv=False)
    if singular[-1] <= 1e-12:
        raise ArithmeticError("midpoint minor is numerically singular")
    return rows, cols, float(singular[-1]), float(singular[0])


def neumann_minor_bound(poly_matrix, rows, cols, lo, hi):
    """Bound ||I-B A(t)||_inf with B = A(mid)^(-1), using interval arithmetic."""
    mid = (lo + hi) / 2.0
    n = len(rows)
    A_mid_float = np.array([
        [eval_float(poly_matrix[rows[i]][cols[j]], mid) for j in range(n)]
        for i in range(n)
    ])
    B_float = np.linalg.inv(A_mid_float)
    B_iv = [[mp.iv.mpf(repr(float(B_float[i, k]))) for k in range(n)] for i in range(n)]
    point = mp.iv.mpf(repr(mid))
    A_mid_iv = [[eval_interval(poly_matrix[rows[i]][cols[j]], point) for j in range(n)]
                for i in range(n)]

    # Residual row sums at the midpoint, enclosed outward.
    residual_rows = [mp.iv.mpf([0, 0]) for _ in range(n)]
    for i in range(n):
        for j in range(n):
            product = mp.iv.mpf([0, 0])
            for k in range(n):
                product += B_iv[i][k] * A_mid_iv[k][j]
            residual = (mp.iv.mpf(1) if i == j else mp.iv.mpf(0)) - product
            residual_rows[i] += abs_upper_interval(residual)

    # Mean-value enclosure: |A_kj(t)-A_kj(mid)| <= radius sup_I |A'_kj|.
    radius = mp.iv.mpf(repr((hi-lo)/2.0))
    delta_rows = [mp.iv.mpf([0, 0]) for _ in range(n)]
    interval = mp.iv.mpf([repr(lo), repr(hi)])
    for k in range(n):
        for j in range(n):
            poly = poly_matrix[rows[k]][cols[j]]
            derivative = eval_interval(derivative_poly(poly), interval)
            delta_rows[k] += abs_upper_interval(derivative) * radius

    row_bounds = []
    for i in range(n):
        bound = residual_rows[i]
        for k in range(n):
            bound += abs_upper_interval(B_iv[i][k]) * delta_rows[k]
        row_bounds.append(math.nextafter(float(bound.b), math.inf))
    return max(row_bounds), float(np.linalg.norm(B_float, ord=np.inf)), float(np.linalg.svd(A_mid_float, compute_uv=False)[-1])


def certify(poly_matrix, max_depth=7):
    pending = [(float(LOWER), float(UPPER), 0)]
    accepted, failed = [], []
    while pending:
        lo, hi, depth = pending.pop()
        mid = (lo+hi)/2.0
        rows, cols, smin, smax = choose_minor(poly_matrix, mid)
        bound, inverse_norm, local_smin = neumann_minor_bound(poly_matrix, rows, cols, lo, hi)
        if bound < 1.0:
            accepted.append({
                "lo": lo, "hi": hi,
                "neumann_infinity_norm_upper_bound": bound,
                "midpoint_minor_sigma_min": local_smin,
                "midpoint_inverse_infinity_norm": inverse_norm,
                "rows": rows, "columns": cols,
            })
        elif depth < max_depth:
            pending.append((mid, hi, depth+1))
            pending.append((lo, mid, depth+1))
        else:
            failed.append({
                "lo": lo, "hi": hi,
                "neumann_infinity_norm_upper_bound": bound,
                "midpoint_minor_sigma_min": local_smin,
            })
    accepted.sort(key=lambda x: x["lo"])
    failed.sort(key=lambda x: x["lo"])
    return accepted, failed


def main():
    start = time.time()
    J, refs, geometry_checks = build_polynomial_jacobian()
    polys = to_poly_matrix(J)
    accepted, failed = certify(polys)
    report = {
        "status": "CERTIFIED_CONSTANT_RANK_113" if not failed else "NOT_CERTIFIED",
        "interval": [float(LOWER), float(UPPER)],
        "matrix": "120x120 polynomially row/column-equivalent hinge Jacobian",
        "rank_lower_bound": 113 if not failed else None,
        "rank_upper_bound": 113 if not failed else "analytic branch-kernel argument recorded in note",
        "minor_strategy": "finite overlapping atlas of local 113x113 minors; each interval has its own midpoint-selected minor",
        "accepted_interval_count": len(accepted),
        "failed_interval_count": len(failed),
        "accepted_intervals": accepted,
        "unresolved_intervals": failed,
        "normal_and_panel_turning_identities": geometry_checks,
        "transverse_reference_count": len(refs),
        "interval_method": "outward-rounded interval Neumann criterion ||I-B A(t)||_infinity < 1",
        "scope": (
            "The interval cover certifies rank >=113 everywhere on the closed interval. "
            "The exact Stachel branch supplies a non-rigid tangent in addition to the "
            "six global SE(3) modes, giving rank <=113. Together these establish rank "
            "exactly 113 on this interval for the ideal analytical hinge model."
        ),
        "epistemic_status": "INTERVAL_CERTIFIED_CONSTANT_RANK_113" if not failed else "ALGEBRAIC_REFORMULATION_WITH_INCOMPLETE_INTERVAL_COVER",
        "elapsed_seconds": time.time()-start,
    }
    print(json.dumps(report, indent=2))
    if failed:
        raise SystemExit("interval rank cover incomplete")


if __name__ == "__main__":
    mp.iv.dps = 30
    main()
