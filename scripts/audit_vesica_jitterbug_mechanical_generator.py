"""Audit the DAP-induced panel-spin generator on Stachel's HEUREKA M_O branch.

For each binary DAP sector joining panels a,b to one rigid DAP body d,
the revolute constraints imply
    omega_a - omega_d = alpha_dot_a u_a,
    omega_b - omega_d = alpha_dot_b u_b,
hence the gauge-invariant relative panel spin
    Delta_omega_ab = omega_b - omega_a
                  = alpha_dot_b u_b - alpha_dot_a u_a.
This is an instantaneous generator per unit branch parameter t, not a
finite connection or a physical-time angular velocity.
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


def audit_sample(t: float, eps: float = 1e-6) -> dict:
    twists = _body_twists(t, eps)
    poses, joint_records = configuration(t)
    sectors = []
    all_rates = []
    generator_residuals = []
    frame_map_orthogonality = []
    frame_map_normal_residuals = []

    for k in range(0, len(joint_records), 2):
        pair = joint_records[k:k+2]
        if len(pair) != 2 or pair[0]["dap_id"] != pair[1]["dap_id"]:
            raise AssertionError("each DAP sector must contain exactly two revolute axes")

        rec_a, rec_b = pair
        panel_a, panel_b = rec_a["panel_id"], rec_b["panel_id"]
        dap = rec_a["dap_id"]
        if rec_b["dap_id"] != dap:
            raise AssertionError("DAP pairing changed")

        axis_a, axis_b = unit(rec_a["world_axis"]), unit(rec_b["world_axis"])
        omega_a = twists[panel_a]["omega"]
        omega_b = twists[panel_b]["omega"]
        omega_d = twists[dap]["omega"]
        rate_a = float(axis_a @ (omega_a - omega_d))
        rate_b = float(axis_b @ (omega_b - omega_d))

        direct = omega_b - omega_a
        predicted = rate_b * axis_b - rate_a * axis_a
        residual = float(np.linalg.norm(direct - predicted))
        generator_residuals.append(residual)
        all_rates.extend([rate_a, rate_b])

        _, R_a = poses[panel_a]
        _, R_b = poses[panel_b]
        frame_map = R_b @ R_a.T
        frame_map_orthogonality.append(float(np.linalg.norm(frame_map.T @ frame_map - np.eye(3))))
        n_a, n_b = R_a[:, 2], R_b[:, 2]
        frame_map_normal_residuals.append(float(np.linalg.norm(frame_map @ n_a - n_b)))

        sectors.append({
            "sector_index": k // 2,
            "panel_a": list(rec_a["panel_id"][1]),
            "panel_b": list(rec_b["panel_id"][1]),
            "hinge_rate_a_per_dt": rate_a,
            "hinge_rate_b_per_dt": rate_b,
            "axis_dot": float(axis_a @ axis_b),
            "relative_panel_spin_vector_per_dt": direct.tolist(),
            "predicted_spin_from_hinges_per_dt": predicted.tolist(),
            "spin_generator_skew_per_dt": skew(predicted).tolist(),
            "generator_identity_residual": residual,
            "relative_spin_norm_per_dt": float(np.linalg.norm(direct)),
            "panel_frame_transition": frame_map.tolist(),
            "frame_transition_det": float(np.linalg.det(frame_map)),
        })

    return {
        "t": float(t),
        "finite_difference_eps": float(eps),
        "sector_count": len(sectors),
        "hinge_rate_count": len(all_rates),
        "max_generator_identity_residual": max(generator_residuals),
        "max_frame_transition_orthogonality_residual": max(frame_map_orthogonality),
        "max_frame_transition_normal_mapping_residual": max(frame_map_normal_residuals),
        "sectors": sectors,
    }


def audit() -> dict:
    samples = [0.25, (3.0 - np.sqrt(5.0)) / 2.0, 0.5,
               (np.sqrt(5.0) - 1.0) / 2.0, 0.75]
    coarse = [audit_sample(t, 2e-6) for t in samples]
    fine = [audit_sample(t, 1e-6) for t in samples]
    rate_diffs = []
    for a, b in zip(coarse, fine):
        ra = np.array([[s["hinge_rate_a_per_dt"], s["hinge_rate_b_per_dt"]]
                       for s in a["sectors"]])
        rb = np.array([[s["hinge_rate_a_per_dt"], s["hinge_rate_b_per_dt"]]
                       for s in b["sectors"]])
        rate_diffs.append(float(np.max(np.abs(ra - rb))))

    max_identity = max(x["max_generator_identity_residual"] for x in fine)
    max_orth = max(x["max_frame_transition_orthogonality_residual"] for x in fine)
    max_normal = max(x["max_frame_transition_normal_mapping_residual"] for x in fine)
    accepted = (
        all(x["sector_count"] == 12 and x["hinge_rate_count"] == 24 for x in fine)
        and max_identity < 2e-5
        and max_orth < 2e-10
        and max_normal < 2e-10
        and max(rate_diffs) < 2e-5
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "model": "Stachel HEUREKA octahedral M_O branch: 8 panels, 12 binary DAP sectors, 24 revolute hinges",
        "derived_identity": "omega_b - omega_a = alpha_dot_b*u_b - alpha_dot_a*u_a",
        "generator": "A_ab(t) = skew(alpha_dot_b*u_b - alpha_dot_a*u_a), per unit branch parameter t",
        "samples": fine,
        "refinement": {
            "eps_coarse": 2e-6,
            "eps_fine": 1e-6,
            "max_hinge_rate_difference": max(rate_diffs),
        },
        "residuals": {
            "max_generator_identity": max_identity,
            "max_frame_transition_orthogonality": max_orth,
            "max_frame_transition_normal_mapping": max_normal,
        },
        "epistemic_status": (
            "INSTANTANEOUS_MECHANICAL_GENERATOR_DERIVED_FROM_IDEAL_REVOLUTE_CONSTRAINTS; "
            "NUMERICALLY_CHECKED_ON_FIVE_M_O_SAMPLES; NOT_A_FINITE_CONNECTION; "
            "NOT_PHYSICAL_TIME; NO_HOLONOMY_OR_CURVATURE_CLAIM"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--t", type=float, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit() if args.t is None else audit_sample(args.t)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if report["status"] == "FAIL":
        raise SystemExit("HEUREKA mechanical generator audit failed")


if __name__ == "__main__":
    main()
