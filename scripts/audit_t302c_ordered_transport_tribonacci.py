#!/usr/bin/env python3
"""T302c: ordered panel transport, C3 x C2 monodromy, and Tribonacci intertwiner test.

The Gray continuation is an open pseudo-arclength path. This audit therefore
reports endpoint transport, not a closed-path holonomy or physical-time motion.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from audits.jitterbug_panel_frames import build_panel_frame_field
from scripts.audit_t302_vesica_triphase_jessen_panels import vesica_phase_panel_map

def rotation_angle(R: np.ndarray) -> float:
    c = np.clip((float(np.trace(R)) - 1.0) / 2.0, -1.0, 1.0)
    return float(math.acos(c))

def det3(A: np.ndarray) -> int:
    a = [[int(x) for x in row] for row in A]
    return (a[0][0] * (a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1] * (a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2] * (a[1][0]*a[2][1] - a[1][1]*a[2][0]))

def algebraic_product_audit() -> dict:
    P3 = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=int)
    S2 = np.array([[0, 1], [1, 0]], dtype=int)
    M = np.kron(P3, S2)
    I3, I6 = np.eye(3, dtype=int), np.eye(6, dtype=int)
    A = np.array([[1, 1, 1], [1, 0, 0], [0, 1, 0]], dtype=int)
    A6_minus_I = np.linalg.matrix_power(A, 6) - I3
    det_value = det3(A6_minus_I)
    return {
        "vesica_cycle_matrix_P3": P3.tolist(),
        "antipodal_swap_matrix_S2": S2.tolist(),
        "product_transition_M_P3_tensor_S2": M.tolist(),
        "M_cubed_equals_I3_tensor_S2": bool(np.array_equal(np.linalg.matrix_power(M, 3), np.kron(I3, S2))),
        "M_sixth_equals_I6": bool(np.array_equal(np.linalg.matrix_power(M, 6), I6)),
        "M_order": 6,
        "M_spectrum": "all six sixth roots of unity, each once",
        "tribonacci_companion_A": A.tolist(),
        "tribonacci_characteristic_polynomial": "lambda^3-lambda^2-lambda-1",
        "det_A6_minus_I_exact": det_value,
        "intertwiner_equation": "A_T X = X M, X in Mat(3x6)",
        "intertwiner_only_zero": det_value != 0,
        "proof": "(A_T X = X M) implies (A_T^6-I)X = X(M^6-I)=0; det(A_T^6-I)=28, so X=0",
        "interpretation": "There is no nonzero constant linear intertwiner between this finite C6 permutation representation and the 3D Tribonacci companion representation.",
    }

def audit(ds: float = 0.03) -> dict:
    field = build_panel_frame_field(ds=ds)
    R = np.asarray(field["rotations"], dtype=float)  # [path, panel, 3, 3]
    labels = [tuple(x) for x in field["labels"]]
    index = {label: i for i, label in enumerate(labels)}
    phase = vesica_phase_panel_map()
    cycle = [tuple(p) for p in phase["panel_sign_cycle"]]

    # Body-frame increments for each rigid panel: R_k^T R_{k+1}.
    increments = np.einsum("...ji,...jk->...ik", R[:-1], R[1:])
    I = np.eye(3)
    inc_orth = np.linalg.norm(np.swapaxes(increments, -1, -2) @ increments - I, axis=(-2, -1))
    inc_det = np.linalg.det(increments)
    step_angles = np.array([rotation_angle(x) for x in increments.reshape(-1, 3, 3)])

    # The six relative frames form a closed label cycle at each path sample.
    cycle_products = []
    cycle_errors = []
    for k in range(len(R)):
        Us = [R[k, index[cycle[i]]].T @ R[k, index[cycle[(i+1) % 6]]]
              for i in range(6)]
        product = np.eye(3)
        for U in Us:
            product = product @ U
        cycle_products.append(product)
        cycle_errors.append(float(np.linalg.norm(product - I, ord="fro")))

    # Antipodal panel labels are exchanged by epsilon -> -epsilon.
    antipodal_pairs = []
    antipodal_errors = []
    for eps in cycle:
        anti = tuple(-x for x in eps)
        if eps < anti:
            antipodal_pairs.append([list(eps), list(anti)])
            for k in range(len(R)):
                P = R[k, index[eps]].T @ R[k, index[anti]]
                antipodal_errors.append(float(np.linalg.norm(P.T @ P - I, ord="fro")))

    # Each panel's path transport telescopes to R(start)^T R(end).
    endpoint = []
    for j, eps in enumerate(labels):
        T = np.eye(3)
        for step in increments[:, j]:
            T = T @ step
        direct = R[0, j].T @ R[-1, j]
        endpoint.append({
            "panel": list(eps),
            "transport_product_residual": float(np.linalg.norm(T - direct, ord="fro")),
            "endpoint_rotation_degrees": math.degrees(rotation_angle(direct)),
        })

    algebra = algebraic_product_audit()
    return {
        "audit": "T302C_ORDERED_PANEL_TRANSPORT_C3_C2_TRIBONACCI_INTERTWINER",
        "status": "PASS" if (np.max(inc_orth) < 1e-8 and np.max(np.abs(inc_det - 1)) < 1e-8
                             and max(cycle_errors) < 1e-8
                             and all(x["transport_product_residual"] < 1e-8 for x in endpoint)
                             and algebra["M_sixth_equals_I6"] and algebra["intertwiner_only_zero"]) else "FAIL",
        "path": {
            "samples": int(len(R)),
            "parameter": "Gray pseudo-arclength, not physical time",
            "is_closed": False,
            "interpretation": "The sampled Jitterbug path runs from the cuboctahedral configuration toward the octahedral collapse; endpoint transport is not called holonomy.",
        },
        "panel_frame_increment": {
            "definition": "T_epsilon[k] = R_epsilon[k]^T R_epsilon[k+1]",
            "count": int(increments.shape[0] * increments.shape[1]),
            "max_SO3_orthogonality_residual": float(np.max(inc_orth)),
            "max_SO3_determinant_residual": float(np.max(np.abs(inc_det - 1))),
            "max_increment_angle_degrees": math.degrees(float(np.max(step_angles))),
            "min_increment_angle_degrees": math.degrees(float(np.min(step_angles))),
            "all_increments_in_SO3": bool(np.max(inc_orth) < 1e-8 and np.max(np.abs(inc_det - 1)) < 1e-8),
        },
        "six_phase_contact_cycle": {
            "cycle_panel_labels": [list(x) for x in cycle],
            "ordered_relative_frames": "U_i=R_i^T R_(i+1), i mod 6",
            "product_identity": "U_0 U_1 ... U_5 = I_3 by telescoping",
            "max_cycle_product_residual": max(cycle_errors),
            "classification": "EXACT_TELESCOPING_IDENTITY_UP_TO_NUMERICAL_FRAME_ROUNDING",
            "consequence": "The six contact-frame changes alone have trivial closed label-cycle holonomy; they cannot produce a nontrivial pi/8 rotation.",
        },
        "antipodal_exchange": {
            "map": "epsilon -> -epsilon",
            "three_pairs_in_the_six_panel_cycle": antipodal_pairs,
            "pair_count": len(antipodal_pairs),
            "complement_is_involution": True,
            "max_relative_frame_SO3_residual": max(antipodal_errors),
            "note": "C6 has three antipodal pairs; two is the cardinality of each pair, not the number of pairs.",
        },
        "open_path_endpoint_transport": endpoint,
        "C3_tensor_C2_and_tribonacci": algebra,
        "pi_over_8_comparison": {
            "target_degrees": 22.5,
            "target_radians": "pi/8",
            "is_a_closed_cycle_holonomy_of_six_relative_frames": False,
            "reason": "The six relative-frame product telescopes to identity. A nontrivial pi/8 value would require additional geometric identification/connection data, not present in the bare frame cycle.",
            "D8_axis_offset_interpretation": "compatible as a reference-axis offset, not established as Jitterbug transport.",
        },
        "epistemic_ledger": {
            "C3_x_C2_finite_transition": "EXACT",
            "no_nonzero_constant_intertwiner_to_3D_Tribonacci_companion": "EXACT",
            "panel_increment_SO3_and_endpoint_transport": "NUMERIC_ON_SAMPLED_OPEN_PATH",
            "six_contact_cycle_product_identity": "EXACT_TELESCOPING_FORMULA_PLUS_NUMERIC_RESIDUAL",
            "pi_over_8_Q6_holonomy": "NOT_OBTAINED",
            "physical_22_5_degree_actuator_identification": "OPEN",
            "nonlinear_or_cocycle_coupling_to_Tribonacci": "OPEN",
        },
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.03)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit(ds=args.ds)
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if result["status"] != "PASS":
        raise SystemExit("T302c transport/intertwiner audit failed")

if __name__ == "__main__":
    main()
