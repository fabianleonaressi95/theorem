#!/usr/bin/env python3
"""GEOM-NARESSI-40: compare the two B7 BGTD transports in the fixed v3 star."""
import json
import math
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "audits"))
from b7_bgtd_sheaf_torsion_bridge import get_bgtd_lc_angles

OUT = ROOT / "audits" / "GEOM_NARESSI_40_B7_V3_PATH_GROUPOID_HOLONOMY.json"


def rot(angle):
    c, s = math.cos(float(angle)), math.sin(float(angle))
    return np.array([[c, -s], [s, c]], dtype=float)


def wrap(angle):
    return (float(angle) + math.pi) % (2.0 * math.pi) - math.pi


def audit():
    alpha, _ = get_bgtd_lc_angles()
    # Edge order is e_0..e_6, a_0..a_6, b_0..b_6.
    # P1: L3 -> L2 across b3, then L2 -> U2 across e2.
    # P2: L3 -> U3 across e3, then U3 -> U2 across a3.
    a_e2, a_e3 = float(alpha[2]), float(alpha[3])
    a_a3, a_b3 = float(alpha[10]), float(alpha[17])
    theta_p1 = a_b3 + a_e2
    theta_p2 = a_e3 - a_a3
    P1 = rot(a_e2) @ rot(a_b3)
    P2 = rot(-a_a3) @ rot(a_e3)
    relative = P2.T @ P1
    relative_angle = math.atan2(float(relative[1, 0]), float(relative[0, 0]))
    matrix_residual = float(np.linalg.norm(P1 - P2, ord="fro"))
    result = {
        "audit": "GEOM_NARESSI_40_B7_V3_PATH_GROUPOID_HOLONOMY",
        "status": "NUMERIC diagnostic from the BGTD Levi-Civita angles; not an exact symbolic certificate",
        "vertex": "v3",
        "path_1": ["L3", "L2", "U2"],
        "path_2": ["L3", "U3", "U2"],
        "edge_angles_radians": {
            "e2": a_e2, "e3": a_e3, "a3": a_a3, "b3": a_b3
        },
        "path_1_transport_angle_unwrapped": theta_p1,
        "path_2_transport_angle_unwrapped": theta_p2,
        "path_transport_relative_holonomy_angle_wrapped": wrap(relative_angle),
        "path_transport_matrix_frobenius_difference": matrix_residual,
        "relative_holonomy_matrix": relative.tolist(),
        "interpretation": [
            "The two path transports are distinct for the BGTD connection at v3.",
            "Their relative transport is the groupoid transition around the dual four-cycle.",
            "The combinatorial midpoint obstruction and the nontrivial connection holonomy are separate facts.",
            "This is not yet a stalk-level equivariant operator intertwiner or a Majorana lift."
        ]
    }
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    return result


if __name__ == "__main__":
    audit()
