"""Extract the mechanically admissible HEUREKA M_O tangent as hinge-rate data.

The 20-body/24-revolute Jacobian supplies a one-dimensional internal tangent
(after quotienting SE(3)). This audit differentiates the analytical body poses,
checks all 24 revolute constraints, extracts the 24 signed hinge rates, and
compares panel-to-panel angular-velocity axes with the centroid-ray comparator.

The comparison is diagnostic only: a tangent vector is not itself a finite
SO(3) connection, and axis alignment does not establish a Cartan connection.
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

from scripts.audit_vesica_jitterbug_revolute_jacobian import (
    branch_tangent, configuration, jacobian_at, unit,
)


def _body_twists(t: float, eps: float):
    tangent, _, tangent_ids = branch_tangent(t, eps=eps)
    _, poses, pose_ids = jacobian_at(t)
    if tangent_ids != pose_ids:
        raise AssertionError("body ordering differs between tangent and Jacobian")
    index = {body_id: i for i, body_id in enumerate(pose_ids)}
    twists = {}
    for body_id, i in index.items():
        twists[body_id] = {
            "velocity": tangent[6*i:6*i+3],
            "omega": tangent[6*i+3:6*i+6],
            "origin": poses[body_id][0],
        }
    return twists


def audit_sample(t: float, eps: float = 2e-6) -> dict:
    twists = _body_twists(t, eps)
    poses, joint_records = configuration(t)
    rates = []
    point_residuals = []
    transverse_residuals = []
    ray_axis_alignments = []
    dap_axis_angle_errors = []
    joint_details = []

    for joint_index in range(0, len(joint_records), 2):
        pair = joint_records[joint_index:joint_index+2]
        if len(pair) != 2 or pair[0]["dap_id"] != pair[1]["dap_id"]:
            raise AssertionError("expected two hinge axes on each binary DAP body")
        local_rates = []
        panel_omegas = []
        panel_centroids = []
        point = np.asarray(pair[0]["point"], dtype=float)
        dap_axis_0 = unit(pair[0]["world_axis"])
        dap_axis_1 = unit(pair[1]["world_axis"])
        # Stachel DAP geometry: adjacent outward panel normals have dot +1/3.
        dap_axis_cosine = float(dap_axis_0 @ dap_axis_1)
        dap_axis_angle_errors.append(abs(dap_axis_cosine - 1.0/3.0))

        for axis_record in pair:
            panel_id, dap_id = axis_record["panel_id"], axis_record["dap_id"]
            panel, dap = twists[panel_id], twists[dap_id]
            axis = unit(axis_record["world_axis"])
            rp = point - panel["origin"]
            rd = point - dap["origin"]
            vp = panel["velocity"] + np.cross(panel["omega"], rp)
            vd = dap["velocity"] + np.cross(dap["omega"], rd)
            rel_omega = panel["omega"] - dap["omega"]
            hinge_rate = float(axis @ rel_omega)
            transverse = rel_omega - hinge_rate * axis
            point_residuals.append(float(np.linalg.norm(vp - vd)))
            transverse_residuals.append(float(np.linalg.norm(transverse)))
            rates.append(hinge_rate)
            local_rates.append(hinge_rate)
            panel_omegas.append(panel["omega"])
            panel_centroids.append(panel["origin"])

        # Compare the mechanically reconstructed relative panel spin with
        # the axis of the shortest-arc centroid-ray rotation at this DAP.
        ra = unit(panel_centroids[0] - point)
        rb = unit(panel_centroids[1] - point)
        ray_axis_raw = np.cross(ra, rb)
        ray_axis_norm = float(np.linalg.norm(ray_axis_raw))
        rel_panel_omega = panel_omegas[1] - panel_omegas[0]
        # Revolute constraints imply omega_panel - omega_DAP = alpha_dot * u.
        # Subtracting the two hinge relations eliminates the shared DAP spin:
        # omega_panel_1 - omega_panel_0 = alpha_dot_1*u_1 - alpha_dot_0*u_0.
        mechanical_rel_panel_omega = local_rates[1] * dap_axis_1 - local_rates[0] * dap_axis_0
        hinge_reconstruction_residual = float(np.linalg.norm(
            rel_panel_omega - mechanical_rel_panel_omega
        ))
        rel_norm = float(np.linalg.norm(rel_panel_omega))
        if ray_axis_norm > 1e-12 and rel_norm > 1e-12:
            ray_axis = ray_axis_raw / ray_axis_norm
            alignment = float(abs(ray_axis @ (rel_panel_omega / rel_norm)))
            ray_axis_alignments.append(alignment)
        else:
            alignment = None

        joint_details.append({
            "joint_index": joint_index // 2,
            "hinge_rates_signed_per_pseudo_arclength": local_rates,
            "relative_panel_angular_speed_per_pseudo_arclength": rel_norm,
            "relative_panel_angular_velocity_vector_per_pseudo_arclength": rel_panel_omega.tolist(),
            "hinge_rate_reconstruction_vector": mechanical_rel_panel_omega.tolist(),
            "hinge_rate_reconstruction_residual": hinge_reconstruction_residual,
            "dap_axes_world": [dap_axis_0.tolist(), dap_axis_1.tolist()],
            "panel_ids": [list(pair[0]["panel_id"]), list(pair[1]["panel_id"])],
            "centroid_ray_vs_mechanical_spin_axis_abs_cosine": alignment,
        })

    # Gauge-invariant rates: a common global angular velocity cancels from
    # every panel-minus-DAP relative angular velocity.
    return {
        "t": float(t),
        "finite_difference_eps": float(eps),
        "body_count": len(poses),
        "revolute_joint_count": len(joint_records),
        "hinge_axis_count": len(rates),
        "signed_hinge_rates_per_dt": rates,
        "dap_axis_cosines": [float(unit(pair[0]["world_axis"]) @ unit(pair[1]["world_axis"])) for pair in [joint_records[k:k+2] for k in range(0, len(joint_records), 2)]],
        "max_abs_dap_axis_cosine_minus_one_third": max(dap_axis_angle_errors),
        "dap_axis_angle_rad": float(np.arccos(1.0/3.0)),
        "hinge_rates_signed_per_pseudo_arclength": rates,
        "max_joint_point_velocity_mismatch": max(point_residuals),
        "max_transverse_relative_angular_velocity": max(transverse_residuals),
        "max_abs_centroid_ray_mechanical_axis_cosine": (
            max(ray_axis_alignments) if ray_axis_alignments else None
        ),
        "max_hinge_rate_reconstruction_residual": max(
            item["hinge_rate_reconstruction_residual"] for item in joint_details
        ),
        "min_abs_centroid_ray_mechanical_axis_cosine": (
            min(ray_axis_alignments) if ray_axis_alignments else None
        ),
        "joint_details": joint_details,
    }


def audit() -> dict:
    samples = [0.25, (3.0-np.sqrt(5.0))/2.0, 0.5,
               (np.sqrt(5.0)-1.0)/2.0, 0.75]
    reports = [audit_sample(t, 2e-6) for t in samples]
    refined = [audit_sample(t, 1e-6) for t in samples]
    rate_diffs = [
        np.max(np.abs(np.asarray(a["hinge_rates_signed_per_pseudo_arclength"])
                      - np.asarray(b["hinge_rates_signed_per_pseudo_arclength"])))
        for a, b in zip(reports, refined)
    ]
    accepted = (
        all(x["hinge_axis_count"] == 24 for x in reports)
        and max(x["max_joint_point_velocity_mismatch"] for x in reports) < 2e-5
        and max(x["max_transverse_relative_angular_velocity"] for x in reports) < 2e-5
        and max(rate_diffs) < 2e-5
        and max(x["max_hinge_rate_reconstruction_residual"] for x in reports) < 2e-5
        and max(x["max_abs_dap_axis_cosine_minus_one_third"] for x in reports) < 2e-8
    )
    return {
        "status": "PASS" if accepted else "FAIL",
        "model": "Stachel HEUREKA octahedral branch M_O; 20 bodies, 24 revolute joints",
        "tangent_parameter": "Stachel branch parameter t; derivatives are per unit t, not physical time",
        "mechanical_connection_data": (
            "24 signed scalar hinge rates extracted from the unique non-rigid "
            "Jacobian-kernel tangent; these are gauge-invariant under global SE(3)"
        ),
        "comparison": (
            "At each binary DAP body, compare the axis of relative panel angular "
            "velocity with the axis of the shortest-arc rotation between the two "
            "joint-to-panel-centroid rays. This is a diagnostic comparison, not "
            "an identification of the two transport laws."
        ),
        "finite_difference_refinement": {
            "eps_coarse": 2e-6,
            "eps_fine": 1e-6,
            "max_abs_hinge_rate_difference": float(max(rate_diffs)),
            "per_sample_max_abs_differences": [float(x) for x in rate_diffs],
        },
        "dap_sector_geometry": {
            "definition": "theta_DAP = arccos(n_a dot n_b) for the two DAP axes; this is a geometric sector angle, not the fine-structure constant alpha_fs",
            "expected_cosine": 1.0/3.0,
            "dap_sector_angle_rad": float(np.arccos(1.0/3.0)),
            "max_abs_cosine_error": max(x["max_abs_dap_axis_cosine_minus_one_third"] for x in reports),
            "status": "NUMERICALLY_CHECKED_ON_M_O_REFERENCE_BRANCH; DISTINCT_FROM_ALPHA_FS",
        },
        "max_joint_point_velocity_mismatch": max(x["max_joint_point_velocity_mismatch"] for x in reports),
        "max_transverse_relative_angular_velocity": max(x["max_transverse_relative_angular_velocity"] for x in reports),
        "max_hinge_rate_reconstruction_residual": max(
            x["max_hinge_rate_reconstruction_residual"] for x in reports
        ),
        "relative_spin_identity": (
            "omega_panel_1 - omega_panel_0 = alpha_dot_1*u_1 - alpha_dot_0*u_0; "
            "the common DAP angular velocity cancels exactly"
        ),
        "residuals": {
            "max_joint_point_velocity_mismatch": max(
                x["max_joint_point_velocity_mismatch"] for x in reports),
            "max_transverse_relative_angular_velocity": max(
                x["max_transverse_relative_angular_velocity"] for x in reports),
            "max_abs_dap_axis_cosine_minus_one_third": max(x["max_abs_dap_axis_cosine_minus_one_third"] for x in reports),
        },
        "max_abs_dap_axis_cosine_minus_one_third": max(x["max_abs_dap_axis_cosine_minus_one_third"] for x in reports),
        "samples": reports,
        "epistemic_status": (
            "NUMERICALLY_RECONSTRUCTED_DAP_ALPHA_GEOMETRY_AND_KINEMATIC_TANGENT; "
            "NOT_A_FINITE_CARTAN_CONNECTION; NOT_PHYSICAL_TIME_OR_DYNAMICS; "
            "NO_CURVATURE_CLAIM"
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
        args.output.write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)
    if report["status"] == "FAIL":
        raise SystemExit("HEUREKA mechanical transport audit failed")


if __name__ == "__main__":
    main()
