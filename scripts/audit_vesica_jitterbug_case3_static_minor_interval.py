"""Interval certificate for a nonsingular 43x43 minor at the Case-3 lift.

The interval matrix encloses the analytic Jacobian at theta_C=theta_D=2*pi/3.
A deterministic numerical row-pivoting pass chooses a well-conditioned minor;
the determinant itself is then evaluated using outward-rounded mpmath.iv
arithmetic. A nonzero interval determinant certifies full column rank at this
candidate (after fixing the translational gauge), not global uniqueness.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
import mpmath as mp

from scripts.audit_vesica_jitterbug_case3_static_local_isolation import (
    audit, analytic_jacobian, pack_candidate, PANELS, INCIDENT, EDGE_INDEX,
    METRIC_PAIRS, NAMES, NORMAL_NODE, PANEL_LABELS,
)

iv = mp.iv


def _dot(a, b):
    return sum((x*y for x, y in zip(a, b)), iv.mpf("0"))


def _scale(s, a):
    return [s*x for x in a]


def _add(a, b):
    return [x+y for x, y in zip(a, b)]


def _sub(a, b):
    return [x-y for x, y in zip(a, b)]


def _loop_and_derivative(theta, cb, sb, A, B, E1, E2):
    c = [sb*iv.cos(theta), sb*iv.sin(theta), cb]
    dc = [-sb*iv.sin(theta), sb*iv.cos(theta), iv.mpf("0")]
    p, q = sb*_dot(E1, c), sb*_dot(E2, c)
    dp, dq = sb*_dot(E1, dc), sb*_dot(E2, dc)
    target = cb-cb*_dot(B, c)
    dtarget = -cb*_dot(B, dc)
    radius = iv.sqrt(p*p+q*q)
    dradius = (p*dp+q*dq)/radius
    delta = iv.atan2(q, p)
    ddelta = (p*dq-q*dp)/(radius*radius)
    u = target/radius
    du = (dtarget*radius-target*dradius)/(radius*radius)
    phi = delta-iv.atan2(iv.sqrt(1-u*u), u)
    dphi = ddelta+du/iv.sqrt(1-u*u)
    e = _add(_scale(cb, B), _scale(sb, [
        iv.cos(phi)*E1[i]+iv.sin(phi)*E2[i] for i in range(3)
    ]))
    de = _scale(sb*dphi, [
        -iv.sin(phi)*E1[i]+iv.cos(phi)*E2[i] for i in range(3)
    ])
    return c, e, dc, de


def interval_gauge_fixed_jacobian(dps=80):
    iv.dps = dps
    zero, one = iv.mpf("0"), iv.mpf("1")
    cb, sb = one/3, iv.sqrt(8)/3
    A = [zero, zero, one]
    B = [sb, zero, cb]
    E1 = [cb, zero, -sb]
    E2 = [zero, one, zero]
    theta = 2*iv.pi/3
    c, e, dc, de = _loop_and_derivative(theta, cb, sb, A, B, E1, E2)
    d, f, dd, df = _loop_and_derivative(theta, cb, sb, A, B, E1, E2)
    normals = [A, B, c, e, d, f]
    dn_c = [[zero, zero, zero], [zero, zero, zero], dc, de,
            [zero, zero, zero], [zero, zero, zero]]
    dn_d = [[zero, zero, zero], [zero, zero, zero], [zero, zero, zero],
            [zero, zero, zero], dd, df]

    r3, r6 = iv.sqrt(3), iv.sqrt(6)
    points = [
        [zero, -one/2, -r6/4],
        [-r3/2, zero, -r6/4],
        [zero, one/2, -r6/4],
        [-one/(2*r3), -one, r6/12],
        [one/r3, -one/2, r6/12],
        [-one/(2*r3), zero, r6/12],
        [zero, one/2, -r6/4],
        [one/r3, -one/2, r6/12],
        [-one/(2*r3), zero, r6/12],
        [-one/(2*r3), one, r6/12],
        [one/(2*r3), zero, 5*r6/12],
        [one/r3, one/2, r6/12],
    ]
    # Full 48x46 interval Jacobian, then remove the first point's three
    # translation-gauge columns to obtain 48x43.
    rows = []
    for pi, panel in enumerate(PANELS):
        ni = NAMES.index(NORMAL_NODE[PANEL_LABELS[panel]])
        n = normals[ni]
        for edge in INCIDENT[panel]:
            ei = EDGE_INDEX[edge]
            row = [zero for _ in range(46)]
            row[3*ei:3*ei+3] = n
            row[36+pi] = -one
            row[44] = _dot(dn_c[ni], points[ei])
            row[45] = _dot(dn_d[ni], points[ei])
            rows.append(row[3:])
    for _, ia, ib in METRIC_PAIRS:
        delta = _sub(points[ia], points[ib])
        row = [zero for _ in range(43)]
        # Map original coordinate columns 3..35 to reduced columns 0..32.
        for k in range(3):
            ca, cb_ = 3*ia+k, 3*ib+k
            if ca >= 3:
                row[ca-3] = 2*delta[k]
            if cb_ >= 3:
                row[cb_-3] = -2*delta[k]
        rows.append(row)
    if len(rows) != 48 or any(len(row) != 43 for row in rows):
        raise AssertionError("unexpected interval Jacobian dimensions")
    return rows


def _select_rows(matrix):
    """Deterministic re-orthogonalized greedy row selection (float only)."""
    residual = np.asarray(matrix, dtype=float).copy()
    selected, basis = [], []
    for _ in range(residual.shape[1]):
        norms = np.linalg.norm(residual, axis=1)
        idx = int(np.argmax(norms))
        norm = float(norms[idx])
        if norm < 1e-12:
            raise ArithmeticError("could not select 43 independent rows")
        q = residual[idx]/norm
        selected.append(idx)
        basis.append(q)
        residual -= np.outer(residual @ q, q)
        # Re-orthogonalize to limit loss of orthogonality.
        for q_old in basis:
            residual -= np.outer(residual @ q_old, q_old)
        residual[selected, :] = 0.0
    return selected


def _interval_det(matrix):
    """Gaussian elimination with interval pivots; fail unless every pivot excludes 0."""
    n = len(matrix)
    a = [[x for x in row] for row in matrix]
    det = iv.mpf("1")
    pivot_bounds = []
    swaps = 0
    for k in range(n):
        pivot_row = next((i for i in range(k, n) if 0 not in a[i][k]), None)
        if pivot_row is None:
            raise ArithmeticError(f"no interval pivot excludes zero at column {k}")
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            swaps += 1
        pivot = a[k][k]
        pivot_bounds.append([str(pivot.a), str(pivot.b)])
        det *= pivot
        for i in range(k+1, n):
            factor = a[i][k]/pivot
            a[i][k] = iv.mpf("0")
            for j in range(k+1, n):
                a[i][j] -= factor*a[k][j]
    if swaps % 2:
        det = -det
    if 0 in det:
        raise ArithmeticError("computed determinant enclosure contains zero")
    return det, pivot_bounds, swaps


def certify(dps=80):
    iv.dps = dps
    z = pack_candidate()
    J = analytic_jacobian(z)[:, 3:]
    selected = _select_rows(J)
    interval_J = interval_gauge_fixed_jacobian(dps=dps)
    minor = [[interval_J[i][j] for j in range(43)] for i in selected]
    det, pivots, swaps = _interval_det(minor)
    return {
        "status": "CERTIFIED" if 0 not in det else "INCONCLUSIVE",
        "method": "mpmath.iv outward-rounded interval Gaussian elimination",
        "precision_decimal_digits": dps,
        "gauge_fixed_jacobian_shape": [48, 43],
        "minor_shape": [43, 43],
        "selected_residual_rows_zero_based": selected,
        "row_selection": "deterministic greedy re-orthogonalized pivoting on the floating-point analytic Jacobian; interval determinant independently encloses the exact selected minor",
        "determinant_interval_lower": str(det.a),
        "determinant_interval_upper": str(det.b),
        "interval_pivots_excluding_zero": len(pivots),
        "row_swaps": swaps,
        "pivot_intervals": pivots,
        "scope": "certifies full column rank of the translation-gauge-fixed augmented static Jacobian at the specified Case-3 candidate; does not certify global uniqueness or other configurations",
    }


if __name__ == "__main__":
    print(json.dumps(certify(), indent=2))
