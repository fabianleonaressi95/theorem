"""Line-intersection coordinates for the Case-3 panel-incidence nullspace.

For each physical cube edge e=(p,q), its joint centre lies on the
intersection of the two panel planes n_p.x=h_p and n_q.x=h_q.
When n_p and n_q are nonparallel this intersection is an affine line.
The resulting 20 coordinates (8 panel offsets, 12 line parameters) give
an explicit, non-orthogonal chart of the 20-dimensional kernel of the
24x44 incidence matrix.

The 24 unit-edge constraints become homogeneous quadratic equations
y.T @ H_k @ y = 1 in these coordinates. This is a coordinate reduction,
not a feasibility or nonexistence certificate.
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

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    PANEL_LABELS, assemble,
)


def line_coordinate_map(data, parallel_tol: float = 1e-10):
    """Return B with q=B@y, y=(8 panel offsets, 12 edge-line parameters).

    q uses the existing 44-vector convention: first 36 joint coordinates
    (xyz, edge-major), then 8 panel offsets (PANEL_LABELS insertion order).
    """
    edges = list(data["physical_edges"])
    panels = list(PANEL_LABELS)
    normals = data["panel_normals"]
    panel_index = {panel: i for i, panel in enumerate(panels)}
    edge_index = {edge: i for i, edge in enumerate(edges)}
    B = np.zeros((44, len(panels) + len(edges)), dtype=float)

    # q[36:] stores the h_p coordinates directly.
    for panel, ip in panel_index.items():
        B[36 + ip, ip] = 1.0

    line_diagnostics = []
    for edge, ie in edge_index.items():
        p, q = edge
        np_, nq = normals[p], normals[q]
        direction = np.cross(np_, nq)
        denom = float(direction @ direction)
        if denom <= parallel_tol**2:
            raise ValueError(
                f"panel normals are parallel for physical edge {edge}; "
                f"||n_p x n_q||={np.sqrt(denom):.3e}"
            )

        # x0 = h_p (n_q x d)/|d|^2 + h_q (d x n_p)/|d|^2.
        coeff_p = np.cross(nq, direction) / denom
        coeff_q = np.cross(direction, np_) / denom
        for axis in range(3):
            row = 3 * ie + axis
            B[row, panel_index[p]] = coeff_p[axis]
            B[row, panel_index[q]] = coeff_q[axis]
            B[row, len(panels) + ie] = direction[axis]
        line_diagnostics.append({
            "edge_index": ie,
            "panels": [PANEL_LABELS[p], PANEL_LABELS[q]],
            "cross_norm": float(np.sqrt(denom)),
        })
    return B, line_diagnostics


def quadratic_metric_matrices(data, B):
    """Build H_k so every unit panel edge obeys y.T H_k y = 1."""
    edges = list(data["physical_edges"])
    edge_index = {edge: i for i, edge in enumerate(edges)}
    matrices = []
    metadata = []
    for panel, ea, eb in data["metric_pairs"]:
        ia, ib = edge_index[ea], edge_index[eb]
        Ra = B[3 * ia:3 * ia + 3, :]
        Rb = B[3 * ib:3 * ib + 3, :]
        delta = Ra - Rb
        H = delta.T @ delta
        matrices.append(H)
        metadata.append({
            "panel": PANEL_LABELS[panel],
            "joint_a": [PANEL_LABELS[ea[0]], PANEL_LABELS[ea[1]]],
            "joint_b": [PANEL_LABELS[eb[0]], PANEL_LABELS[eb[1]]],
        })
    return np.asarray(matrices), metadata


def audit(theta_c=0.7, theta_d=1.3, seed=20261204, samples=8, data=None):
    if data is None:
        data = assemble(theta_c, theta_d)
    A = np.asarray(data["plane_matrix"], dtype=float)
    B, lines = line_coordinate_map(data)
    rank_B = int(np.linalg.matrix_rank(B, tol=1e-10))
    if rank_B != 20:
        raise ValueError(f"line-coordinate map has rank {rank_B}, expected 20")

    # Compare subspaces, not coordinates: B is not an orthonormal SVD basis.
    _u, singular, vt = np.linalg.svd(A, full_matrices=True)
    rank_A = int(np.sum(singular > 1e-10))
    N = vt[rank_A:].T
    Qb, _ = np.linalg.qr(B)
    Qn = N
    projector_error = float(np.linalg.norm(
        Qb @ Qb.T - Qn @ Qn.T, ord=2
    ))
    incidence_error = float(np.max(np.abs(A @ B)))
    H, metric_metadata = quadratic_metric_matrices(data, B)
    symmetry_error = float(np.max(np.abs(H - H.transpose(0, 2, 1))))
    min_eigenvalue = float(min(np.linalg.eigvalsh(M)[0] for M in H))

    rng = np.random.default_rng(seed)
    sample_errors = []
    for _ in range(int(samples)):
        y = rng.normal(size=20)
        q = B @ y
        xyz = q[:36].reshape(12, 3)
        direct = np.asarray([
            np.dot(xyz[list(data["physical_edges"]).index(ea)]
                   - xyz[list(data["physical_edges"]).index(eb)],
                   xyz[list(data["physical_edges"]).index(ea)]
                   - xyz[list(data["physical_edges"]).index(eb)])
            for _panel, ea, eb in data["metric_pairs"]
        ])
        reduced = np.einsum("i,kij,j->k", y, H, y)
        sample_errors.append(float(np.max(np.abs(direct - reduced))))

    passed = (
        A.shape == (24, 44) and rank_A == 24 and N.shape == (44, 20)
        and rank_B == 20 and incidence_error < 1e-10
        and projector_error < 1e-9 and symmetry_error < 1e-12
        and min_eigenvalue > -1e-10
        and max(sample_errors, default=0.0) < 1e-10
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "parameters": {"theta_C": float(theta_c), "theta_D": float(theta_d)},
        "coordinate_order": {
            "y": "8 panel offsets h_p followed by 12 edge-line parameters t_e",
            "q": "36 xyz coordinates (edge-major), followed by 8 panel offsets",
        },
        "incidence": {
            "matrix_shape": list(A.shape), "rank": rank_A, "nullity": 44-rank_A,
            "line_map_shape": list(B.shape), "line_map_rank": rank_B,
            "max_abs_A_B": incidence_error,
            "nullspace_projector_spectral_error": projector_error,
            "nonzero_singular_values": singular[:rank_A].tolist(),
        },
        "line_intersections": lines,
        "quadratic_metric_system": {
            "equation": "y.T @ H_k @ y = 1, k=1,...,24",
            "matrix_shape": list(H.shape),
            "max_symmetry_error": symmetry_error,
            "minimum_eigenvalue_over_all_H": min_eigenvalue,
            "constraints": metric_metadata,
        },
        "random_coordinate_cross_checks": {
            "samples": int(samples),
            "max_direct_vs_quadratic_residual": max(sample_errors, default=0.0),
        },
        "epistemic_status": (
            "NUMERICALLY_VERIFIED_COORDINATE_EQUIVALENCE; "
            "NONLINEAR_METRIC_FEASIBILITY_OPEN"
        ),
        "interpretation": (
            "The 8 plane offsets and 12 line parameters form a full-rank "
            "20-dimensional coordinate chart of ker(A), verified against the "
            "SVD nullspace projector. The 24 metric constraints are explicit "
            "quadratic forms in these coordinates. This does not solve them."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theta-c", type=float, default=0.7)
    parser.add_argument("--theta-d", type=float, default=1.3)
    parser.add_argument("--samples", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = audit(args.theta_c, args.theta_d, samples=args.samples)
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\\n", encoding="utf-8")
    if report["status"] != "PASS":
        raise SystemExit("Case-3 line-intersection reduction failed")


if __name__ == "__main__":
    main()
