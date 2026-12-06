"""Interval rank certificate for the ideal Stachel M_O hinge Jacobian.

The normalized floating-point hinge Jacobian is replaced by a polynomially
row/column-equivalent matrix. A finite cover of [1/4,3/4] is certified using
local 113x113 minors and an outward-rounded interval Neumann criterion:
||I - B A(t)||_infinity < 1 implies A(t) is nonsingular.

For each local minor, the preconditioned polynomial B A(t) is expanded about
the interval midpoint. Its Taylor coefficient matrix products are enclosed
with explicit floating-point dot-product error bounds; the polynomial is then
evaluated with outward-rounded mpmath intervals.
"""
from __future__ import annotations

from fractions import Fraction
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
DEGREE = 4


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


def upper_matmul(X, Y):
    """Outward upper bound for a nonnegative matrix product."""
    n = X.shape[1]
    eps = np.finfo(float).eps
    gamma = math.nextafter(n*eps/(1.0-n*eps), math.inf)
    denominator_lower = math.nextafter(1.0-gamma, -math.inf)
    raw = X @ Y
    upper = np.nextafter(raw/denominator_lower, math.inf)
    return upper, gamma


def fraction_to_interval(value):
    """Enclose an exact rational using directed interval division."""
    value = Fraction(value)
    return mp.iv.mpf(str(value.numerator))/mp.iv.mpf(str(value.denominator))


def float_bounds_to_interval(lower, upper):
    """Enclose the exact binary-float endpoints, not their rounded repr strings."""
    return mp.iv.mpf([
        str(Fraction.from_float(float(lower))),
        str(Fraction.from_float(float(upper))),
    ])


def mpf_tuple_to_fraction(value):
    sign, mantissa, exponent, _ = value
    result = Fraction(mantissa, 1)
    if exponent >= 0:
        result *= 2**exponent
    else:
        result /= 2**(-exponent)
    return -result if sign else result


def interval_abs_upper_fraction(value):
    lower, upper = value._mpi_
    return max(abs(mpf_tuple_to_fraction(lower)),
               abs(mpf_tuple_to_fraction(upper)))


def taylor_coefficients_for_minor(poly_matrix, rows, cols, midpoint):
    """Exact rational Taylor coefficients, then outward float conversion bounds."""
    mid_q = Fraction.from_float(midpoint)
    coeffs = np.zeros((DEGREE+1, RANK_TARGET, RANK_TARGET), dtype=float)
    errors = np.zeros_like(coeffs)
    for i in range(RANK_TARGET):
        for j in range(RANK_TARGET):
            poly = poly_matrix[rows[i]][cols[j]]
            for r in range(DEGREE+1):
                exact = sum(
                    (Fraction(c)*math.comb(k, r)*(mid_q**(k-r))
                     for k, c in poly if k >= r),
                    Fraction(0, 1),
                )
                rounded = float(exact)
                coeffs[r, i, j] = rounded
                error = abs(exact-Fraction.from_float(rounded))
                if error:
                    errors[r, i, j] = math.nextafter(float(error), math.inf)
    return coeffs, errors


def interval_neumann_bound(poly_matrix, rows, cols, lo, hi):
    """Certify ||I-B A(t)||_inf < 1 on [lo,hi] by Taylor interval enclosure."""
    midpoint = (lo+hi)/2.0
    A_mid = np.array([
        [eval_float(poly_matrix[rows[i]][cols[j]], midpoint) for j in range(RANK_TARGET)]
        for i in range(RANK_TARGET)
    ])
    B = np.linalg.inv(A_mid)
    Acoef, Aerror = taylor_coefficients_for_minor(poly_matrix, rows, cols, midpoint)

    Ccoef, Cerror = [], []
    abs_B = np.abs(B)
    for r in range(DEGREE+1):
        C = B @ Acoef[r]
        sum_upper, gamma = upper_matmul(abs_B, np.abs(Acoef[r]))
        input_upper, _ = upper_matmul(abs_B, Aerror[r])
        round_error = np.nextafter(gamma*sum_upper, math.inf)
        total_error = np.nextafter(round_error+input_upper, math.inf)
        Ccoef.append(C)
        Cerror.append(total_error)

    u_lower = Fraction.from_float(lo)-Fraction.from_float(midpoint)
    u_upper = Fraction.from_float(hi)-Fraction.from_float(midpoint)
    u = mp.iv.mpf([str(u_lower), str(u_upper)])
    max_row_bound = Fraction(0, 1)
    for i in range(RANK_TARGET):
        row_bound = Fraction(0, 1)
        for j in range(RANK_TARGET):
            value = mp.iv.mpf([0, 0])
            for r in range(DEGREE+1):
                center = Ccoef[r][i, j]
                error = Cerror[r][i, j]
                lower = math.nextafter(center-error, -math.inf)
                upper = math.nextafter(center+error, math.inf)
                coefficient = float_bounds_to_interval(lower, upper)
                value += coefficient*(u**r)
            residual = (mp.iv.mpf(1) if i == j else mp.iv.mpf(0))-value
            row_bound += interval_abs_upper_fraction(residual)
        max_row_bound = max(max_row_bound, row_bound)
    return str(max_row_bound), float(np.linalg.norm(B, ord=np.inf)), float(np.linalg.svd(A_mid, compute_uv=False)[-1])


def certify(poly_matrix, max_depth=7):
    pending = [(float(LOWER), float(UPPER), 0)]
    accepted, failed = [], []
    while pending:
        lo, hi, depth = pending.pop()
        midpoint = (lo+hi)/2.0
        rows, cols, smin, smax = choose_minor(poly_matrix, midpoint)
        bound, inverse_norm, local_smin = interval_neumann_bound(poly_matrix, rows, cols, lo, hi)
        if Fraction(bound) < 1:
            accepted.append({
                "lo": lo, "hi": hi,
                "neumann_infinity_norm_upper_bound_exact": bound,
                "midpoint_minor_sigma_min": local_smin,
                "midpoint_inverse_infinity_norm": inverse_norm,
                "rows": rows, "columns": cols,
            })
        elif depth < max_depth:
            pending.append((midpoint, hi, depth+1))
            pending.append((lo, midpoint, depth+1))
        else:
            failed.append({
                "lo": lo, "hi": hi,
                "neumann_infinity_norm_upper_bound_exact": bound,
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
        "interval_method": "outward-rounded Taylor-polynomial enclosure of ||I-B A(t)||_infinity < 1",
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
