#!/usr/bin/env python3
"""GEOM-NARESSI-06AE: Hodge decomposition of B7 BGTD connection response.

The canonical T386.5 source is instrumented at runtime; its geometry and
sheaf differentials are not reimplemented here.
"""
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "scripts/audits/q6_b7_bgtd_connection_spectrum.py"
EPS = 1.0e-5
DIRECTIONS = {
    "x": [1.0, 0.0, 0.0],
    "y": [0.0, 1.0, 0.0],
    "z": [0.0, 0.0, 1.0],
    "xyz": [1.0, 1.0, 1.0],
}


def dual_graph_data():
    """Return oriented dual incidence B and the integral 06Y cycle basis C.

    Face order: U_0..U_6,L_0..L_6.
    Edge order: e_0..e_6,a_0..a_6,b_0..b_6.
    Each dual edge is oriented from its right primal face to its left face.
    """
    n = 7
    B = np.zeros((21, 14), dtype=int)
    for i in range(n):
        prev = (i - 1) % n
        # e_i: L_i -> U_i
        B[i, 7 + i] = -1
        B[i, i] = 1
        # a_i: U_(i-1) -> U_i
        B[7 + i, prev] = -1
        B[7 + i, i] = 1
        # b_i: L_i -> L_(i-1)
        B[14 + i, 7 + i] = -1
        B[14 + i, 7 + prev] = 1

    def unit(k):
        v = np.zeros(21, dtype=int)
        v[k] = 1
        return v

    E = [unit(i) for i in range(7)]
    A = [unit(7 + i) for i in range(7)]
    BB = [unit(14 + i) for i in range(7)]
    cycles = [sum(A)]
    for i in range(1, 7):
        cycles.append(BB[i] + E[i - 1] + A[i] - E[i])
    cycles.append(BB[0] + E[6] - sum(A[1:]) - E[0])
    C = np.asarray(cycles, dtype=int)

    if B.shape != (21, 14) or C.shape != (8, 21):
        raise AssertionError("unexpected dual graph dimensions")
    if np.any(C @ B):
        raise AssertionError("the proposed 06Y cycles are not cycles")
    if np.linalg.matrix_rank(B) != 13 or np.linalg.matrix_rank(C) != 8:
        raise AssertionError("dual graph/cycle ranks disagree with 06Y")
    return B, C


def hodge_decompose(alpha_dot):
    """Orthogonally split edge 1-cochains into cut/gauge and cycle parts."""
    B, C = dual_graph_data()
    alpha_dot = np.asarray(alpha_dot, dtype=float)
    if alpha_dot.shape != (21,):
        raise ValueError("alpha_dot must have 21 edge components")
    # Fix the potential at face U_0; B_reduced has full column rank 13.
    Bred = B[:, 1:].astype(float)
    gram = Bred.T @ Bred
    P_cut = Bred @ np.linalg.solve(gram, Bred.T)
    P_hol = np.eye(21) - P_cut
    alpha_gauge = P_cut @ alpha_dot
    alpha_hol = P_hol @ alpha_dot
    return {
        "B": B, "C": C, "P_cut": P_cut, "P_hol": P_hol,
        "alpha_gauge": alpha_gauge, "alpha_hol": alpha_hol,
    }


