"""Second-order integrability audit for the Jitterbug rigid-body/point-joint model.

For each panel use pose coordinates (centroid c_a, R_a) and fixed local
triangle vertices. Point-joint coincidence gives 36 smooth constraints on
48 pose coordinates. The velocity Jacobian is the body-pin Jacobian J.

For a tangent twist z in ker(J), the second derivative of each shared-point
constraint contains the centripetal term omega x (omega x r). We solve
J a = -q(z) for an acceleration correction a and report the residual.
Full row rank of J additionally invokes the regular-level-set theorem:
locally the exact constraint set is a smooth 12-dimensional manifold
(including six global Euclidean motions), hence all tangent directions are
locally integrable in this idealized model.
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

from audits.jitterbug_panel_frames import build_panel_frame_field, panel_incidence
from scripts.audit_vesica_jitterbug_body_pin_constraints import (
    build_body_pin_jacobian, global_rigid_modes,
)
from scripts.audit_vesica_jitterbug_kinematic_connection import skew


def internal_tangent_basis(J: np.ndarray, centroids: np.ndarray) -> np.ndarray:
    """Return six orthonormal internal tangent directions, orthogonal to SE(3)."""
    _, singular, vh = np.linalg.svd(J, full_matrices=True)
    tol = max(J.shape) * np.finfo(float).eps * singular[0]
    rank = int(np.sum(singular > tol))
    null = vh[rank:].T
    G = global_rigid_modes(centroids)
    Qg, _ = np.linalg.qr(G)
    projected = null - Qg @ (Qg.T @ null)
    Qi, Ri = np.linalg.qr(projected)
    diag = np.abs(np.diag(Ri))
    keep = diag > 1e-10
    basis = Qi[:, keep]
    if basis.shape[1] != null.shape[1] - 6:
        raise RuntimeError("Could not isolate the internal tangent subspace")
    return basis


def second_order_rhs(z: np.ndarray, vertices: np.ndarray,
                     centroids: np.ndarray, triangles: dict,
                     vertex_panels: dict) -> np.ndarray:
    """Quadratic centripetal contribution to all shared-point constraints."""
    twists = z.reshape(-1, 6)
    labels = list(triangles)
    pidx = {lab: i for i, lab in enumerate(labels)}
    out = []
    for jid, incident in vertex_panels.items():
        a, b = incident
        ia, ib = pidx[tuple(a)], pidx[tuple(b)]
        x = vertices[int(jid)]
        ra, rb = x - centroids[ia], x - centroids[ib]
        wa, wb = twists[ia, 3:], twists[ib, 3:]
        qa = np.cross(wa, np.cross(wa, ra))
        qb = np.cross(wb, np.cross(wb, rb))
        out.append(qa - qb)
    return np.concatenate(out)


def audit(ds: float = 0.02) -> dict:
    field = build_panel_frame_field(ds=ds)
    W, C = field["vertices"], field["centroids"]
    labels = [tuple(x) for x in field["labels"]]
    triangles = {lab: tuple(int(v) for v in field["triangles"][lab])
                 for lab in labels}
    incidence = panel_incidence()
    vertex_panels = {int(j): tuple(tuple(p) for p in ps)
                     for j, ps in incidence["vertex_panels"].items()}
    sample_ids = sorted(set([0, len(W)//4, len(W)//2,
                             3*len(W)//4, len(W)-1]))
    records = []
    all_residuals = []
    for k in sample_ids:
        J = build_body_pin_jacobian(W[k], C[k], triangles, vertex_panels)
        U, s, Vh = np.linalg.svd(J, full_matrices=True)
        tol = max(J.shape) * np.finfo(float).eps * s[0]
        rank = int(np.sum(s > tol))
        nullity = J.shape[1] - rank
        basis = internal_tangent_basis(J, C[k])
        mode_records = []
        for m in range(basis.shape[1]):
            z = basis[:, m]
            q = second_order_rhs(z, W[k], C[k], triangles, vertex_panels)
            acc, *_ = np.linalg.lstsq(J, -q, rcond=None)
            residual = float(np.linalg.norm(J @ acc + q))
            all_residuals.append(residual)
            mode_records.append({
                "mode": m,
                "tangent_norm": float(np.linalg.norm(z)),
                "quadratic_term_norm": float(np.linalg.norm(q)),
                "acceleration_correction_norm": float(np.linalg.norm(acc)),
                "second_order_constraint_residual": residual,
            })
        records.append({
            "sample_index": int(k),
            "rank": rank,
            "nullity": nullity,
            "internal_basis_dimension": int(basis.shape[1]),
            "internal_modes": mode_records,
            "smallest_singular_value": float(s[-1]),
            "rank_tolerance": float(tol),
        })
    max_res = max(all_residuals)
    passed = all(r["rank"] == 36 and r["nullity"] == 12
                 and r["internal_basis_dimension"] == 6 for r in records)
    passed = passed and max_res < 1e-10
    return {
        "status": "PASS" if passed else "FAIL",
        "model": "48-dimensional smooth pose space of 8 rigid triangular bodies with 36 shared-point coincidence constraints",
        "parameters": {"ds": ds, "path_samples": int(len(W)),
                       "sample_indices": sample_ids},
        "rank_range": [min(r["rank"] for r in records),
                       max(r["rank"] for r in records)],
        "nullity_range": [min(r["nullity"] for r in records),
                          max(r["nullity"] for r in records)],
        "internal_tangent_dimension": 6,
        "max_second_order_constraint_residual": max_res,
        "samples": records,
        "regular_level_set_conclusion": (
            "Because the 36x48 constraint Jacobian has full row rank 36, "
            "the implicit-function/regular-level-set theorem gives a local "
            "smooth 12-dimensional exact constraint manifold near each "
            "audited configuration. Modulo six global SE(3) motions this is "
            "six-dimensional. Thus every infinitesimal tangent direction is "
            "locally integrable in this idealized body-and-spherical-joint model; "
            "there is no second-order obstruction at these regular configurations."
        ),
        "scope_warning": (
            "This is not a model of additional rod-end hinges, sliders, actuator "
            "constraints, collisions, prestress, or dynamics unless those are "
            "explicitly represented. It does not establish that the real physical "
            "Jitterbug has six freely accessible finite mechanisms."
        ),
        "epistemic_status": "SECOND_ORDER_NUMERICALLY_CHECKED; LOCAL_INTEGRABILITY FOLLOWS FROM FULL_ROW_RANK FOR THE DECLARED IDEALIZED MODEL",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ds", type=float, default=0.02)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit(ds=args.ds)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + chr(10), encoding="utf-8")
    print(rendered)
    if report["status"] != "PASS":
        raise SystemExit("second-order integrability audit failed")


if __name__ == "__main__":
    main()
