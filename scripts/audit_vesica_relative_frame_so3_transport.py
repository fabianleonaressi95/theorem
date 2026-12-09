"""Integrate the relative panel-frame evolution on the HEUREKA M_O branch.

For Q(t)=R_1(t) R_0(t)^T, where R_i are world panel frames,
Qdot = [omega_1]x Q - Q [omega_0]x.
This two-sided equation is integrated on SO(3), rather than incorrectly
integrating (omega_1-omega_0) as though it were the spatial generator of Q.

The interval is an open one-dimensional branch segment. The resulting
endpoint transporter is not called holonomy: no closed loop in configuration
space is constructed here.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
from functools import lru_cache

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_mechanical_transport import _body_twists
from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration


def skew(v):
    x, y, z = np.asarray(v, dtype=float)
    return np.array([[0.0, -z, y], [z, 0.0, -x], [-y, x, 0.0]])


def project_so3(matrix):
    u, _, vt = np.linalg.svd(matrix)
    correction = np.eye(3)
    correction[2, 2] = np.linalg.det(u @ vt)
    return u @ correction @ vt


def sector_panel_pairs(t0: float):
    _, records = configuration(t0)
    pairs = []
    for k in range(0, len(records), 2):
        pair = records[k:k+2]
        if len(pair) != 2 or pair[0]["dap_id"] != pair[1]["dap_id"]:
            raise AssertionError("expected two incident panel hinges per DAP")
        pairs.append((pair[0]["panel_id"], pair[1]["panel_id"]))
    if len(pairs) != 12:
        raise AssertionError(f"expected 12 DAP sectors, got {len(pairs)}")
    return pairs


def direct_relative_frames(t: float, pairs):
    poses, _ = configuration(t)
    return np.stack([
        poses[p1][1] @ poses[p0][1].T
        for p0, p1 in pairs
    ])


def make_angular_velocity_sampler(eps: float):
    @lru_cache(maxsize=None)
    def sample(t_key: float):
        twists = _body_twists(float(t_key), eps)
        return twists
    return sample


def integrate_relative_frames(t0: float, t1: float, pairs, steps: int, eps: float):
    if steps < 2 or steps % 2:
        raise ValueError("steps must be an even integer >= 2")
    sampler = make_angular_velocity_sampler(eps)

    def omegas(t):
        twists = sampler(float(t))
        w0 = np.stack([twists[p0]["omega"] for p0, _ in pairs])
        w1 = np.stack([twists[p1]["omega"] for _, p1 in pairs])
        return w0, w1

    def rhs(t, q):
        w0, w1 = omegas(t)
        return np.stack([
            skew(w1[i]) @ q[i] - q[i] @ skew(w0[i])
            for i in range(len(pairs))
        ])

    q = direct_relative_frames(t0, pairs)
    h = (t1 - t0) / steps
    t = t0
    for _ in range(steps):
        k1 = rhs(t, q)
        k2 = rhs(t + 0.5*h, q + 0.5*h*k1)
        k3 = rhs(t + 0.5*h, q + 0.5*h*k2)
        k4 = rhs(t + h, q + h*k3)
        q = q + (h/6.0)*(k1 + 2*k2 + 2*k3 + k4)
        t += h

    q_projected = np.stack([project_so3(x) for x in q])
    orthogonality = [
        float(np.linalg.norm(x.T @ x - np.eye(3), ord="fro")) for x in q
    ]
    determinants = [float(np.linalg.det(x)) for x in q]
    return q, q_projected, {
        "max_orthogonality_defect_before_projection": max(orthogonality),
        "min_determinant_before_projection": min(determinants),
        "max_projection_correction": max(
            float(np.linalg.norm(a-b, ord="fro"))
            for a, b in zip(q, q_projected)
        ),
        "angular_velocity_sample_count": sampler.cache_info().currsize,
    }


def audit(t0: float = 0.25, t1: float = 0.75, eps: float = 1e-6) -> dict:
    if not t0 < t1:
        raise ValueError("require t0 < t1")
    pairs = sector_panel_pairs(t0)
    direct0 = direct_relative_frames(t0, pairs)
    direct1 = direct_relative_frames(t1, pairs)
    coarse, coarse_so3, coarse_diag = integrate_relative_frames(
        t0, t1, pairs, 48, eps
    )
    fine, fine_so3, fine_diag = integrate_relative_frames(
        t0, t1, pairs, 96, eps
    )

    direct_errors = [
        float(np.linalg.norm(fine_so3[i] - direct1[i], ord="fro"))
        for i in range(len(pairs))
    ]
    refinement_errors = [
        float(np.linalg.norm(fine_so3[i] - coarse_so3[i], ord="fro"))
        for i in range(len(pairs))
    ]
    endpoint_transporters = [
        fine_so3[i] @ direct0[i].T for i in range(len(pairs))
    ]
    transporter_det = [float(np.linalg.det(x)) for x in endpoint_transporters]
    transporter_orth = [
        float(np.linalg.norm(x.T @ x - np.eye(3), ord="fro"))
        for x in endpoint_transporters
    ]

    # The left-trivialized generator of Q is eta = omega_1 - Q omega_0.
    # This differs from omega_1 - omega_0 unless Q=I or a special alignment holds.
    max_generator_correction = 0.0
    for i, (p0, p1) in enumerate(pairs):
        q = direct0[i]
        twists0 = _body_twists(t0, eps)
        eta_correct = twists0[p1]["omega"] - q @ twists0[p0]["omega"]
        eta_naive = twists0[p1]["omega"] - twists0[p0]["omega"]
        max_generator_correction = max(
            max_generator_correction,
            float(np.linalg.norm(eta_correct - eta_naive))
        )

    accepted = (
        max(direct_errors) < 2e-4
        and max(refinement_errors) < 2e-4
        and max(transporter_orth) < 2e-10
        and max(abs(x - 1.0) for x in transporter_det) < 2e-10
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "model": "Stachel HEUREKA M_O ideal 20-body / 24-revolute branch",
        "interval": [float(t0), float(t1)],
        "parameter": "branch parameter t, not physical time",
        "sector_count": len(pairs),
        "definition": "Q_i(t)=R_panel1(t) R_panel0(t)^T",
        "evolution_equation": "Qdot = [omega_1]_x Q - Q [omega_0]_x",
        "left_trivialized_generator": "eta = omega_1 - Q omega_0",
        "integration": {
            "method": "classical RK4 on matrix evolution; SO(3) projection only for endpoint comparison",
            "coarse_steps": 48,
            "fine_steps": 96,
            "finite_difference_eps": float(eps),
            "coarse_diagnostics": coarse_diag,
            "fine_diagnostics": fine_diag,
        },
        "max_fine_integrated_vs_direct_endpoint_frobenius": max(direct_errors),
        "max_coarse_vs_fine_endpoint_frobenius": max(refinement_errors),
        "max_generator_difference_from_naive_omega1_minus_omega0_at_start": max_generator_correction,
        "endpoint_transporter": {
            "definition": "U_i(t1,t0)=Q_i(t1) Q_i(t0)^T",
            "max_orthogonality_defect": max(transporter_orth),
            "max_abs_determinant_minus_one": max(abs(x-1.0) for x in transporter_det),
            "sector_matrices": [x.tolist() for x in endpoint_transporters],
        },
        "epistemic_status": (
            "NUMERICALLY_INTEGRATED_RELATIVE_FRAME_EVOLUTION_ON_AN_OPEN_1D_BRANCH; "
            "NOT_CLOSED_LOOP_HOLONOMY; NOT_CARTAN_CURVATURE; NOT_PHYSICAL_TIME_DYNAMICS"
        ),
        "holonomy_boundary": (
            "A single open interval in a one-dimensional branch defines endpoint "
            "transport, not curvature or nontrivial holonomy. A genuine holonomy "
            "test requires a closed path in a multidimensional configuration/base "
            "space and comparison of path-ordered transport around that loop."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--t0", type=float, default=0.25)
    parser.add_argument("--t1", type=float, default=0.75)
    parser.add_argument("--eps", type=float, default=1e-6)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit(args.t0, args.t1, args.eps)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\\n", encoding="utf-8")
    print(rendered)
    if report["status"] != "PASS":
        raise SystemExit("relative SO(3) transport audit failed")


if __name__ == "__main__":
    main()
