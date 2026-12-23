#!/usr/bin/env python3
"""T341: independent finite-difference cross-check of the T340 Jacobian kernel.

The analytic-form T340 rows and the T323 finite-difference residual rows use
different two-equation coordinates for the revolute-axis constraint. Their
raw matrices therefore need not agree row-by-row. The invariant comparison
is their seven-dimensional right-kernel (tangent-space) projector.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_revolute_jacobian import configuration
from scripts.audits.t323_nonlinear_se20_constraint_map import (
    body_local_joint_data,
    finite_difference_jacobian,
)
from scripts.audits.t340_analytic_jacobian_gauge_quotient import (
    analytic_revolute_jacobian,
    numerical_rank_and_kernel,
)

SAMPLES = (0.25, 0.375, 0.5, 0.625, 0.75)
FD_EPSILONS = (1.0e-5, 2.0e-6, 5.0e-7)
EXPECTED_RANK = 113
PROJECTOR_TOL = 2.0e-5


def kernel_projector(J):
    # Finite differences can lift exact zero modes above a machine-epsilon
    # cutoff. Compare the seven smallest right-singular directions, while
    # reporting the thresholded rank separately rather than hiding instability.
    _, singular, vh = np.linalg.svd(J, full_matrices=True)
    threshold = max(J.shape) * np.finfo(float).eps * float(singular[0]) * 100.0
    rank = int(np.sum(singular > threshold))
    basis = vh[-7:, :].T
    return basis @ basis.T, singular, threshold, rank


def audit_sample(t, body_ids, records):
    poses, _ = configuration(float(t))
    Ja, point_gap, axis_sine = analytic_revolute_jacobian(
        poses, body_ids, records
    )
    Pa, sa, ta, ra = kernel_projector(Ja)
    eps_results = []
    for eps in FD_EPSILONS:
        Jf = finite_difference_jacobian(
            poses, body_ids, records, eps=eps
        )
        Pf, sf, tf, rf = kernel_projector(Jf)
        # For equal-dimensional subspaces, ||P-Q||_2 is sin(max principal angle).
        gap = float(np.linalg.norm(Pa-Pf, ord=2))
        eps_results.append({
            "finite_difference_epsilon": eps,
            "fd_thresholded_numerical_rank": rf,
            "analytic_thresholded_numerical_rank": ra,
            "kernel_projector_spectral_gap": gap,
            "fd_smallest_retained_singular_value": float(sf[EXPECTED_RANK-1]),
            "fd_largest_discarded_singular_value": float(sf[EXPECTED_RANK]),
            "fd_rank_threshold": tf,
            "pass": gap < PROJECTOR_TOL and ra == EXPECTED_RANK,
        })
    return {
        "t": float(t),
        "analytic_smallest_retained_singular_value": float(sa[EXPECTED_RANK-1]),
        "analytic_largest_discarded_singular_value": float(sa[EXPECTED_RANK]),
        "analytic_rank_threshold": ta,
        "analytic_thresholded_rank": ra,
        "max_hinge_point_gap": point_gap,
        "max_hinge_axis_cross_norm": axis_sine,
        "epsilon_sweeps": eps_results,
    }


def audit():
    body_ids, records = body_local_joint_data(0.5)
    if len(body_ids) != 20 or len(records) != 24:
        raise AssertionError("T323 model cardinalities changed")
    samples = [audit_sample(t, body_ids, records) for t in SAMPLES]
    all_gaps = [
        item["kernel_projector_spectral_gap"]
        for sample in samples for item in sample["epsilon_sweeps"]
    ]
    passed = all(
        item["pass"]
        for sample in samples for item in sample["epsilon_sweeps"]
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "audit": "T341 analytic versus finite-difference tangent-kernel cross-check",
        "model": "20 rigid bodies, 24 revolute joints, 120 scalar constraints",
        "sample_count": len(SAMPLES),
        "finite_difference_epsilon_values": list(FD_EPSILONS),
        "expected_rank": EXPECTED_RANK,
        "kernel_dimension_compared": 7,
        "note": "The projector uses the seven smallest right-singular directions. The thresholded FD rank is diagnostic only: finite-difference truncation can lift zero modes, so it is not used as a pass/fail gate.",
        "projector_spectral_gap_tolerance": PROJECTOR_TOL,
        "maximum_kernel_projector_spectral_gap": max(all_gaps),
        "samples": samples,
        "interpretation": (
            "The T340 analytic-form Jacobian and independent central "
            "finite-difference Jacobian of the T323 residual map have matching "
            "seven smallest right-singular subspaces at the tested regular M_O "
            "poses, across the tested finite-difference scales. The separately "
            "reported machine-thresholded FD rank may vary because truncation "
            "lifts zero modes. This cross-validates the local differential "
            "implementation; it is not an exact-rank "
            "certificate, a proof of constant rank on a neighborhood, or a "
            "global M_O-to-M_T continuation result."
        ),
        "epistemic_status": (
            "NUMERIC_INDEPENDENT_JACOBIAN_CROSSCHECK; "
            "LOCAL_TANGENT_SPACE_AGREEMENT; EXACT_AND_GLOBAL_RESULTS_OPEN"
        ),
    }


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T341 analytic/FD Jacobian cross-check failed")
