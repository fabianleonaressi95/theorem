"""Integrate the hinge-derived relative panel-frame map along Stachel's M_O branch.

For Q_ab=R_b^T R_a, the exact right-trivialized ODE is
    Q_dot = Q Xi_ab,
    Xi_ab = -R_a^T [omega_b-omega_a]_x R_a.
The revolute constraints determine omega_b-omega_a from the two signed
hinge rates at their common DAP. Midpoint Lie-group integration is compared
with the analytical endpoint frame map. Scope: this one-dimensional branch.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_mechanical_transport import _body_twists
from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration, unit


def skew(v):
    x, y, z = np.asarray(v, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def exp_so3_vector(v):
    v = np.asarray(v, dtype=float)
    theta = float(np.linalg.norm(v))
    K = skew(v)
    if theta < 1e-10:
        return np.eye(3) + K + 0.5 * (K @ K)
    return np.eye(3) + (np.sin(theta) / theta) * K + ((1.0 - np.cos(theta)) / theta**2) * (K @ K)


def sector_generators(t, eps):
    twists = _body_twists(t, eps)
    poses, records = configuration(t)
    out = []
    for k in range(0, len(records), 2):
        a, b = records[k:k+2]
        if a["dap_id"] != b["dap_id"]:
            raise AssertionError("invalid DAP hinge pairing")
        pa, pb, d = a["panel_id"], b["panel_id"], a["dap_id"]
        ua, ub = unit(a["world_axis"]), unit(b["world_axis"])
        alpha_a = float(ua @ (twists[pa]["omega"] - twists[d]["omega"]))
        alpha_b = float(ub @ (twists[pb]["omega"] - twists[d]["omega"]))
        delta = alpha_b * ub - alpha_a * ua
        Ra = poses[pa][1]
        eta = -Ra.T @ delta
        out.append((pa, pb, eta))
    return out


def exact_relative_maps(t):
    poses, records = configuration(t)
    return [
        poses[records[k+1]["panel_id"]][1].T @ poses[records[k]["panel_id"]][1]
        for k in range(0, len(records), 2)
    ]


def integrate(step, t0=0.25, t1=0.75, eps=2e-6):
    nsteps = int(round((t1 - t0) / step))
    h = (t1 - t0) / nsteps
    Q = [q.copy() for q in exact_relative_maps(t0)]
    target = exact_relative_maps(t1)
    for j in range(nsteps):
        tm = t0 + (j + 0.5) * h
        fields = sector_generators(tm, eps)
        if len(fields) != len(Q):
            raise AssertionError("DAP sector count changed along branch")
        for i, (_, _, eta) in enumerate(fields):
            Q[i] = Q[i] @ exp_so3_vector(eta * h)
    errors = [float(np.linalg.norm(q - q1)) for q, q1 in zip(Q, target)]
    orth = [float(np.linalg.norm(q.T @ q - np.eye(3))) for q in Q]
    det = [abs(float(np.linalg.det(q)) - 1.0) for q in Q]
    return {
        "step": h,
        "steps": nsteps,
        "max_endpoint_frame_error": max(errors),
        "rms_endpoint_frame_error": float(np.sqrt(np.mean(np.square(errors)))),
        "max_orthogonality_residual": max(orth),
        "max_determinant_residual": max(det),
    }


def audit():
    coarse = integrate(0.02)
    fine = integrate(0.01)
    accepted = (
        fine["max_endpoint_frame_error"] < coarse["max_endpoint_frame_error"]
        and fine["max_endpoint_frame_error"] < 2e-4
        and fine["max_orthogonality_residual"] < 2e-10
        and fine["max_determinant_residual"] < 2e-10
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "branch": "Stachel HEUREKA M_O, t in [0.25, 0.75]",
        "ode": "Q_ab_dot = Q_ab Xi_ab; Xi_ab = skew(-R_a^T (alpha_dot_b*u_b - alpha_dot_a*u_a))",
        "integration": "midpoint Lie-group product of SO(3) exponentials",
        "coarse": coarse,
        "fine": fine,
        "epistemic_status": (
            "FINITE_RELATIVE_FRAME_TRANSPORT_INTEGRATED_ALONG_DECLARED_ONE_DIMENSIONAL_M_O_BRANCH; "
            "NOT_A_CONNECTION_ON_FULL_CONFIGURATION_SPACE; NO_CURVATURE_OR_PHYSICAL_TIME_CLAIM"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit()
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if report["status"] != "PASS":
        raise SystemExit("HEUREKA relative-frame transport integration failed")


if __name__ == "__main__":
    main()