def _instrumented_source(shift):
    src = BASE.read_text(encoding="utf-8")
    old = """verts = {0: np.array([0., 0., 1.]), 1: np.array([0., 0., -1.])}
for i in range(N):
    t = TAU * i / N
    verts[2+i] = np.array([math.cos(t), math.sin(t), 0.])"""
    new = """g = np.array([float(x) for x in sys.argv[1:4]])
tau = float(sys.argv[4])
b = math.sin(2.0*math.pi/7.0)**2/9.0
c = 1.0/9.0
a = 2.0*math.cos(math.pi/7.0)**2/9.0
verts = {0: np.array([tau*a*g[0], tau*a*g[1], 1.]), 1: np.array([tau*a*g[0], tau*a*g[1], -1.])}
for i in range(N):
    t = TAU*i/N
    e = np.array([math.cos(t), math.sin(t), 0.])
    tangent = np.array([-math.sin(t), math.cos(t), 0.])
    verts[2+i] = e + tau*(b*np.dot(g,tangent)*tangent + c*g[2]*np.array([0.,0.,1.]))"""
    if old not in src:
        raise RuntimeError("T386.5 vertex block changed; refusing stale instrumentation")
    src = src.replace("import math\nimport numpy as np",
                      "import math\nimport sys\nimport numpy as np").replace(old, new)

    marker = "# Assemble the associated rank-two sheaf differentials."
    injection = """# Optional connection-only perturbation, in the canonical edge order.
if len(sys.argv) >= 7:
    alpha_shift = float(sys.argv[5])
    alpha_direction = np.asarray(json.loads(sys.argv[6]), dtype=float)
    if alpha_direction.shape != (21,):
        raise RuntimeError("connection perturbation must have 21 entries")
    alpha = (np.asarray(alpha, dtype=float) + alpha_shift*alpha_direction).tolist()

"""
    if marker not in src:
        raise RuntimeError("T386.5 assembly marker changed; refusing stale instrumentation")
    src = src.replace(marker, injection + marker)
    needle = '    "angles_radians": [float(x) for x in alpha],'
    if needle not in src:
        raise RuntimeError("T386.5 output schema changed; refusing stale instrumentation")
    src = src.replace(needle, needle +
        '\n    "D0_matrix": D0.tolist(),\n    "D1_matrix": D1.tolist(),')
    return src


def canonical_build(g, tau, alpha_direction=None, alpha_scale=0.0):
    """Run the canonical T386.5 source at a deformed geometry/connection."""
    if alpha_direction is None:
        alpha_direction = np.zeros(21)
    with tempfile.TemporaryDirectory() as td:
        path = Path(td) / "instrumented_t3865.py"
        path.write_text(_instrumented_source(alpha_direction), encoding="utf-8")
        args = [sys.executable, str(path), *map(str, g), str(tau),
                str(alpha_scale), json.dumps(np.asarray(alpha_direction).tolist())]
        raw = subprocess.check_output(args, text=True)
    data = json.loads(raw)
    D0 = np.asarray(data["D0_matrix"], dtype=float)
    D1 = np.asarray(data["D1_matrix"], dtype=float)
    Delta = D0 @ D0.T + D1.T @ D1
    Delta = 0.5 * (Delta + Delta.T)
    return data, Delta


def angle_diff(x, y):
    return math.atan2(math.sin(x-y), math.cos(x-y))


def angle_vector_diff(x, y):
    return np.asarray([angle_diff(a, b) for a, b in zip(x, y)], dtype=float)


def traceless(H):
    m = H.shape[0]
    return H - (np.trace(H)/m)*np.eye(m)


def restricted(H, U):
    return 0.5 * (U.T @ H @ U + U.T @ H.T @ U)


