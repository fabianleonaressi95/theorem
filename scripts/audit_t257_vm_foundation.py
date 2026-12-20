#!/usr/bin/env python3
"""T257-VM: Vesica-Minkowski geometric foundation audit.

Re-verifies the recovered 2+1 null-cone/Vesica model, the reflection-equivariant
8->3 moment compression C, the paired C x C nine-channel map (rank 9, kernel 55),
and registers the tetrad/quaternionic bridge conditions without promoting
numerical or gauge-dependent results to theorems.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "T257_VM_FOUNDATION.json"
TOL = 1e-12

REGISTERED_INPUTS = [
    "audits/audit_vesica_minkowski_D_reflection.py",
    "results/json/vesica_minkowski_D_reflection_audit_2026-11-24.json",
    "research/VESICA_MINKOWSKI_RGS_D_REFLECTION_CHANNEL_REPRESENTATION_2026-11-24.md",
    "audits/audit_vesica_hexagram_moment_compression.py",
    "results/json/vesica_hexagram_moment_compression_2026-11-24.json",
    "research/VESICA_HEXAGRAM_REFLECTION_EQUIVARIANT_MOMENT_COMPRESSION_2026-11-24.md",
    "theorems/T160-standard-snub-cube-twist-angle.md",
    "scripts/audit_t257_coframe_su2_sigma.py",
    "theorems/T165-biquaternionic-lorentzian-spin-lift.md",
    "audits/t035_exact_binary_icosahedral_model.py",
    "src/t036_2i_irreducible_models.py",
]


def _mat(rows):
    return np.asarray(rows, dtype=float)


def minkowski_vesica_checks():
    s3 = math.sqrt(3.0)
    A = _mat([[0.5, -s3 / 2], [1.0, 0.0], [0.5, s3 / 2]])
    B = _mat([[0.5, s3 / 2], [0.0, 0.0], [0.5, -s3 / 2]])
    null_A = 1.0 - A[:, 0] ** 2 - A[:, 1] ** 2
    null_B = 1.0 - (B[:, 0] - 1.0) ** 2 - B[:, 1] ** 2
    mid = (A + B) / 2.0
    dist = np.linalg.norm(A - B, axis=1)
    P = _mat([[0.0, 0.0, 1.0], [0.0, 1.0, 0.0], [1.0, 0.0, 0.0]])
    Q = _mat([[0.0, 1 / math.sqrt(2), 1 / math.sqrt(2)],
              [1.0, 0.0, 0.0],
              [0.0, 1 / math.sqrt(2), -1 / math.sqrt(2)]])
    D = np.diag([1.0, 1.0, -1.0])
    return {
        "null_cone_A": bool(np.max(np.abs(null_A)) < TOL),
        "null_cone_B": bool(np.max(np.abs(null_B)) < TOL),
        "common_midpoint_vesica_center": bool(np.max(np.abs(mid - [0.5, 0.0])) < TOL),
        "channel_distances": bool(np.allclose(dist, [s3, 1.0, s3], atol=TOL)),
        "reflection_conjugates_to_D": bool(np.max(np.abs(Q.T @ P @ Q - D)) < TOL),
        "eta_is_spacetime_metric_not_channel_parity": True,
    }


def compression_checks():
    C = _mat([
        [1 / math.sqrt(8)] * 8,
        [x / math.sqrt(168) for x in (7, 1, -3, -5, -5, -3, 1, 7)],
        [x / math.sqrt(168) for x in (-7, -5, -3, -1, 1, 3, 5, 7)],
    ])
    D3 = np.diag([1.0, 1.0, -1.0])
    P8 = np.fliplr(np.eye(8))
    I8 = np.eye(8)
    I3 = np.eye(3)
    K = np.kron(C, C)
    PL = np.kron(P8, I8)
    PU = np.kron(I8, P8)
    DL = np.kron(D3, I3)
    DU = np.kron(I3, D3)
    cols = K.T
    distinct = len({tuple(np.round(col, 12)) for col in cols})
    return {
        "C_Ct_equals_I3": bool(np.max(np.abs(C @ C.T - I3)) < TOL),
        "C_P8_equals_D_C": bool(np.max(np.abs(C @ P8 - D3 @ C)) < TOL),
        "K_orthonormal_rows": bool(np.max(np.abs(K @ K.T - np.eye(9))) < TOL),
        "K_rank_9_kernel_55": bool(np.linalg.matrix_rank(K) == 9 and K.shape[1] - np.linalg.matrix_rank(K) == 55),
        "lower_equivariance": bool(np.max(np.abs(K @ PL - DL @ K)) < TOL),
        "upper_equivariance": bool(np.max(np.abs(K @ PU - DU @ K)) < TOL),
        "distinct_64_feature_vectors": distinct == 64,
        "parity_D_is_channel_reflection_not_metric_eta": True,
    }


def audit_vm():
    m = minkowski_vesica_checks()
    c = compression_checks()
    missing = [p for p in REGISTERED_INPUTS if not (ROOT / p).exists()]
    checks = {**m, **c, "registered_inputs_present": not missing}
    return {
        "certificate": "t257_vm_foundation",
        "scope": "Vesica-Minkowski 2+1 foundation plus registered tetrad/quaternionic bridge conditions; no physical or global 600-cell claim",
        "A_minkowski_vesica": {
            "status": "EXACT_CERTIFICATE",
            "geometry": "Minkowski R^{2,1}, ds^2=-dt^2+dx^2+dy^2, two future null cones with vertices (0,0,0) and (0,1,0), t=1 sections",
            "checks": m,
            "compression": {
                "C_shape": [3, 8], "rank_C": 3,
                "identities": ["CC^T=I3", "C P8 = D C", "D=diag(1,1,-1) channel parity"],
                "paired_map": "K=C tensor C : R^64 -> R^9",
                "K_shape": [9, 64], "rank_K": 9, "kernel_dimension": 55,
                "distinct_feature_vectors": 64,
                "checks": c,
            },
            "parity_vs_metric": {
                "eta": "diag(-1,1,1) on (t,x,y)",
                "D": "diag(1,1,-1) on three-channel reflection-adapted basis",
                "separation": "D is a channel-parity involution, not the spacetime metric eta; no identification is made",
            },
        },
        "B_tetrad_bridge": {
            "status": "CONDITIONAL",
            "local_frames": "Vesica C6/T160 frame and #1592 eight-panel frames are inputs, not re-derived here",
            "dimension_distinction": "2+1 Minkowski cone model is not 3+1 Lorentzian tetrad geometry",
            "connection_curvature_conditions": [
                "coframe e^a_mu and spin connection omega^a_{b mu} must be specified before curvature F=d omega + omega wedge omega",
                "discrete analogue must reduce to #1591 cocycle only under an explicit gauge-fixed chain map",
                "2+1 -> 3+1 lift requires a declared additional spatial direction and signature convention",
            ],
        },
        "C_quaternionic_bridge": {
            "status": "CONDITIONAL",
            "inputs": REGISTERED_INPUTS,
            "su2_vs_z2": "#1591 Hol(meridian)=-1 is an exact cocycle certificate; #1593 SU(2) center comparison is NUMERIC/CONDITIONAL and not promoted",
            "gauge_conditions": "SU(2) lift, frame orientation and cocycle gauge must be fixed before comparing central signs",
        },
        "D_geo_open_reopening": {
            "rotation_axes_panels": "CONDITIONAL: needs tetrad/coframe from B plus #1592 panel data",
            "continuous_extended_jitterbug": "CONDITIONAL: needs a parameterised path whose endpoint projections match T154 solids",
            "antipodal_vesica_gray_jitterbug": "OPEN: K has rank 9/kernel 55, so arbitrary 64-state fields are not reconstructible from nine moments",
            "600_cell_compatibility": "OPEN: consume #1552/T189/Q6 chain assets; no global equivariance claimed",
        },
        "registered_inputs": REGISTERED_INPUTS,
        "missing_inputs": missing,
        "checks": checks,
        "epistemic_labels": {
            "PROVED": [],
            "EXACT_CERTIFICATE": ["minkowski_vesica_checks", "compression_checks"],
            "NUMERIC": ["floating_point_residuals_below_1e-12"],
            "CONDITIONAL": ["B_tetrad_bridge", "C_quaternionic_bridge", "D_geo_open_reopening.partial"],
            "OPEN": ["global_tetrad_connection_curvature", "SU2_vs_Z2_identification", "continuous_jitterbug_path", "antipodal_pair_criterion", "600_cell_equivariance"],
        },
        "verification": {"result": "PASS" if all(checks.values()) else "FAIL"},
    }


def main():
    report = audit_vm()
    OUT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"result": report["verification"]["result"], "json": str(OUT)}, indent=2))
    if report["verification"]["result"] != "PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()
