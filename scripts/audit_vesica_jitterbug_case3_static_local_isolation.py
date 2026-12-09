"""Augmented analytic Jacobian for the Case-3 static graph-to-panel lift.

The 48 residuals are 24 panel-plane incidences and 24 unit panel-edge
constraints. Variables are 12 physical joint centres (36), eight plane
offsets, and the two spherical graph parameters. Translation is the only
continuous gauge in this anchored-normal formulation; fixing the first joint
centre removes its three columns for the reduced-rank audit.
"""
from __future__ import annotations

import itertools
import json
import sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    PANEL_LABELS, NORMAL_NODE, panel_incidence,
)
from scripts.audit_vesica_jitterbug_case3_lift_jacobian import (
    THETA, exact_candidate_points,
)
from scripts.audit_vesica_jitterbug_stachel_case3_graph import (
    COS_BAR, SIN_BAR,
)

NAMES = ("A", "B", "C", "D", "E", "F")
A = np.array([0.0, 0.0, 1.0])
B = np.array([SIN_BAR, 0.0, COS_BAR])
E1 = np.array([COS_BAR, 0.0, -SIN_BAR])
E2 = np.array([0.0, 1.0, 0.0])


def _loop_and_derivative(theta: float):
    """Return C(theta), E(phi(theta)) and analytic derivatives."""
    c = np.array([SIN_BAR*np.cos(theta), SIN_BAR*np.sin(theta), COS_BAR])
    dc = np.array([-SIN_BAR*np.sin(theta), SIN_BAR*np.cos(theta), 0.0])
    p, q = SIN_BAR*float(E1 @ c), SIN_BAR*float(E2 @ c)
    dp, dq = SIN_BAR*float(E1 @ dc), SIN_BAR*float(E2 @ dc)
    target = COS_BAR - COS_BAR*float(B @ c)
    dtarget = -COS_BAR*float(B @ dc)
    radius = float(np.hypot(p, q))
    dradius = (p*dp + q*dq)/radius
    delta = float(np.arctan2(q, p))
    ddelta = (p*dq - q*dp)/(radius*radius)
    u = target/radius
    du = (dtarget*radius - target*dradius)/(radius*radius)
    if abs(u) >= 1.0:
        raise ValueError("closing azimuth is singular on this branch")
    phi = delta - float(np.arccos(u))
    dphi = ddelta + du/np.sqrt(1.0-u*u)
    e = COS_BAR*B + SIN_BAR*(np.cos(phi)*E1 + np.sin(phi)*E2)
    de = SIN_BAR*(-np.sin(phi)*E1 + np.cos(phi)*E2)*dphi
    return c, e, dc, de


def graph_normals_and_derivatives(theta_c: float, theta_d: float):
    c, e, dc, de = _loop_and_derivative(theta_c)
    d, f, dd, df = _loop_and_derivative(theta_d)
    normals = np.array([A, B, c, e, d, f])
    deriv_c = np.array([np.zeros(3), np.zeros(3), dc, de,
                        np.zeros(3), np.zeros(3)])
    deriv_d = np.array([np.zeros(3), np.zeros(3), np.zeros(3),
                        np.zeros(3), dd, df])
    return normals, deriv_c, deriv_d


def _layout():
    edges, incident = panel_incidence()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    panels = list(PANEL_LABELS)
    pairs = [(panel, edge_index[a], edge_index[b])
             for panel in panels
             for a, b in itertools.combinations(incident[panel], 2)]
    return edges, incident, edge_index, panels, pairs


EDGES, INCIDENT, EDGE_INDEX, PANELS, METRIC_PAIRS = _layout()


def pack_candidate():
    points = exact_candidate_points()
    normals, _, _ = graph_normals_and_derivatives(THETA, THETA)
    offsets = []
    for panel in PANELS:
        node = NAMES.index(NORMAL_NODE[PANEL_LABELS[panel]])
        ids = [EDGE_INDEX[e] for e in INCIDENT[panel]]
        offsets.append(float(np.mean(points[ids] @ normals[node])))
    return np.r_[points.reshape(-1), np.asarray(offsets), THETA, THETA]


def residual(z):
    z = np.asarray(z, dtype=float)
    points = z[:36].reshape(12, 3)
    offsets = z[36:44]
    normals, _, _ = graph_normals_and_derivatives(z[44], z[45])
    out = []
    for pi, panel in enumerate(PANELS):
        n = normals[NAMES.index(NORMAL_NODE[PANEL_LABELS[panel]])]
        for edge in INCIDENT[panel]:
            out.append(float(n @ points[EDGE_INDEX[edge]] - offsets[pi]))
    for _, ia, ib in METRIC_PAIRS:
        delta = points[ia] - points[ib]
        out.append(float(delta @ delta - 1.0))
    return np.asarray(out)