def analyse_direction(name, g, base_data, Delta0, evals0, U0):
    plus_data, Delta_plus = canonical_build(g, EPS)
    minus_data, Delta_minus = canonical_build(g, -EPS)
    D_full = (Delta_plus - Delta_minus) / (2*EPS)

    alpha_dot = angle_vector_diff(
        plus_data["angles_radians"], minus_data["angles_radians"]
    ) / (2*EPS)
    dec = hodge_decompose(alpha_dot)
    alpha_gauge = dec["alpha_gauge"]
    alpha_hol = dec["alpha_hol"]

    # Freeze alpha at alpha(0) while moving the geometry: this isolates
    # the partial derivative with respect to geometric data.
    alpha0 = np.asarray(base_data["angles_radians"], dtype=float)
    shift_plus = angle_vector_diff(alpha0, plus_data["angles_radians"])
    shift_minus = angle_vector_diff(alpha0, minus_data["angles_radians"])
    _, Delta_geom_plus = canonical_build(g, EPS, shift_plus, 1.0)
    _, Delta_geom_minus = canonical_build(g, -EPS, shift_minus, 1.0)
    D_geom = (Delta_geom_plus - Delta_geom_minus) / (2*EPS)

    # Vary only the connection at the undeformed base geometry.
    _, Delta_hol_plus = canonical_build([0., 0., 0.], 0.0, alpha_hol, EPS)
    _, Delta_hol_minus = canonical_build([0., 0., 0.], 0.0, alpha_hol, -EPS)
    D_hol = (Delta_hol_plus - Delta_hol_minus) / (2*EPS)

    _, Delta_gauge_plus = canonical_build([0., 0., 0.], 0.0, alpha_gauge, EPS)
    _, Delta_gauge_minus = canonical_build([0., 0., 0.], 0.0, alpha_gauge, -EPS)
    D_gauge = (Delta_gauge_plus - Delta_gauge_minus) / (2*EPS)

    D_connection = D_hol + D_gauge
    chain_residual = float(np.linalg.norm(D_full - D_geom - D_connection))
    chain_relative = chain_residual / max(float(np.linalg.norm(D_full)), 1e-14)

    mult = int(np.sum(np.abs(evals0 - evals0[0]) < 2e-7))
    Umin = U0[:, :mult]
    H_total = restricted(D_full, Umin)
    H_geom = restricted(D_geom, Umin)
    H_hol = restricted(D_hol, Umin)
    H_gauge = restricted(D_gauge, Umin)
    H_total_0 = traceless(H_total)
    H_hol_0 = traceless(H_hol)
    norm_total_0 = float(np.linalg.norm(H_total_0))
    norm_hol_0 = float(np.linalg.norm(H_hol_0))
    if norm_total_0 > 1e-14:
        projection = float(np.sum(H_hol_0*H_total_0)/(norm_total_0**2))
        cosine = float(np.sum(H_hol_0*H_total_0) /
                       max(norm_hol_0*norm_total_0, 1e-14))
        residual_ratio = float(np.linalg.norm(H_total_0-H_hol_0)/norm_total_0)
    else:
        projection = None
        cosine = None
        residual_ratio = None

    B, C = dec["B"], dec["C"]
    periods = C @ alpha_dot
    return {
        "direction": name,
        "epsilon": EPS,
        "dual_graph": {"vertices": 14, "edges": 21, "cycle_rank": 8,
                       "incidence_rank": int(np.linalg.matrix_rank(B))},
        "lambda_min_base": float(evals0[0]),
        "lambda_min_multiplicity": mult,
        "alpha_dot_norm": float(np.linalg.norm(alpha_dot)),
        "alpha_gauge_norm": float(np.linalg.norm(alpha_gauge)),
        "alpha_holonomy_norm": float(np.linalg.norm(alpha_hol)),
        "max_abs_cycle_period": float(np.max(np.abs(periods))),
        "cycle_periods": periods.tolist(),
        "hodge_reconstruction_residual": float(np.linalg.norm(
            alpha_dot-alpha_gauge-alpha_hol)),
        "cycle_period_gauge_residual": float(np.linalg.norm(C@alpha_gauge)),
        "cycle_period_preservation_residual": float(np.linalg.norm(
            C@alpha_hol-periods)),
        "operator_derivative_norms": {
            "full": float(np.linalg.norm(D_full)),
            "geometry_at_fixed_connection": float(np.linalg.norm(D_geom)),
            "holonomy_connection": float(np.linalg.norm(D_hol)),
            "pure_gauge_connection": float(np.linalg.norm(D_gauge)),
        },
        "chain_rule_residual": chain_residual,
        "chain_rule_relative_residual": chain_relative,
        "min_eigenvalue_slopes": {
            "full": np.linalg.eigvalsh(H_total).tolist(),
            "geometry_at_fixed_connection": np.linalg.eigvalsh(H_geom).tolist(),
            "holonomy_connection": np.linalg.eigvalsh(H_hol).tolist(),
            "pure_gauge_connection": np.linalg.eigvalsh(H_gauge).tolist(),
        },
        "mean_min_eigenvalue_shift": {
            "full": float(np.trace(H_total)/mult),
            "geometry_at_fixed_connection": float(np.trace(H_geom)/mult),
            "holonomy_connection": float(np.trace(H_hol)/mult),
            "pure_gauge_connection": float(np.trace(H_gauge)/mult),
        },
        "internal_eigenspace_splitting_control": {
            "total_traceless_norm": norm_total_0,
            "holonomy_traceless_norm": norm_hol_0,
            "pure_gauge_traceless_norm": float(np.linalg.norm(traceless(H_gauge))),
            "geometry_traceless_norm": float(np.linalg.norm(traceless(H_geom))),
            "note": "Near-zero traceless parts mean no first-order splitting inside the double eigenspace; directional anisotropy is compared across x,y,z below.",
        },
    }


