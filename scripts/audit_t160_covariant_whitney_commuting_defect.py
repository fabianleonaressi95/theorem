#!/usr/bin/env python3
"""T160: numerical audit of the covariant Whitney commuting defect."""
from __future__ import annotations
from pathlib import Path
import importlib.util
import json
import numpy as np
from numpy.polynomial.legendre import leggauss

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "t160_t157", ROOT / "scripts/audit_t157_full_covariant_whitney_curvature.py"
)
T157 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T157)

PAIRS = ((0, 1), (1, 2), (2, 0))
STEPS = (2e-4, 1e-4, 5e-5)
QUADRATURE_ORDER = 6


def _unit_complex_from_rotation(Q):
    return complex(Q[0, 0], Q[1, 0])


def local_transport(lam, local_vertex, tri, normals, frames):
    """Transport local vertex fibre -> x -> triangle base fibre."""
    raw = lam @ normals[list(tri)]
    nx = raw / np.linalg.norm(raw)
    base = tri[0]
    R_xbase = T157.minimal_rotation(nx, normals[base])
    R_vx = T157.minimal_rotation(normals[tri[local_vertex]], nx)
    Q = frames[base].T @ R_xbase @ R_vx @ frames[tri[local_vertex]]
    return _unit_complex_from_rotation(Q)


def quadrature_rule(order):
    z, w = leggauss(order)
    z, w = (z + 1.0) / 2.0, w / 2.0
    return [
        (np.asarray([1-u, u*(1-v), u*v]), 2*u*wu*wv)
        for u, wu in zip(z, w) for v, wv in zip(z, w)
    ]


def defect_for_step(step, vertices, triangles, edges, normals, frames):
    edge_index = {edge: idx for idx, edge in enumerate(edges)}
    quadrature = quadrature_rule(QUADRATURE_ORDER)
    total_area = 0.0
    l2_squared = 0.0
    linf = 0.0
    per_triangle = []

    for tri in triangles:
        p = vertices[list(tri)]
        E = np.column_stack((p[1]-p[0], p[2]-p[0]))
        Ginv = np.linalg.inv(E.T @ E)
        grad1, grad2 = E @ Ginv[:, 0], E @ Ginv[:, 1]
        grad_lambda = np.asarray([-grad1-grad2, grad1, grad2])
        area = np.sqrt(np.linalg.det(E.T @ E))/2.0
        local_l2 = 0.0
        local_linf = 0.0

        for lam, weight in quadrature:
            q = np.asarray([
                local_transport(lam, a, tri, normals, frames)
                for a in range(3)
            ])
            dq = np.zeros((3, 2), dtype=complex)
            for direction in (1, 2):
                delta = np.zeros(3)
                delta[direction] = step
                delta[0] = -step
                qp = np.asarray([
                    local_transport(lam+delta, a, tri, normals, frames)
                    for a in range(3)
                ])
                qm = np.asarray([
                    local_transport(lam-delta, a, tri, normals, frames)
                    for a in range(3)
                ])
                dq[:, direction-1] = (qp-qm)/(2*step)

            grad_q = dq[:, 0, None]*grad1[None, :] + dq[:, 1, None]*grad2[None, :]
            # Coefficient of each nodal value in grad(I_h^0 u).
            grad_I0 = q[:, None]*grad_lambda + lam[:, None]*grad_q

            # Subtract I_h^1(D_A u), with local oriented edge data
            # c_ab = u_b - U_ab u_a in the fibre at b.
            grad_I1 = np.zeros((3, 3), dtype=complex)
            for a, b in PAIRS:
                lo, hi = sorted((tri[a], tri[b]))
                U_lo_hi = _edge_link(lo, hi, edge_index, normals, frames)
                U_ab = U_lo_hi if tri[a] < tri[b] else np.conj(U_lo_hi)
                w_ab = lam[a]*grad_lambda[b] - lam[b]*grad_lambda[a]
                grad_I1[b] += q[b]*w_ab
                grad_I1[a] -= q[b]*U_ab*w_ab

            C = grad_I0-grad_I1
            point_norm = float(np.linalg.norm(C))
            local_linf = max(local_linf, point_norm)
            local_l2 += point_norm**2 * area * weight

        total_area += area
        l2_squared += local_l2
        per_triangle.append(float(np.sqrt(local_l2/area)))
        linf = max(linf, local_linf)

    return {
        "step": step,
        "commuting_defect_L2": float(np.sqrt(l2_squared)),
        "commuting_defect_RMS_per_surface_area": float(np.sqrt(l2_squared/total_area)),
        "commuting_defect_Linf_quadrature": linf,
        "max_triangle_RMS": float(max(per_triangle)),
        "min_triangle_RMS": float(min(per_triangle)),
    }


def _edge_link(i, j, edge_index, normals, frames):
    key = (i, j)
    R = T157.minimal_rotation(normals[i], normals[j])
    T = frames[j].T @ R @ frames[i]
    return _unit_complex_from_rotation(T)


def run_case(t, regular_control):
    data = T157.geometry(t, regular_control)
    (_, _, _, _, vertices, triangles, edges, normals,
     _, _, _, _) = data
    frames, projections = T157.make_frames(normals)
    results = [
        defect_for_step(h, vertices, triangles, edges, normals, frames)
        for h in STEPS
    ]
    finest = results[-1]["commuting_defect_RMS_per_surface_area"]
    relative_changes = [
        abs(results[i+1]["commuting_defect_RMS_per_surface_area"]
            - results[i]["commuting_defect_RMS_per_surface_area"])
        / max(finest, 1e-30)
        for i in range(len(results)-1)
    ]
    return {
        "label": "regular_control" if regular_control else "supergolden",
        "parameter": float(t),
        "counts": [len(vertices), len(edges), len(triangles)],
        "minimum_frame_projection_norm": float(np.min(projections)),
        "finite_difference_results": results,
        "successive_relative_changes_normalized_by_finest": relative_changes,
        "interpretation": "The commutator is directly evaluated by differentiating the path-transport factors Q_v,T(x) with centred finite differences. Step stability is a numerical derivative check, not an analytic estimate or convergence theorem.",
    }


def build_report():
    return {
        "definition": "C_h,T u = grad(I_h^0 u) - I_h^1(D_0^A u), coefficient-wise in the triangle-base fibre",
        "transport": "Q_v,T(x)=F_i^T R(n_x,n_i) R(n_v,n_x) F_v",
        "edge_interpolant": "sum_(a,b) Q_b,T(x) (u_b-U_ab u_a) (lambda_a d lambda_b-lambda_b d lambda_a)",
        "quadrature_order": QUADRATURE_ORDER,
        "supergolden": run_case(T157.PSI_SG, False),
        "regular_control": run_case(T157.PHI, True),
        "scope": "finite-mesh numerical consistency-defect diagnostic; no analytic bound or FEEC convergence claim",
    }


def main():
    report = build_report()
    for case in (report["supergolden"], report["regular_control"]):
        assert case["counts"] == [32, 90, 60]
        values = [r["commuting_defect_RMS_per_surface_area"]
                  for r in case["finite_difference_results"]]
        assert all(np.isfinite(values)) and min(values) > 1e-6
        assert max(case["successive_relative_changes_normalized_by_finest"]) < 2e-3
    out = ROOT / "results/json/t160_covariant_whitney_commuting_defect.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
