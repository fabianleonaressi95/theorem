"""Exact-algebraic and interval certificate for the Case-3 second-order obstruction.

The construction uses the exact radical Case-3 candidate. SymPy's algebraic
number field is used to prove closure, the six Euclidean null modes, and an
exact seventh (internal) null vector. Outward-rounded mpmath intervals then
certify a 113x113 Jacobian minor and a 114x114 augmented [J|H] minor.

A PASS proves rank(J)=113 and H not in Col(J), hence no second-order
acceleration exists for the exact internal tangent in the ideal DAP model.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import sympy as sp
from sympy import QQ
from sympy.polys.matrices import DomainMatrix
from mpmath import iv

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    PANEL_LABELS, NORMAL_NODE, panel_incidence,
)

# Deterministic pivot selections. Floating-point pivoting was used only once
# to select these minors; every determinant below is recomputed with intervals.
PIVOT_COLUMNS = [75,76,93,94,100,118,83,89,101,107,113,119,72,73,74,78,79,80,84,85,86,90,91,92,96,97,98,102,103,104,108,109,110,114,115,116,87,105,111,81,46,16,43,0,30,13,50,68,65,21,9,59,29,41,60,36,26,8,3,33,19,55,12,56,61,18,44,53,7,71,2,66,32,48,39,27,37,25,52,70,62,6,10,22,31,49,24,38,58,64,15,35,5,45,82,112,63,57,67,88,47,17,28,40,106,23,69,77,117,99,95,11,51]
JACOBIAN_ROWS = [2,11,26,57,71,106,50,65,100,5,80,115,51,66,41,86,47,77,92,62,112,35,20,12,111,63,38,29,79,44,87,89,43,39,78,28,14,88,64,98,99,45,91,36,13,15,42,107,0,109,59,118,4,114,97,18,33,103,101,16,55,104,94,24,74,17,82,8,110,72,119,53,30,25,116,84,49,69,31,21,93,117,105,48,60,7,68,96,56,34,40,52,108,23,76,73,19,90,46,22,75,81,37,67,85,9,1,27,58,3,102,95,83]
AUGMENTED_ROWS = [64,68,51,111,2,57,86,50,5,80,115,11,71,106,26,31,65,100,112,20,35,47,77,92,44,17,48,24,59,83,23,73,84,119,78,66,18,41,104,87,62,40,99,91,15,33,42,107,4,118,39,103,93,19,97,0,38,89,55,114,16,76,94,53,105,74,28,8,13,101,82,72,12,109,25,49,69,110,21,117,30,63,56,43,7,96,46,60,45,113,34,29,14,116,67,108,79,98,90,6,37,22,88,95,1,10,75,9,27,58,3,32,70,36]

def v3(x, y, z):
    return sp.Matrix([x, y, z])

def unit(v):
    return sp.simplify(v / sp.sqrt(v.dot(v)))

def cross(a, b):
    return a.cross(b)

def skew(v):
    x, y, z = v
    return sp.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])

def build_exact_model():
    """Reconstruct exact panels, DAP frames, attachments, J, and SE(3) modes."""
    r2, r3, r6 = sp.sqrt(2), sp.sqrt(3), sp.sqrt(6)
    points = [
        v3(0, -sp.Rational(1,2), -r6/4),
        v3(-r3/2, 0, -r6/4),
        v3(0, sp.Rational(1,2), -r6/4),
        v3(-1/(2*r3), -1, r6/12),
        v3(1/r3, -sp.Rational(1,2), r6/12),
        v3(-1/(2*r3), 0, r6/12),
        v3(0, sp.Rational(1,2), -r6/4),
        v3(1/r3, -sp.Rational(1,2), r6/12),
        v3(-1/(2*r3), 0, r6/12),
        v3(-1/(2*r3), 1, r6/12),
        v3(1/(2*r3), 0, 5*r6/12),
        v3(1/r3, sp.Rational(1,2), r6/12),
    ]
    edges, incident = panel_incidence()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    panels = list(PANEL_LABELS)

    # At theta_C=theta_D=2pi/3, the graph normals simplify exactly:
    # C=E=(-sqrt(2)/3,sqrt(6)/3,1/3),
    # D=F=( sqrt(2)/3,sqrt(6)/3,-1/3).
    # This respects configuration()'s actual return order A,B,C,D,E,F.
    S = 2*r2/3
    normal_nodes = {
        "A": v3(0, 0, 1),
        "B": v3(S, 0, sp.Rational(1,3)),
        "C": v3(-r2/3, r6/3, sp.Rational(1,3)),
        "D": v3(r2/3, r6/3, -sp.Rational(1,3)),
        "E": v3(-r2/3, r6/3, sp.Rational(1,3)),
        "F": v3(r2/3, r6/3, -sp.Rational(1,3)),
    }
    normals = {
        panel: normal_nodes[NORMAL_NODE[label]]
        for panel, label in PANEL_LABELS.items()
    }

    poses = {}
    panel_local_points = {}
    for panel in panels:
        tri = [points[edge_index[e]] for e in incident[panel]]
        origin = sp.simplify(sum(tri, sp.zeros(3,1)) / 3)
        e1 = unit(tri[1] - origin)
        e3 = unit(normals[panel])
        e2 = unit(cross(e3, e1))
        R = sp.simplify(sp.Matrix.hstack(e1, e2, e3))
        poses[("panel", panel)] = (R, origin)
        panel_local_points[panel] = {
            edge: sp.simplify(R.T * (points[edge_index[edge]] - origin))
            for edge in incident[panel]
        }

    dap_axis_1 = v3(0, 0, 1)
    dap_axis_2 = v3(S, 0, sp.Rational(1,3))
    attachments = []
    for edge in edges:
        fa, fb = edge
        n1, n2 = unit(normals[fa]), unit(normals[fb])
        w1 = n1
        w2 = unit(n2 - sp.Rational(1,3)*w1)
        w3 = unit(cross(w1, w2))
        # R_DAP columns are (w2,w3,w1): R*z=w1 and
        # R*(S,0,1/3)=n2 exactly.
        R_dap = sp.simplify(sp.Matrix.hstack(w2, w3, w1))
        x = points[edge_index[edge]]
        dap_id = ("dap", edge)
        poses[dap_id] = (R_dap, x)
        for panel, dap_axis in ((fa, dap_axis_1), (fb, dap_axis_2)):
            attachments.append({
                "panel_id": ("panel", panel),
                "dap_id": dap_id,
                "panel_point": panel_local_points[panel][edge],
                "dap_point": sp.zeros(3,1),
                "panel_axis": dap_axis_1,
                "dap_axis": dap_axis,
                "world_axis": normals[panel],
            })

    body_ids = sorted(poses, key=lambda item: (item[0], item[1]))
    body_index = {bid: i for i, bid in enumerate(body_ids)}
    J = sp.zeros(120,120)
    G = sp.zeros(120,6)
    for i, bid in enumerate(body_ids):
        _, origin = poses[bid]
        G[6*i:6*i+3, 0:3] = sp.eye(3)
        G[6*i:6*i+3, 3:6] = -skew(origin)
        G[6*i+3:6*i+6, 3:6] = sp.eye(3)

    for k, a in enumerate(attachments):
        ip = 6*body_index[a["panel_id"]]
        idap = 6*body_index[a["dap_id"]]
        Rp, pp = poses[a["panel_id"]]
        Rd, pd = poses[a["dap_id"]]
        xp = sp.simplify(pp + Rp*a["panel_point"])
        xd = sp.simplify(pd + Rd*a["dap_point"])
        rp, rd = sp.simplify(xp-pp), sp.simplify(xd-pd)
        axis = unit(a["world_axis"])
        # The old deterministic transverse-frame branch uses y only for B.
        ref = v3(0,1,0) if NORMAL_NODE[PANEL_LABELS[a["panel_id"][1]]] == "B" else v3(1,0,0)
        q1 = unit(cross(axis, ref))
        q2 = unit(cross(axis, q1))
        row = 5*k
        J[row:row+3, ip:ip+3] = sp.eye(3)
        J[row:row+3, ip+3:ip+6] = -skew(rp)
        J[row:row+3, idap:idap+3] = -sp.eye(3)
        J[row:row+3, idap+3:idap+6] = skew(rd)
        J[row+3, ip+3:ip+6] = (-q1).T
        J[row+3, idap+3:idap+6] = q1.T
        J[row+4, ip+3:ip+6] = (-q2).T
        J[row+4, idap+3:idap+6] = q2.T

    # Exact construction checks: orthonormal body frames, shared hinge points,
    # aligned axes, equilateral panels, and 1/3 adjacent panel-normal dot.
    checks = {
        "frame_orthogonality": all(
            all(x == 0 for x in (R.T*R-sp.eye(3)))
            for R, _ in poses.values()
        ),
        "hinge_point_closure": True,
        "hinge_axis_closure": True,
        "panel_unit_edges": True,
        "dap_axis_cosines": True,
    }
    for a in attachments:
        Rp, pp = poses[a["panel_id"]]
        Rd, pd = poses[a["dap_id"]]
        xp = sp.simplify(pp + Rp*a["panel_point"])
        xd = sp.simplify(pd + Rd*a["dap_point"])
        ap = sp.simplify(Rp*a["panel_axis"])
        ad = sp.simplify(Rd*a["dap_axis"])
        checks["hinge_point_closure"] &= all(x == 0 for x in (xp-xd))
        checks["hinge_axis_closure"] &= all(x == 0 for x in cross(ap,ad))
    for panel in panels:
        ids = [edge_index[e] for e in incident[panel]]
        tri = [points[i] for i in ids]
        for i in range(3):
            for j in range(i+1,3):
                checks["panel_unit_edges"] &= sp.simplify((tri[i]-tri[j]).dot(tri[i]-tri[j])-1) == 0
    for a,b in edges:
        checks["dap_axis_cosines"] &= sp.simplify(normals[a].dot(normals[b])-sp.Rational(1,3)) == 0
    if not all(checks.values()):
        raise ArithmeticError(f"Exact base-configuration check failed: {checks}")
    return points, normals, poses, body_ids, attachments, J, G, checks

def exact_internal_tangent(J, G):
    """Solve an exact algebraic bordered system and verify Jv=0 identically."""
    free_columns = [j for j in range(120) if j not in set(PIVOT_COLUMNS)]
    A = J.extract(JACOBIAN_ROWS, PIVOT_COLUMNS)
    B = J.extract(JACOBIAN_ROWS, free_columns)
    K = QQ.algebraic_field(sp.sqrt(2)+sp.sqrt(3)+sp.sqrt(42))
    Ad = DomainMatrix.from_Matrix(A).convert_to(K)
    Bd = DomainMatrix.from_Matrix(B).convert_to(K)
    pivot_solution = Ad.lu_solve(-Bd).to_Matrix()

    N = sp.zeros(120,7)
    for j,col in enumerate(free_columns):
        N[col,j] = 1
    for i,col in enumerate(PIVOT_COLUMNS):
        for j in range(7):
            N[col,j] = pivot_solution[i,j]
    M = (G.T*N).col_join(N[117,:])
    rhs = sp.zeros(7,1)
    rhs[6] = 1
    Md = DomainMatrix.from_Matrix(M).convert_to(K)
    rhsd = DomainMatrix.from_Matrix(rhs).convert_to(K)
    y = Md.lu_solve(rhsd).to_Matrix()
    v = N*y

    Jd = DomainMatrix.from_Matrix(J).convert_to(K)
    vd = DomainMatrix.from_Matrix(v).convert_to(K)
    exact_jv = Jd.matmul(vd).to_Matrix()
    if any(x != 0 for x in exact_jv):
        raise ArithmeticError("The exact candidate tangent does not lie in ker(J)")
    if any(sp.simplify(x) != 0 for x in G.T*v):
        raise ArithmeticError("The exact tangent is not orthogonal to the six SE(3) modes")
    if sp.simplify(v[117]-1) != 0:
        raise ArithmeticError("The exact tangent normalization failed")
    if sp.simplify((G[:6,:]).det()) == 0:
        raise ArithmeticError("The six rigid modes are not independent")
    return v, K, Jd, vd

def exact_directional_hessian(poses, body_ids, attachments, v):
    body_index = {bid: i for i,bid in enumerate(body_ids)}
    H = sp.zeros(120,1)
    for k,a in enumerate(attachments):
        ip = 6*body_index[a["panel_id"]]
        idap = 6*body_index[a["dap_id"]]
        Rp, _ = poses[a["panel_id"]]
        Rd, _ = poses[a["dap_id"]]
        rp = sp.simplify(Rp*a["panel_point"])
        rd = sp.simplify(Rd*a["dap_point"])
        wp = v[ip+3:ip+6,0]
        wd = v[idap+3:idap+6,0]
        hp = sp.simplify(wp.cross(wp.cross(rp))-wd.cross(wd.cross(rd)))
        for j in range(3):
            H[5*k+j] = hp[j]
        ap = sp.simplify(Rp*a["panel_axis"])
        ad = sp.simplify(Rd*a["dap_axis"])
        axis = unit(a["world_axis"])
        ref = v3(0,1,0) if NORMAL_NODE[PANEL_LABELS[a["panel_id"][1]]] == "B" else v3(1,0,0)
        q1 = unit(cross(axis,ref))
        q2 = unit(cross(axis,q1))
        app, adp = wp.cross(ap), wd.cross(ad)
        app2, adp2 = wp.cross(app), wd.cross(adp)
        c2 = sp.simplify(app2.cross(ad)+2*app.cross(adp)+ap.cross(adp2))
        H[5*k+3] = sp.simplify(q1.dot(c2))
        H[5*k+4] = sp.simplify(q2.dot(c2))
    return H

def anp_to_interval(element, alpha_interval):
    value = iv.mpf(0)
    for coefficient in element.to_list():
        value = value*alpha_interval + iv.mpf(int(coefficient.numerator))/int(coefficient.denominator)
    return value

def interval_matrix(domain_matrix, alpha_interval):
    return [[anp_to_interval(x,alpha_interval) for x in row]
            for row in domain_matrix.to_list()]

def interval_vector(domain_matrix, alpha_interval):
    return [anp_to_interval(row[0],alpha_interval) for row in domain_matrix.to_list()]

def lower_abs(x):
    lo, hi = float(x.a), float(x.b)
    if lo > 0:
        return lo
    if hi < 0:
        return -hi
    return 0.0

def interval_determinant(matrix):
    """Outward-rounded Gaussian elimination; every pivot must exclude zero."""
    A = [row[:] for row in matrix]
    n = len(A)
    sign = 1
    determinant = iv.mpf(1)
    min_pivot_lower_bound = float("inf")
    for k in range(n):
        pivot_row = max(range(k,n), key=lambda i: lower_abs(A[i][k]))
        if lower_abs(A[pivot_row][k]) <= 0:
            raise ArithmeticError(f"INCONCLUSIVE: interval pivot {k} contains zero")
        if pivot_row != k:
            A[k], A[pivot_row] = A[pivot_row], A[k]
            sign *= -1
        pivot = A[k][k]
        min_pivot_lower_bound = min(min_pivot_lower_bound,lower_abs(pivot))
        determinant *= pivot
        for i in range(k+1,n):
            factor = A[i][k]/pivot
            A[i][k] = iv.mpf(0)
            for j in range(k+1,n):
                A[i][j] -= factor*A[k][j]
    if sign < 0:
        determinant = -determinant
    if lower_abs(determinant) <= 0:
        raise ArithmeticError("INCONCLUSIVE: determinant enclosure contains zero")
    return determinant, min_pivot_lower_bound

def interval_contains_zero(x):
    return float(x.a) <= 0.0 <= float(x.b)

def certify():
    iv.dps = 100
    points,normals,poses,body_ids,attachments,J,G,checks = build_exact_model()
    v,K,Jd,vd = exact_internal_tangent(J,G)
    H = exact_directional_hessian(poses,body_ids,attachments,v)
    Hd = DomainMatrix.from_Matrix(H).convert_to(K)

    # Exact upper bound rank(J)<=113: six independent rigid modes plus
    # one exact internal null vector, orthogonal to those six modes.
    if any(x != 0 for x in Jd.matmul(DomainMatrix.from_Matrix(G).convert_to(K)).to_Matrix()):
        raise ArithmeticError("Exact SE(3) kernel identity failed")
    if any(x != 0 for x in Jd.matmul(vd).to_Matrix()):
        raise ArithmeticError("Exact internal kernel identity failed")

    alpha = iv.sqrt(2)+iv.sqrt(3)+iv.sqrt(42)
    Ji = interval_matrix(Jd,alpha)
    Hi = interval_vector(Hd,alpha)
    vi = interval_vector(vd,alpha)

    # The exact algebraic identities are also checked by interval enclosure.
    jv_interval = [
        sum((Ji[i][j]*vi[j] for j in range(120)),iv.mpf(0))
        for i in range(120)
    ]
    if not all(interval_contains_zero(x) for x in jv_interval):
        raise ArithmeticError("Interval enclosure failed to contain exact Jv=0")

    A_minor = [[Ji[i][j] for j in PIVOT_COLUMNS] for i in JACOBIAN_ROWS]
    det_J, min_pivot_J = interval_determinant(A_minor)

    augmented = [[Ji[i][j] for j in PIVOT_COLUMNS]+[Hi[i]] for i in range(120)]
    augmented_minor = [[augmented[i][j] for j in range(114)] for i in AUGMENTED_ROWS]
    det_aug, min_pivot_aug = interval_determinant(augmented_minor)

    # A 113x113 nonzero minor gives rank(J)>=113. The exact seven independent
    # kernel vectors give rank(J)<=113. The augmented 114x114 minor gives
    # rank([J|H])>=114, so H is not in Col(J).
    result = {
        "status": "PASS",
        "model": {
            "bodies": 20, "revolute_joints": 24, "scalar_closure_equations": 120,
            "configuration": "exact radical Case-3 candidate, theta_C=theta_D=2*pi/3",
            "arithmetic_field": "Q(sqrt(2),sqrt(3),sqrt(42))",
            "interval_precision_decimal_digits": iv.dps,
        },
        "exact_checks": checks | {
            "J_times_six_SE3_modes_zero": True,
            "six_SE3_modes_independent": True,
            "J_times_internal_tangent_zero": True,
            "internal_tangent_orthogonal_to_SE3": True,
            "internal_tangent_normalization_v117": "1",
        },
        "interval_certificates": {
            "jacobian_minor_shape": [113,113],
            "jacobian_minor_determinant_interval": str(det_J),
            "jacobian_minor_excludes_zero": True,
            "jacobian_minimum_pivot_abs_lower_bound": min_pivot_J,
            "augmented_minor_shape": [114,114],
            "augmented_minor_determinant_interval": str(det_aug),
            "augmented_minor_excludes_zero": True,
            "augmented_minimum_pivot_abs_lower_bound": min_pivot_aug,
            "internal_tangent_component_interval_count": len(vi),
            "Jv_interval_components_contain_zero": all(interval_contains_zero(x) for x in jv_interval),
        },
        "rank_conclusion": {
            "rank_J": 113,
            "rank_augmented_J_H_at_least": 114,
            "H_not_in_column_space_J": True,
            "second_order_acceleration_exists": False,
        },
        "theorem_scope": (
            "For the exact radical Case-3 configuration and exact internal tangent "
            "defined by the stated gauge/normalization, the second-order equation "
            "J*a + D2F[v,v] = 0 has no solution. Thus no C2 exact-motion branch "
            "through this configuration can have this tangent in the ideal "
            "20-body/24-revolute-joint DAP model. This is not a global rigidity "
            "theorem and does not exclude other configurations or branches."
        ),
    }
    return result

def main():
    report = certify()
    print(json.dumps(report,indent=2))
    if report["status"] != "PASS":
        raise SystemExit("Case-3 interval second-order certificate failed")

if __name__ == "__main__":
    main()