def main():
    base_data, Delta0 = canonical_build([0., 0., 0.], 0.0)
    evals0, U0 = np.linalg.eigh(Delta0)
    results = {}
    for name, g in DIRECTIONS.items():
        results[name] = analyse_direction(name, g, base_data, Delta0, evals0, U0)

    parts = ("full", "geometry_at_fixed_connection",
             "holonomy_connection", "pure_gauge_connection")
    axis_names = ("x", "y", "z")
    axis_vectors = {
        part: np.asarray([results[k]["mean_min_eigenvalue_shift"][part]
                          for k in axis_names], dtype=float)
        for part in parts
    }
    total_vec = axis_vectors["full"]
    hol_vec = axis_vectors["holonomy_connection"]
    total_norm = float(np.linalg.norm(total_vec))
    hol_residual = float(np.linalg.norm(total_vec-hol_vec))
    directional_summary = {
        "meaning": "coefficients of the first-order directional response g -> d lambda_min(g)",
        "axis_order": list(axis_names),
        "response_vectors": {k: v.tolist() for k, v in axis_vectors.items()},
        "holonomy_relative_vector_residual": hol_residual/max(total_norm, 1e-14),
        "holonomy_vector_cosine_similarity": float(np.dot(total_vec, hol_vec) /
            max(np.linalg.norm(total_vec)*np.linalg.norm(hol_vec), 1e-14)),
        "xyz_linearity_check": {
            "full_xyz": results["xyz"]["mean_min_eigenvalue_shift"]["full"],
            "full_x_plus_y_plus_z": float(np.sum(axis_vectors["full"])),
            "holonomy_xyz": results["xyz"]["mean_min_eigenvalue_shift"]["holonomy_connection"],
            "holonomy_x_plus_y_plus_z": float(np.sum(axis_vectors["holonomy_connection"])),
        },
        "xyz_linearity_residuals": {
            "full": float(results["xyz"]["mean_min_eigenvalue_shift"]["full"] -
                          np.sum(axis_vectors["full"])),
            "holonomy": float(results["xyz"]["mean_min_eigenvalue_shift"]["holonomy_connection"] -
                              np.sum(axis_vectors["holonomy_connection"])),
        },
    }
    print(json.dumps({
        "audit": "GEOM-NARESSI-06AE",
        "status": "NUMERIC_HODGE_HOLONOMY_SPECTRAL_DECOMPOSITION",
        "operator": "T386.5 Delta1 = D0 D0^T + D1^T D1",
        "connection": "BGTD alpha_LC on the 21-edge B7 dual graph",
        "edge_order": [f"e{i}" for i in range(7)] +
                      [f"a{i}" for i in range(7)] + [f"b{i}" for i in range(7)],
        "cycle_basis": "integral 06Y fundamental cycles",
        "hodge_metric": "unweighted Euclidean metric on dual edges",
        "base_min_eigenvalue": float(evals0[0]),
        "base_min_eigenvalue_multiplicity": int(np.sum(np.abs(evals0-evals0[0]) < 2e-7)),
        "directions": results,
        "directional_anisotropy_summary": directional_summary,
        "interpretation_rule": (
            "Directional anisotropy is the vector of first-order responses along x,y,z, "
            "not a splitting of the two-dimensional minimal eigenspace. Holonomy explains "
            "it when its response vector matches the total vector, while geometry-at-fixed-"
            "connection and pure-gauge spectral shifts are negligible and the chain-rule "
            "residual is small."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