def analytic_jacobian(z):
    z = np.asarray(z, dtype=float)
    points = z[:36].reshape(12, 3)
    normals, dn_c, dn_d = graph_normals_and_derivatives(z[44], z[45])
    J = np.zeros((48, 46))
    row = 0
    for pi, panel in enumerate(PANELS):
        ni = NAMES.index(NORMAL_NODE[PANEL_LABELS[panel]])
        n = normals[ni]
        for edge in INCIDENT[panel]:
            ei = EDGE_INDEX[edge]
            J[row, 3*ei:3*ei+3] = n
            J[row, 36+pi] = -1.0
            J[row, 44] = float(dn_c[ni] @ points[ei])
            J[row, 45] = float(dn_d[ni] @ points[ei])
            row += 1
    for _, ia, ib in METRIC_PAIRS:
        delta = points[ia] - points[ib]
        J[row, 3*ia:3*ia+3] = 2.0*delta
        J[row, 3*ib:3*ib+3] = -2.0*delta
        row += 1
    return J


def finite_difference_jacobian(z, step=1e-6):
    J = np.empty((48, 46))
    for k in range(46):
        h = step*max(1.0, abs(float(z[k])))
        plus, minus = z.copy(), z.copy()
        plus[k] += h
        minus[k] -= h
        J[:, k] = (residual(plus)-residual(minus))/(2.0*h)
    return J


def audit():
    z = pack_candidate()
    r = residual(z)
    J = analytic_jacobian(z)
    fd_gaps = {}
    for step in (1e-5, 1e-6, 1e-7):
        Jfd = finite_difference_jacobian(z, step=step)
        fd_gaps[f"{step:.0e}"] = float(
            np.linalg.norm(J-Jfd)/max(1.0, np.linalg.norm(Jfd))
        )
    fd_gap = fd_gaps["1e-06"]

    # Unit scales are physically natural here: lengths are normalized to one,
    # offsets/coordinates are in the same length unit, and angles are radians.
    # Remove the three translational gauge columns by fixing physical joint 0.
    Jg = J[:, 3:]
    singular = np.linalg.svd(J, compute_uv=False)
    singular_gauge_fixed = np.linalg.svd(Jg, compute_uv=False)
    thresholds = [1e-12, 1e-10, 1e-8, 1e-6]
    ranks = {f"{tol:.0e}": int(np.sum(singular_gauge_fixed > tol*singular_gauge_fixed[0]))
             for tol in thresholds}

    # The three exact translation null vectors are independently checked.
    translation_modes = np.zeros((46, 3))
    for axis in range(3):
        translation_modes[axis:36:3, axis] = 1.0
    # A translated point cloud also translates each panel plane:
    # dh_f = n_f dot t. Omitting these offset components would falsely
    # classify translations as non-kernel directions.
    normals_at_candidate, _, _ = graph_normals_and_derivatives(z[44], z[45])
    for pi, panel in enumerate(PANELS):
        ni = NAMES.index(NORMAL_NODE[PANEL_LABELS[panel]])
        translation_modes[36+pi, :] = normals_at_candidate[ni]
    translation_residual = float(np.linalg.norm(J @ translation_modes))

    return {
        "status": "PASS" if (np.linalg.norm(r) < 1e-12 and fd_gap < 1e-8
                             and all(v == 43 for v in ranks.values())
                             and translation_residual < 1e-12) else "FAIL",
        "variables": 46, "residuals": 48,
        "residual_order": ["24 panel-plane incidences", "24 unit-edge equations"],
        "parameters": {"theta_C": float(z[44]), "theta_D": float(z[45])},
        "max_abs_residual": float(np.max(np.abs(r))),
        "residual_l2": float(np.linalg.norm(r)),
        "analytic_vs_central_fd_relative_frobenius_gap_by_step": fd_gaps,
        "analytic_vs_central_fd_relative_frobenius_gap": fd_gap,
        "raw_jacobian": {
            "shape": list(J.shape),
            "singular_values": singular.tolist(),
            "rank_at_1e-10_relative": int(np.sum(singular > 1e-10*singular[0])),
            "nullity": int(46-np.sum(singular > 1e-10*singular[0])),
        },
        "translation_gauge_fixed_jacobian": {
            "gauge": "fix the first physical joint centre x_0=(0,0,0)",
            "shape": list(Jg.shape),
            "singular_values": singular_gauge_fixed.tolist(),
            "rank_by_relative_threshold": ranks,
            "smallest_singular_value": float(singular_gauge_fixed[-1]),
            "condition_number": float(singular_gauge_fixed[0]/singular_gauge_fixed[-1]),
        },
        "translation_kernel_residual": translation_residual,
        "scaling": {
            "residual_scales": "1 for plane distances and squared unit-edge residuals",
            "variable_scales": "1 for normalized coordinates, offsets, and radian parameters",
            "note": "The gauge-fixed rank is also reported over four relative SVD thresholds; this is numerical, not interval-certified.",
        },
        "conclusion": (
            "At this exact-radical candidate the augmented static Jacobian has "
            "numerical rank 43 and exactly three detected null directions, the "
            "global translations. After fixing translation, the 48x43 Jacobian "
            "has full column rank with a nonzero smallest singular value. This "
            "supports local isolation of this lift in the anchored Case-3 "
            "parameterized static system, but is not an interval/Krawczyk proof."
        ),
        "epistemic_status": "NUMERICALLY_VERIFIED_LOCAL_INFinitesimal_ISOLATION; INTERVAL_CERTIFICATE_OPEN",
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("Case-3 augmented static Jacobian audit failed")
